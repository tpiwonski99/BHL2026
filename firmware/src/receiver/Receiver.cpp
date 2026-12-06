#include "receiver/receiver.h"
#include <math.h>
#include <string.h>

namespace firmware {

volatile bool Receiver::s_packetReceived = false;

void IRAM_ATTR Receiver::onPacketReceived() {
    s_packetReceived = true;
}

Receiver::Receiver(const ReceiverConfig& config)
    : _config(config),
      _radio(new Module(config.radioConf.pinNss, config.radioConf.pinDio1,
                        config.radioConf.pinReset, config.radioConf.pinBusy)) {}

int16_t Receiver::begin() {
    const RadioConfig& rc = _config.radioConf;

    // Przełącznik anteny: HIGH = odbiór, LOW tylko na chwilę wysyłania potwierdzenia.
    pinMode(rc.pinRfSw, OUTPUT);
    digitalWrite(rc.pinRfSw, HIGH);

    // Te same parametry co w nadajniku (wspólny RadioConfig).
    int16_t state = _radio.begin(rc.frequencyMhz, rc.bandWidthKhz, rc.spreadingFactor, rc.codingRate,
                                 rc.networkPassword, rc.txPowerDbm, rc.preambleLength,
                                 rc.tcxoVoltage, rc.useRegulatorLDO);
    if (state != RADIOLIB_ERR_NONE) {
        return state;
    }

    // Radio samo da znać (przerwanie na DIO1), gdy odbierze pakiet - nie musimy czekać w pętli.
    _radio.setPacketReceivedAction(onPacketReceived);

    state = _radio.startReceive();
    if (state != RADIOLIB_ERR_NONE) {
        return state;
    }

    Serial.printf("[RX %u] Nasluch aktywny @ %.3f MHz, SF%u, BW%.1f\n",
                  _config.deviceId, rc.frequencyMhz, rc.spreadingFactor, rc.bandWidthKhz);
    return RADIOLIB_ERR_NONE;
}

void Receiver::update() {
    if (s_packetReceived) {
        s_packetReceived = false;
        handlePacket();
    }
}

void Receiver::handlePacket() {
    uint8_t buf[RADIOLIB_SX126X_MAX_PACKET_LENGTH];
    size_t len = _radio.getPacketLength();
    int16_t state = _radio.readData(buf, len);
    float rssi = _radio.getRSSI();
    float snr = _radio.getSNR();

    // Po odczycie od razu słuchamy dalej.
    _radio.startReceive();

    if (state == RADIOLIB_ERR_CRC_MISMATCH) {
        Serial.printf("[RX %u] Uszkodzony pakiet (CRC)\n", _config.deviceId);
        return;
    }
    if (state != RADIOLIB_ERR_NONE) {
        Serial.printf("[RX %u] Blad odczytu: %d\n", _config.deviceId, state);
        return;
    }
    if (len == sizeof(AckMessage)) {
        return;                      // potwierdzenie z innego odbiornika - nie dla nas
    }
    if (len != sizeof(Message)) {
        Serial.printf("[RX %u] Zla dlugosc pakietu: %u B (oczekiwano %u B)\n",
                      _config.deviceId, (unsigned)len, (unsigned)sizeof(Message));
        return;
    }

    Message msg{};
    memcpy(&msg, buf, sizeof(msg));

    if (msg.networkId != _config.radioConf.networkId) {
        Serial.printf("[RX %u] Odrzucono obcy networkId: 0x%02X\n", _config.deviceId, msg.networkId);
        return;
    }
    if (_config.filterSenderId >= 0 && msg.deviceId != static_cast<uint16_t>(_config.filterSenderId)) {
        return;
    }

    recordRssi(rssi);
    printPacket(msg, rssi, snr);
    sendAck(msg);
}

// Odpowiedź do nadajnika: "dostaliśmy Twoje SOS" -> w nadajniku zapala się dioda "służby jadą".
// Wysyłamy po każdej wiadomości (krótki pakiet), więc nadajnik dostanie ją nawet, gdy któraś zginie.
void Receiver::sendAck(const Message& msg) {
    const RadioConfig& rc = _config.radioConf;
    AckMessage ack{};
    ack.networkId  = rc.networkId;
    ack.kind       = ACK_KIND;
    ack.deviceId   = msg.deviceId;
    ack.seq        = msg.seq;
    ack.receiverId = _config.deviceId;

    delay(50);                                   // nadajnik potrzebuje chwili, żeby przełączyć się na słuchanie
    digitalWrite(rc.pinRfSw, LOW);               // antena: nadawanie
    int16_t state = _radio.transmit(reinterpret_cast<uint8_t*>(&ack), sizeof(ack));
    digitalWrite(rc.pinRfSw, HIGH);              // antena: odbiór
    s_packetReceived = false;                    // przerwanie "wysłano" to nie odebrany pakiet
    _radio.startReceive();

    if (state != RADIOLIB_ERR_NONE) {
        Serial.printf("[RX %u] Potwierdzenie do TX=%u nie wyslane, kod: %d\n", _config.deviceId, msg.deviceId, state);
    } else {
        Serial.printf("[RX %u] Potwierdzenie wyslane do TX=%u (seq %u)\n", _config.deviceId, msg.deviceId, msg.seq);
    }
}

void Receiver::recordRssi(float rssi) {
    size_t win = _config.rssiWindow;
    if (win == 0) win = 1;
    if (win > MAX_RSSI_SAMPLES) win = MAX_RSSI_SAMPLES;

    _rssiSamples[_rssiIndex] = rssi;
    _rssiIndex = (_rssiIndex + 1) % win;
    if (_rssiCount < win) {
        _rssiCount++;
    }
}

float Receiver::getAverageRssi() const {
    if (_rssiCount == 0) {
        return _config.rssiAt1m;
    }
    float sum = 0.0f;
    for (size_t i = 0; i < _rssiCount; ++i) {
        sum += _rssiSamples[i];
    }
    return sum / static_cast<float>(_rssiCount);
}

float Receiver::estimateDistanceMeters() const {
    if (_rssiCount == 0 || _config.pathLossExponent <= 0.1f) {
        return -1.0f;
    }
    float exponent = (_config.rssiAt1m - getAverageRssi()) / (10.0f * _config.pathLossExponent);
    return powf(10.0f, exponent);
}

void Receiver::printPacket(const Message& msg, float rssi, float snr) {
    const char* typeName = "UNKNOWN";
    switch (static_cast<EmergencyType>(msg.messageType)) {
        case EmergencyType::UNDER_CONSTRUCTION: typeName = "UNDER_CONSTRUCTION"; break;
        case EmergencyType::MEDCIAL_HELP:       typeName = "MEDCIAL_HELP"; break;
    }

    // Linia dla człowieka (aplikacja na Raspberry ją pomija).
    Serial.printf("[RX %u] OD TX=%u | typ=%s (%u) | seq=%u | RSSI=%.1f dBm (sr=%.1f) | SNR=%.1f dB | ~%.1f m",
                  _config.deviceId, msg.deviceId, typeName, msg.messageType,
                  msg.seq, rssi, getAverageRssi(), snr, estimateDistanceMeters());
    if (msg.gpsFix) {
        Serial.printf(" | GPS %.7f, %.7f (sat %u)\n", msg.latE7 / 1e7, msg.lonE7 / 1e7, msg.satellites);
    } else {
        Serial.printf(" | GPS: brak (sat %u)\n", msg.satellites);
    }

    // Linia dla aplikacji na Raspberry (base-station) - jeden JSON w jednej linii.
    // lat/lon dopisujemy tylko, gdy nadajnik zna swoją pozycję.
    Serial.printf("{\"node\":%u,\"seq\":%u,\"type\":%u,\"rssi\":%.1f,\"snr\":%.1f,\"fix\":%u,\"sat\":%u",
                  msg.deviceId, msg.seq, msg.messageType, rssi, snr, msg.gpsFix, msg.satellites);
    if (msg.gpsFix) {
        Serial.printf(",\"lat\":%.7f,\"lon\":%.7f", msg.latE7 / 1e7, msg.lonE7 / 1e7);
    }
    Serial.println("}");
}

} // namespace firmware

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

    pinMode(rc.pinRfSw, OUTPUT);
    digitalWrite(rc.pinRfSw, HIGH);

    int16_t state = _radio.begin(rc.frequencyMhz, rc.bandWidthKhz, rc.spreadingFactor, rc.codingRate,
                                 rc.networkPassword, rc.txPowerDbm, rc.preambleLength,
                                 rc.tcxoVoltage, rc.useRegulatorLDO);
    if (state != RADIOLIB_ERR_NONE) {
        return state;
    }

    _radio.setPacketReceivedAction(onPacketReceived);

    state = _radio.startReceive();
    if (state != RADIOLIB_ERR_NONE) {
        return state;
    }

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

    _radio.startReceive();

    if (state != RADIOLIB_ERR_NONE || len != sizeof(Message)) {
        return;
    }

    Message msg{};
    memcpy(&msg, buf, sizeof(msg));

    if (msg.networkId != _config.radioConf.networkId) {
        return;
    }
    if (_config.filterSenderId >= 0 && msg.deviceId != static_cast<uint16_t>(_config.filterSenderId)) {
        return;
    }

    recordRssi(rssi);
    printPacket(msg, rssi, snr);
    sendAck(msg);
}

void Receiver::sendAck(const Message& msg) {
    const RadioConfig& rc = _config.radioConf;
    AckMessage ack{};
    ack.networkId  = rc.networkId;
    ack.kind       = ACK_KIND;
    ack.deviceId   = msg.deviceId;
    ack.seq        = msg.seq;
    ack.receiverId = _config.deviceId;

    delay(50);
    digitalWrite(rc.pinRfSw, LOW);
    _radio.transmit(reinterpret_cast<uint8_t*>(&ack), sizeof(ack));
    digitalWrite(rc.pinRfSw, HIGH);
    s_packetReceived = false;
    _radio.startReceive();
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
    Serial.printf("{\"node\":%u,\"seq\":%u,\"type\":%u,\"rssi\":%.1f,\"snr\":%.1f,\"fix\":%u,\"sat\":%u",
                  msg.deviceId, msg.seq, msg.messageType, rssi, snr, msg.gpsFix, msg.satellites);
    if (msg.gpsFix) {
        Serial.printf(",\"lat\":%.7f,\"lon\":%.7f", msg.latE7 / 1e7, msg.lonE7 / 1e7);
    }
    Serial.println("}");
}

}

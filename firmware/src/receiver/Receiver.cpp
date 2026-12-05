#include "receiver/Receiver.h"
#include <math.h>

namespace firmware {

Receiver::Receiver(const ReceiverConfig& rxConfig,
                   const LoraPinsConfig& pins,
                   const ReceiverIoConfig& io)
    : _rxConfig(rxConfig),
      _pins(pins),
      _io(io),
      _module(pins.nss, pins.dio1, pins.reset, pins.busy, SPI),
      _radio(&_module) {}

bool Receiver::begin() {
    if (_io.serialBaud > 0) {
        Serial.begin(_io.serialBaud);
    }

    if (_io.ledPin >= 0) {
        pinMode(_io.ledPin, OUTPUT);
        digitalWrite(_io.ledPin, LOW);
    }
    if (_io.buzzerPin >= 0) {
        pinMode(_io.buzzerPin, OUTPUT);
        digitalWrite(_io.buzzerPin, LOW);
    }
    if (_pins.rfSw != 0xFF) {
        pinMode(_pins.rfSw, OUTPUT);
        configureRfSwitchRx();
    }

    SPI.begin();

    const RadioConfig& radio = _rxConfig.radioConf;

    // RadioLib przyjmuje codingRate jako mianownik (np. 5 dla 4/5) oraz tcxoVoltage
    int16_t state = _radio.begin(
        radio.frequencyMhz,
        radio.bandWidthKhz,
        static_cast<uint8_t>(radio.spreadingFactor),
        static_cast<uint8_t>(radio.codingRate),
        radio.networkPassword,
        static_cast<int8_t>(radio.txPowerDbm),
        12,                 // preambleLength
        radio.tcxoVoltage
    );

    if (state != RADIOLIB_ERR_NONE) {
        Serial.printf("[RX %u] Blad radio.begin(): %d (sprawdz tcxoVoltage 1.7 / 1.8 i piny)\n",
                      _rxConfig.deviceId, state);
        return false;
    }

    state = _radio.startReceive();
    if (state != RADIOLIB_ERR_NONE) {
        Serial.printf("[RX %u] Blad startReceive(): %d\n", _rxConfig.deviceId, state);
        return false;
    }

    Serial.printf("[RX %u] Nasluch aktywny @ %.3f MHz, SF%d, BW%.1f\n",
                  _rxConfig.deviceId, radio.frequencyMhz, radio.spreadingFactor, radio.bandWidthKhz);
    return true;
}

void Receiver::configureRfSwitchRx() {
    if (_pins.rfSw != 0xFF) {
        digitalWrite(_pins.rfSw, HIGH);
    }
}

void Receiver::update() {
    configureRfSwitchRx();

    EmergencyPacket pkt{};
    int16_t state = _radio.receive(reinterpret_cast<uint8_t*>(&pkt), sizeof(EmergencyPacket));

    if (state == RADIOLIB_ERR_NONE) {
        float rssi = _radio.getRSSI();
        float snr = _radio.getSNR();

        if (pkt.networkId != _rxConfig.radioConf.networkId) {
            Serial.printf("[RX %u] Odrzucono obcy networkId: 0x%02X\n", _rxConfig.deviceId, pkt.networkId);
            _radio.startReceive();
            return;
        }

        if (_io.filterSenderId >= 0 && pkt.senderId != static_cast<uint16_t>(_io.filterSenderId)) {
            _radio.startReceive();
            return;
        }

        processPacket(pkt, rssi, snr);
        _radio.startReceive();
    } else if (state != RADIOLIB_ERR_RX_TIMEOUT) {
        Serial.printf("[RX %u] Kod statusu odbioru: %d\n", _rxConfig.deviceId, state);
        _radio.startReceive();
    }

    updateAlert(estimateDistanceMeters());
}

void Receiver::recordRssi(float rssi) {
    size_t win = _io.rssiWindow;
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
        return _io.rssiAt1m;
    }
    float sum = 0.0f;
    for (size_t i = 0; i < _rssiCount; ++i) {
        sum += _rssiSamples[i];
    }
    return sum / static_cast<float>(_rssiCount);
}

float Receiver::estimateDistanceMeters() const {
    if (_rssiCount == 0 || _io.pathLossExponent <= 0.1f) {
        return -1.0f;
    }
    float avgRssi = getAverageRssi();
    float exponent = (_io.rssiAt1m - avgRssi) / (10.0f * _io.pathLossExponent);
    return powf(10.0f, exponent);
}

void Receiver::processPacket(const EmergencyPacket& pkt, float rssi, float snr) {
    recordRssi(rssi);
    float avgRssi = getAverageRssi();
    float distM = estimateDistanceMeters();

    _lastEmergency = static_cast<EmergencyType>(pkt.emergencyType);
    _alarmActive = (_lastEmergency == EmergencyType::UNDER_CONSTRUCTION ||
                    _lastEmergency == EmergencyType::MEDCIAL_HELP);

    const char* typeName = "UNKNOWN";
    if (_lastEmergency == EmergencyType::UNDER_CONSTRUCTION) {
        typeName = "UNDER_CONSTRUCTION";
    } else if (_lastEmergency == EmergencyType::MEDCIAL_HELP) {
        typeName = "MEDCIAL_HELP";
    }

    Serial.printf("[RX %u] OD TX=%u | typ=%s (%u) | seq=%u | RSSI=%.1f dBm (sr=%.1f) | SNR=%.1f dB | ~%.1f m\n",
                  _rxConfig.deviceId, pkt.senderId, typeName, pkt.emergencyType,
                  pkt.sequence, rssi, avgRssi, snr, distM);
}

void Receiver::updateAlert(float distanceM) {
    if (!_alarmActive) {
        if (_io.ledPin >= 0) digitalWrite(_io.ledPin, LOW);
        if (_io.buzzerPin >= 0) digitalWrite(_io.buzzerPin, LOW);
        return;
    }

    uint32_t intervalMs = 600;
    if (distanceM > 0.0f) {
        if (distanceM <= _io.hotColdThresholdM) {
            float ratio = constrain(distanceM / max(_io.hotColdThresholdM, 1.0f), 0.0f, 1.0f);
            intervalMs = static_cast<uint32_t>(120.0f + ratio * 330.0f);
        } else {
            intervalMs = 800;
        }
    }

    uint32_t now = millis();
    if (now - _lastPulseMs >= intervalMs) {
        _lastPulseMs = now;
        _pulseState = !_pulseState;

        if (_io.ledPin >= 0) digitalWrite(_io.ledPin, _pulseState ? HIGH : LOW);
        if (_io.buzzerPin >= 0) digitalWrite(_io.buzzerPin, _pulseState ? HIGH : LOW);
    }
}

} // namespace firmware
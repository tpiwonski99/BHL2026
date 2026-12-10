#include <math.h>
#include <string.h>

#include "transmitter/transmitter.h"

namespace firmware {

    static const uint32_t ACK_WINDOW_MS = 600;

    Transmitter::Transmitter(const TransmitterConfig& config) : _config(config), 
        _radio(new Module(config.radioConf.pinNss, config.radioConf.pinDio1, config.radioConf.pinReset, config.radioConf.pinBusy)),
        _gps(Serial1, config.pinGpsRx, config.gpsBaud)
    {

    }

    int16_t Transmitter::begin()
    {
        const RadioConfig& rc = _config.radioConf;
        pinMode(rc.pinRfSw, OUTPUT);
        digitalWrite(rc.pinRfSw, HIGH);

        _gps.begin();

        return _radio.begin(rc.frequencyMhz, rc.bandWidthKhz, rc.spreadingFactor, rc.codingRate,
            rc.networkPassword, rc.txPowerDbm, rc.preambleLength, rc.tcxoVoltage, rc.useRegulatorLDO);
    }

    void Transmitter::update()
    {
        _gps.update();
        if (_listening) {
            checkAck();
        }
    }

    void Transmitter::listenForAck()
    {
        digitalWrite(_config.radioConf.pinRfSw, HIGH);
        if (_radio.startReceive() == RADIOLIB_ERR_NONE) {
            _listening = true;
            _listenUntilMs = millis() + ACK_WINDOW_MS;
        }
    }

    void Transmitter::checkAck()
    {
        // DIO1 = 1 -> radio odebrało pakiet
        if (digitalRead(_config.radioConf.pinDio1) == HIGH) {
            uint8_t buf[RADIOLIB_SX126X_MAX_PACKET_LENGTH];
            size_t len = _radio.getPacketLength();
            int16_t state = _radio.readData(buf, len);

            AckMessage ack{};
            if (state == RADIOLIB_ERR_NONE && len == sizeof(AckMessage)) {
                memcpy(&ack, buf, sizeof(ack));
                if (ack.networkId == _config.radioConf.networkId && ack.kind == ACK_KIND &&
                    ack.deviceId == _config.deviceId) {
                    _helpComing = true;
                    _listening = false;
                    _radio.standby();
                    return;
                }
            }
            _radio.startReceive();
        }
        if (static_cast<int32_t>(millis() - _listenUntilMs) >= 0) {
            _listening = false;
            _radio.standby();
        }
    }

    bool Transmitter::sendSos(EmergencyType signalType)
    {
        const RadioConfig& rc = _config.radioConf;

        Message msg{};
        msg.networkId = rc.networkId;
        msg.messageType = static_cast<uint8_t>(signalType);
        msg.deviceId  = _config.deviceId;
        msg.seq       = _seq;

        GpsFix fix = _gps.fix();
        msg.gpsFix     = fix.valid ? 1 : 0;
        msg.satellites = fix.satellites;
        msg.latE7      = fix.valid ? static_cast<int32_t>(lround(fix.lat * 1e7)) : 0;
        msg.lonE7      = fix.valid ? static_cast<int32_t>(lround(fix.lon * 1e7)) : 0;

        digitalWrite(rc.pinRfSw, LOW);
        int16_t state = _radio.transmit(reinterpret_cast<uint8_t*>(&msg), sizeof(msg));
        digitalWrite(rc.pinRfSw, HIGH);

        if (state != RADIOLIB_ERR_NONE) {
            return false;
        }

        _seq++;
        if (!_helpComing) {
            listenForAck();
        }
        return true;
    }
}

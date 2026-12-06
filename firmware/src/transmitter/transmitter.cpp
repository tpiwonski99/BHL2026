#include <stdexcept>
#include <string.h>

#include "transmitter/transmitter.h"

namespace firmware {

    // Ile po wysłaniu SOS czekamy na potwierdzenie. Odbiornik odpowiada ~50 ms po odbiorze,
    // samo potwierdzenie leci ok. 150 ms (SF9) - 600 ms to spory zapas.
    static const uint32_t ACK_WINDOW_MS = 600;

    Transmitter::Transmitter(const TransmitterConfig& config) : _config(config), 
        _radio(new Module(config.radioConf.pinNss, config.radioConf.pinDio1, config.radioConf.pinReset, config.radioConf.pinBusy)),
        _gps(Serial1, config.pinGpsRx, config.gpsBaud)
    {

    }

    void Transmitter::begin()
    {
        const RadioConfig& rc = _config.radioConf;
        pinMode(rc.pinRfSw, OUTPUT);
        digitalWrite(rc.pinRfSw, HIGH); 

        int16_t state = _radio.begin(rc.frequencyMhz, rc.bandWidthKhz, rc.spreadingFactor, rc.codingRate, 
            rc.networkPassword, rc.txPowerDbm, rc.preambleLength, rc.tcxoVoltage, rc.useRegulatorLDO);
        
         if (state != RADIOLIB_ERR_NONE) {
            while (true) {                                   // zamiast throw – stoimy i powtarzamy błąd
                Serial.printf("Radio begin FAILED, kod: %d\n", state);
                delay(1000);
            }
         }
         Serial.println("Radio OK");

         _gps.begin();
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
        digitalWrite(_config.radioConf.pinRfSw, HIGH);                    // antena: słuchanie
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
                    if (!_helpComing) {
                        Serial.printf("POTWIERDZENIE od odbiornika %u (seq %u) - sluzby jada!\n", ack.receiverId, ack.seq);
                    }
                    _helpComing = true;
                    _listening = false;
                    _radio.standby();
                    return;
                }
            }
            _radio.startReceive();          // to nie nasze potwierdzenie - słuchamy dalej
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

        digitalWrite(rc.pinRfSw, LOW);                                    // antena: nadawanie
        int16_t state = _radio.transmit(reinterpret_cast<uint8_t*>(&msg), sizeof(msg));
        digitalWrite(rc.pinRfSw, HIGH);                                   // antena: słuchanie

        if (state != RADIOLIB_ERR_NONE) {
            Serial.printf("SOS nie wyslany, kod: %d\n", state);
            return false;
        }

        _seq++;
        if (!_helpComing) {
            listenForAck();          // po pierwszym potwierdzeniu już wiemy, że jadą - nie trzeba słuchać
        }

        if (fix.valid) {
            Serial.printf("SOS #%u wyslany | GPS %.6f, %.6f (sat %u)\n", _seq, fix.lat, fix.lon, fix.satellites);
        } else {
            Serial.printf("SOS #%u wyslany | GPS: brak pozycji (sat %u, odebrano %lu znakow, %lu poprawnych GGA)\n",
                          _seq, fix.satellites, (unsigned long)_gps.charsReceived(), (unsigned long)_gps.ggaCount());
            Serial.printf("    satelity w zasiegu: %u, najlepszy sygnal: %u dB-Hz (0 = nic nie slychac, >25 = dobrze)\n",
                          _gps.satellitesInView(), _gps.takeBestSnr());
            Serial.printf("    ostatnie GGA: %s\n", _gps.lastGga()[0] ? _gps.lastGga() : "(brak - nie przyszlo zadne zdanie GGA)");
        }
        return true;
    }
}
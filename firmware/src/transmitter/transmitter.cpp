#include <stdexcept>

#include "transmitter/transmitter.h"

namespace firmware {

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

         pinMode(_config.pinSosButton, INPUT_PULLUP);

         _gps.begin();
    }

    void Transmitter::update()
    {
        _gps.update();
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
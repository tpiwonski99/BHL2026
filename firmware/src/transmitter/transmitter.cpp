#include <stdexcept>

#include "transmitter/transmitter.h"

namespace firmware {

    Transmitter::Transmitter(const TransmitterConfig& config) : _config(config), 
        _radio(new Module(config.radioConf.pinNss, config.radioConf.pinDio1, config.radioConf.pinReset, config.radioConf.pinBusy))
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

         pinMode(_config.pinLed, OUTPUT);
        digitalWrite(_config.pinLed, LOW);
    }

    bool Transmitter::sendSos(EmergencyType signalType)
    {
        const RadioConfig& rc = _config.radioConf;

        Message msg{};
        msg.networkId = rc.networkId;
        msg.messageType = static_cast<uint8_t>(EmergencyType::MEDCIAL_HELP);
        msg.deviceId  = _config.deviceId;
        msg.seq       = _seq;

        digitalWrite(rc.pinRfSw, LOW);                                    // antena: nadawanie
        int16_t state = _radio.transmit(reinterpret_cast<uint8_t*>(&msg), sizeof(msg));
        digitalWrite(rc.pinRfSw, HIGH);                                   // antena: słuchanie

        if (state != RADIOLIB_ERR_NONE) {
            Serial.printf("SOS nie wyslany, kod: %d\n", state);
            return false;
        }

        _seq++;

        Serial.printf("SOS #%u wyslany\n", _seq);
        return true;
    }
}
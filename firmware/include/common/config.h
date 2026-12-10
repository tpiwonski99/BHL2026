#pragma once 

#include <cstdint>

namespace firmware {

    struct RadioConfig {
        // Piny modułu Wio-SX1262
        uint8_t pinNss   = 6;             // D4
        uint8_t pinDio1  = 3;             // D1
        uint8_t pinReset = 4;             // D2
        uint8_t pinBusy  = 5;             // D3
        uint8_t pinRfSw  = 7;             // D5

        uint8_t networkPassword = 0x12;
        uint8_t networkId = 0x42;

        float   frequencyMhz    = 869.525f;
        float   bandWidthKhz    = 125.0f;
        uint8_t spreadingFactor = 9;
        uint8_t codingRate      = 5;
        int8_t  txPowerDbm      = 0;
        uint16_t preambleLength = 8;
        float   tcxoVoltage     = 1.7f;
        bool    useRegulatorLDO = false;
    };

    struct ReceiverConfig {
        RadioConfig radioConf{};

        uint16_t deviceId = 100;

        uint8_t rssiWindow       = 5;
        float   rssiAt1m         = -42.0f;
        float   pathLossExponent = 2.3f;

        int16_t filterSenderId = -1;
    };


    struct TransmitterConfig {
        RadioConfig radioConf{};

        uint16_t deviceId = 1;

        uint8_t pinLedStatus = 2;          // D0
        bool    ledStatusActiveLow = true;
        uint8_t pinLedHelp   = 21;         // D6
        bool    ledHelpActiveLow = false;

        uint8_t  pinGpsRx = 20;           // D7
        uint32_t gpsBaud  = 9600;
    };
}

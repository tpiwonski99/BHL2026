#pragma once 

#include <cstdint>

namespace firmware {

    // Wspólne ustawienia radia - MUSZĄ być identyczne w nadajniku i odbiorniku
    struct RadioConfig {
        // --- Piny modułu Wio-SX1262 (numery GPIO w XIAO ESP32-C3, stałe - wynikają z płytki) ---
        uint8_t pinNss   = 6;             // D4 - wybór układu radia (SPI chip select)
        uint8_t pinDio1  = 3;             // D1 - radio zgłasza "wysłałem / odebrałem"
        uint8_t pinReset = 4;             // D2 - restart radia
        uint8_t pinBusy  = 5;             // D3 - radio zgłasza "jestem zajęte"
        uint8_t pinRfSw  = 7;             // D5 - przełącznik anteny: HIGH = odbiór, LOW = nadawanie

        // --- Sieć ---
        uint8_t networkPassword = 0x12;   // hasło sync word LoRa: radio ignoruje pakiety z innym
        uint8_t networkId = 0x42;         // nasz ID w treści wiadomości (odrzucamy cudze)

        // --- Parametry LoRa (kolejność jak w SX1262::begin) ---
        float   frequencyMhz    = 869.525f; // częstotliwość [MHz], pasmo do 500 mW i 10% czasu nadawania
        float   bandWidthKhz    = 125.0f;   // szerokość kanału [kHz], 125 = standard
        uint8_t spreadingFactor = 9;        // 7-12: wyżej = dalej, ale wolniej
        uint8_t codingRate      = 5;        // korekcja błędów 4/5 (5-8: wyżej = odporniej, wolniej)
        int8_t  txPowerDbm      = 0;        // moc nadawania [dBm]: biurko 0, teren 14
        uint16_t preambleLength = 8;        // długość "wstępu" przed wiadomością, 8 = standard
        float   tcxoVoltage     = 1.7f;     // napięcie zegara modułu Wio; gdy begin() zwraca błąd -> 1.8
        bool    useRegulatorLDO = false;    // false = wydajniejsza przetwornica DC-DC w radiu
    };

    struct ReceiverConfig {
        RadioConfig radioConf{};

        uint16_t deviceId = 100;          // numer odbiornika w sieci

        // --- Szacowanie odległości z siły sygnału (RSSI) ---
        uint8_t rssiWindow       = 5;       // z ilu ostatnich pomiarów liczymy średnie RSSI (max 32)
        float   rssiAt1m         = -42.0f;  // RSSI z 1 m od nadajnika [dBm] - do kalibracji
        float   pathLossExponent = 2.3f;    // jak szybko słabnie sygnał: 2 = otwarta przestrzeń, 3-4 = budynki

        int16_t filterSenderId = -1;      // -1 = słuchamy wszystkich nadajników, np. 1 = tylko nadajnik nr 1
    };


    struct TransmitterConfig {
        RadioConfig radioConf{};

        uint16_t deviceId = 1;            // numer nadajnika - odbiornik wie, kto wysłał

        // Diody - dwa sposoby podłączenia:
        //   do 3V3: 3V3 -> rezystor -> LED(+, dłuższa) -> LED(-, krótsza) -> pin   => świeci przy LOW  (ActiveLow = true)
        //   do GND: pin -> rezystor -> LED(+, dłuższa) -> LED(-, krótsza) -> GND   => świeci przy HIGH (ActiveLow = false)
        uint8_t pinLedStatus = 2;          // D0 - "układ działa": świeci cały czas (szybkie miganie = błąd radia)
        bool    ledStatusActiveLow = true; // dioda statusu podłączona do 3V3
        uint8_t pinLedHelp   = 21;         // D6 - "służby jadą": świeci od pierwszego potwierdzenia z odbiornika
        bool    ledHelpActiveLow = false;  // dioda "służby jadą" podłączona do GND

        // --- Moduł GPS (NEO-6M): podłączony tylko przewód TX modułu -> D7 ---
        uint8_t  pinGpsRx = 20;           // D7 - ESP odbiera tu dane z GPS (TX modułu)
        uint32_t gpsBaud  = 9600;         // NEO-6M domyślnie nadaje z prędkością 9600
    };
}

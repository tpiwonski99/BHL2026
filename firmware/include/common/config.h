#pragma once 

#include <cstdint>

namespace firmware {

    enum class EmergencyType : uint8_t { 
        UNDER_CONSTRUCTION = 1, 
        MEDCIAL_HELP = 2
    };

    // Wspólne ustawienia radia - MUSZĄ być identyczne w nadajniku i odbiorniku
    struct RadioConfig {
        uint8_t networkPassword = 0x12;   // hasło sync word LoRa: radio ignoruje pakiety z innym
        uint8_t networkId = 0x42;         // nasz ID w treści wiadomości (odrzucamy cudze)

        float frequencyMhz = 869.525f;    // częstotliwość [MHz], pasmo do 500 mW i 10% czasu nadawania
        float bandWidthKhz = 125.0f;      // szerokość kanału [kHz], 125 = standard
        int spreadingFactor = 9;          // 7-12: wyżej = dalej, ale wolniej
        
        int codingRate = 5;               // korekcja błędów 4/5 (5-8: wyżej = odporniej, wolniej)
        int txPowerDbm = 0;               // moc nadawania [dBm]: biurko 0, teren 14

        float tcxoVoltage = 1.7f;         // napięcie zegara modułu Wio; gdy begin() zwraca błąd -> 1.8
    };

    struct ReceiverConfig { 
        RadioConfig radioConf{};

        uint16_t deviceId = 100;          // numer odbiornika w sieci

    };


    struct TransmitterConfig {
        RadioConfig radioConf{};

        uint16_t deviceId = 1;            // numer nadajnika - odbiornik wie, kto wysłał

    };
}
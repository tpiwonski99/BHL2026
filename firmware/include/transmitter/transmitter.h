#pragma once 

#include <RadioLib.h>

#include "common/config.h"
#include "common/message.h"
#include "transmitter/gps.h"

namespace firmware {

    class Transmitter 
    {
    public: 
      
        Transmitter(const TransmitterConfig& config);  

        // pin initialization 
        void begin();

        // wołać jak najczęściej w loop() - czyta dane z GPS i sprawdza potwierdzenie z odbiornika
        void update();

        // Wysyła SOS, a potem przez chwilę nasłuchuje potwierdzenia (nie blokuje).
        bool sendSos(EmergencyType signalType);

        // true = przyszło co najmniej jedno potwierdzenie od odbiornika ratowników ("służby jadą").
        // Zostaje do wyłączenia zasilania; potem nasłuchujemy ponownie.
        bool helpComing() const { return _helpComing; }

    private:
        void listenForAck();
        void checkAck();

        TransmitterConfig _config{};
        SX1262 _radio;
        Gps _gps;
        uint16_t _seq = 0;

        bool _listening = false;         // radio czeka na potwierdzenie
        uint32_t _listenUntilMs = 0;
        bool _helpComing = false;
    };  
}

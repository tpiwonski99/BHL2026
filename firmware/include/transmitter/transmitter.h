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

        // wołać jak najczęściej w loop() - czyta dane z GPS
        void update();

        bool sendSos(EmergencyType signalType);

    private:
        TransmitterConfig _config{};
        SX1262 _radio;
        Gps _gps;
        uint16_t _seq = 0;
    };  
}

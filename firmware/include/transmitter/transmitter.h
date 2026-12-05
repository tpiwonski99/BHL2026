#pragma once 

#include <RadioLib.h>

#include "common/config.h"
#include "common/message.h"

namespace firmware {

    class Transmitter 
    {
    public: 
      
        Transmitter(const TransmitterConfig& config);  

        // pin initialization 
        void begin();

        bool sendSos(EmergencyType signalType);

    private:
        TransmitterConfig _config{};
        SX1262 _radio;
        uint16_t _seq = 0;
    };  
}
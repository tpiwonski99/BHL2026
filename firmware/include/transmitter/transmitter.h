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

        int16_t begin();

        void update();

        bool sendSos(EmergencyType signalType);

        bool helpComing() const { return _helpComing; }

    private:
        void listenForAck();
        void checkAck();

        TransmitterConfig _config{};
        SX1262 _radio;
        Gps _gps;
        uint16_t _seq = 0;

        bool _listening = false;
        uint32_t _listenUntilMs = 0;
        bool _helpComing = false;
    };  
}

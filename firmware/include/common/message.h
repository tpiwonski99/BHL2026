#pragma once
#include <cstdint>

namespace firmware {

    enum class EmergencyType : uint8_t { 
        UNDER_CONSTRUCTION = 1, 
        MEDCIAL_HELP = 2
    };

    struct Message {
        uint8_t  networkId;      // nasz ID sieci (0x42)
        uint8_t  messageType;    // MessageType
        uint16_t deviceId;       // kto wysłał
        uint16_t seq;            // numer kolejny wiadomości
    };
}

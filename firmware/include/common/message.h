#pragma once
#include <cstdint>

namespace firmware {

    enum class EmergencyType : uint8_t { 
        UNDER_CONSTRUCTION = 1, 
        MEDCIAL_HELP = 2
    };

    struct Message {
        uint8_t  networkId;
        uint8_t  messageType;
        uint16_t deviceId;
        uint16_t seq;
        uint8_t  gpsFix;
        uint8_t  satellites;
        int32_t  latE7;
        int32_t  lonE7;
    };

    static_assert(sizeof(Message) == 16, "Message musi miec 16 bajtow");
.
    constexpr uint8_t ACK_KIND = 0xA5;

    struct AckMessage {
        uint8_t  networkId;
        uint8_t  kind;
        uint16_t deviceId;
        uint16_t seq;
        uint16_t receiverId;
    };

    static_assert(sizeof(AckMessage) == 8, "AckMessage musi miec 8 bajtow");
}

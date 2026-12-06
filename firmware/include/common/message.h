#pragma once
#include <cstdint>

namespace firmware {

    enum class EmergencyType : uint8_t { 
        UNDER_CONSTRUCTION = 1, 
        MEDCIAL_HELP = 2
    };

    struct Message {
        uint8_t  networkId;      // nasz ID sieci (0x42)
        uint8_t  messageType;    // EmergencyType
        uint16_t deviceId;       // kto wysłał
        uint16_t seq;            // numer kolejny wiadomości
        uint8_t  gpsFix;         // 1 = nadajnik zna swoją pozycję z GPS, 0 = nie (lat/lon = 0)
        uint8_t  satellites;     // ilu satelitów widzi GPS
        int32_t  latE7;          // szerokość geograficzna * 10 000 000 (np. 52.2334300 -> 522334300)
        int32_t  lonE7;          // długość geograficzna  * 10 000 000
    };

    // Rozmiar musi się zgadzać w nadajniku i odbiorniku (16 bajtów, bez dziur między polami).
    static_assert(sizeof(Message) == 16, "Message musi miec 16 bajtow");

    // Potwierdzenie od odbiornika ratowników: "dostaliśmy Twoje SOS".
    // Nadajnik zapala wtedy diodę "służby jadą".
    constexpr uint8_t ACK_KIND = 0xA5;

    struct AckMessage {
        uint8_t  networkId;      // nasz ID sieci (0x42)
        uint8_t  kind;           // ACK_KIND - odróżnia potwierdzenie od innych pakietów
        uint16_t deviceId;       // któremu nadajnikowi potwierdzamy
        uint16_t seq;            // numer potwierdzanej wiadomości
        uint16_t receiverId;     // który odbiornik potwierdza
    };

    static_assert(sizeof(AckMessage) == 8, "AckMessage musi miec 8 bajtow");
}

#pragma once

#include <Arduino.h>

namespace firmware {

    // Aktualna pozycja z GPS
    struct GpsFix {
        bool     valid      = false;
        double   lat        = 0.0;
        double   lon        = 0.0;
        uint8_t  satellites = 0;
        uint32_t updatedMs  = 0;
    };

    // Prosty odczyt modułu GPS (np. NEO-6M): moduł co sekundę wysyła tekst (zdania NMEA),
    class Gps
    {
    public:
        Gps(HardwareSerial& port, uint8_t rxPin, uint32_t baud);

        void begin();
        void update();
        GpsFix fix() const;

    private:
        static constexpr uint32_t MAX_AGE_MS = 5000;

        HardwareSerial& _port;
        uint8_t  _rxPin;
        uint32_t _baud;

        char     _line[120]{};
        size_t   _len = 0;

        void handleGga();
        GpsFix   _fix{};

        void handleLine();
    };
}

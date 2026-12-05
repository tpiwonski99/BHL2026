#pragma once

#include <Arduino.h>

namespace firmware {

    // Aktualna pozycja z GPS
    struct GpsFix {
        bool     valid      = false;  // true = mamy świeżą pozycję
        double   lat        = 0.0;    // stopnie, + = północ
        double   lon        = 0.0;    // stopnie, + = wschód
        uint8_t  satellites = 0;      // ilu satelitów widzi moduł
        uint32_t updatedMs  = 0;      // millis() ostatniej dobrej pozycji
    };

    // Prosty odczyt modułu GPS (np. NEO-6M): moduł co sekundę wysyła tekst (zdania NMEA),
    // my czytamy z niego tylko zdanie GGA (pozycja + liczba satelitów).
    class Gps
    {
    public:
        Gps(HardwareSerial& port, uint8_t rxPin, uint32_t baud);

        void begin();
        void update();                       // wołać jak najczęściej w loop()
        GpsFix fix() const;                  // valid = false, gdy pozycja starsza niż 5 s
        uint32_t charsReceived() const { return _chars; }   // 0 = z GPS nic nie przychodzi (kabel?)
        uint32_t ggaCount() const { return _ggaCount; }      // ile poprawnych zdań GGA odczytaliśmy
        const char* lastGga() const { return _lastGga; }     // ostatnie zdanie GGA (do podglądu)

        // Diagnostyka anteny (zdania GSV): ile satelitów moduł "słyszy", nawet bez pozycji,
        // i jak mocny jest najlepszy sygnał [dB-Hz] od ostatniego odczytu (0 = nic nie słychać).
        uint8_t satellitesInView() const;
        uint8_t takeBestSnr();

    private:
        static constexpr uint32_t MAX_AGE_MS = 5000;

        HardwareSerial& _port;
        uint8_t  _rxPin;
        uint32_t _baud;

        char     _line[120]{};
        size_t   _len = 0;
        uint32_t _chars = 0;
        uint32_t _ggaCount = 0;
        char     _lastGga[120]{};
        uint8_t  _inView[6]{};       // satelity w zasięgu per system: GP, GL, GA, GB, GN, inne
        uint8_t  _bestSnr = 0;

        void handleGga();
        void handleGsv();
        GpsFix   _fix{};

        void handleLine();
    };
}

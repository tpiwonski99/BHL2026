#include "transmitter/gps.h"

#include <stdlib.h>
#include <string.h>

namespace firmware {

    namespace {
        // "5213.40580" (ddmm.mmmm) -> 52.2234300 stopni
        double nmeaToDegrees(const char* value, const char* hemisphere)
        {
            double v = atof(value);
            int degrees = static_cast<int>(v / 100);
            double result = degrees + (v - degrees * 100) / 60.0;
            if (hemisphere[0] == 'S' || hemisphere[0] == 'W') {
                result = -result;
            }
            return result;
        }

        // Suma kontrolna NMEA: XOR znaków między '$' a '*' musi się zgadzać z liczbą po '*'
        bool checksumOk(const char* line)
        {
            const char* star = strchr(line, '*');
            if (line[0] != '$' || star == nullptr) {
                return false;
            }
            uint8_t sum = 0;
            for (const char* c = line + 1; c < star; ++c) {
                sum ^= static_cast<uint8_t>(*c);
            }
            return sum == static_cast<uint8_t>(strtol(star + 1, nullptr, 16));
        }
    }

    Gps::Gps(HardwareSerial& port, uint8_t rxPin, uint32_t baud)
        : _port(port), _rxPin(rxPin), _baud(baud)
    {
    }

    void Gps::begin()
    {
        _port.setRxBufferSize(1024);                         // zapas na czas nadawania LoRa
        _port.begin(_baud, SERIAL_8N1, _rxPin, -1);          // -1: nie wysyłamy nic do GPS
    }

    void Gps::update()
    {
        while (_port.available()) {
            char c = static_cast<char>(_port.read());
            _chars++;
            if (c == '\r') {
                continue;
            }
            if (c == '\n') {
                _line[_len] = '\0';
                handleLine();
                _len = 0;
            } else if (_len < sizeof(_line) - 1) {
                _line[_len++] = c;
            } else {
                _len = 0;                                    // za długa linia = śmieci, zaczynamy od nowa
            }
        }
    }

    GpsFix Gps::fix() const
    {
        GpsFix f = _fix;
        if (f.valid && millis() - f.updatedMs > MAX_AGE_MS) {
            f.valid = false;
        }
        return f;
    }

    uint8_t Gps::satellitesInView() const
    {
        uint16_t sum = 0;
        for (uint8_t n : _inView) sum += n;
        return sum > 255 ? 255 : static_cast<uint8_t>(sum);
    }

    uint8_t Gps::takeBestSnr()
    {
        uint8_t v = _bestSnr;
        _bestSnr = 0;
        return v;
    }

    namespace {
        // Dzieli linię po przecinkach (puste pola też się liczą). Zwraca liczbę pól.
        size_t splitFields(char* line, char* fields[], size_t maxFields)
        {
            size_t count = 0;
            fields[count++] = line;
            for (char* p = line; *p && count < maxFields; ++p) {
                if (*p == ',' || *p == '*') {
                    *p = '\0';
                    fields[count++] = p + 1;
                }
            }
            return count;
        }

        size_t talkerIndex(const char* line)
        {
            switch (line[2]) {          // $GPxxx, $GLxxx, $GAxxx, $GBxxx, $GNxxx
                case 'P': return 0;
                case 'L': return 1;
                case 'A': return 2;
                case 'B': return 3;
                case 'N': return 4;
                default:  return 5;
            }
        }
    }

    void Gps::handleLine()
    {
        if (_len < 7 || _line[0] != '$') {
            return;
        }
        if (strncmp(_line + 3, "GGA", 3) == 0) {
            strncpy(_lastGga, _line, sizeof(_lastGga) - 1);   // kopia do podglądu (przed dzieleniem)
            if (checksumOk(_line)) {
                _ggaCount++;
                handleGga();
            }
        } else if (strncmp(_line + 3, "GSV", 3) == 0 && checksumOk(_line)) {
            handleGsv();
        }
    }

    void Gps::handleGga()
    {
        char* fields[16] = {};
        if (splitFields(_line, fields, 16) < 8) {
            return;
        }

        // GGA: 2 = szer., 3 = N/S, 4 = dł., 5 = E/W, 6 = jakość (0 = brak pozycji), 7 = satelity
        _fix.satellites = static_cast<uint8_t>(atoi(fields[7]));
        bool hasFix = atoi(fields[6]) > 0 && fields[2][0] != '\0' && fields[4][0] != '\0';
        if (!hasFix) {
            _fix.valid = false;
            return;
        }
        _fix.lat = nmeaToDegrees(fields[2], fields[3]);
        _fix.lon = nmeaToDegrees(fields[4], fields[5]);
        _fix.valid = true;
        _fix.updatedMs = millis();
    }

    void Gps::handleGsv()
    {
        // GSV: 1 = ile zdań, 2 = numer zdania, 3 = satelity w zasięgu, potem po 4 pola na satelitę:
        //      numer, wysokość, azymut, SNR (puste = satelita widoczny w almanachu, ale nie słychać go)
        size_t talker = talkerIndex(_line);
        char* fields[24] = {};
        size_t count = splitFields(_line, fields, 24);
        if (count < 4) {
            return;
        }
        _inView[talker] = static_cast<uint8_t>(atoi(fields[3]));
        for (size_t i = 7; i < count; i += 4) {
            if (fields[i][0] != '\0') {
                int snr = atoi(fields[i]);
                if (snr > _bestSnr) _bestSnr = static_cast<uint8_t>(snr);
            }
        }
    }
}

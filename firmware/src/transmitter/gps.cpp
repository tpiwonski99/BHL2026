#include "transmitter/gps.h"

#include <stdlib.h>
#include <string.h>

namespace firmware {

    namespace {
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
        _port.setRxBufferSize(1024);
        _port.begin(_baud, SERIAL_8N1, _rxPin, -1);
    }

    void Gps::update()
    {
        while (_port.available()) {
            char c = static_cast<char>(_port.read());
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
                _len = 0;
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

    namespace {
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
    }

    void Gps::handleLine()
    {
        if (_len < 7 || _line[0] != '$') {
            return;
        }
        if (strncmp(_line + 3, "GGA", 3) == 0 && checksumOk(_line)) {
            handleGga();
        }
    }

    void Gps::handleGga()
    {
        char* fields[16] = {};
        if (splitFields(_line, fields, 16) < 8) {
            return;
        }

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
}

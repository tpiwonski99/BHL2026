#pragma once

#include <Arduino.h>

namespace firmware {

    class SosSchedule {
    public:
        void begin(uint32_t now) { _startMs = now; _sentOnce = false; }
        bool due(uint32_t now) const;
        void sent(uint32_t now) { _lastSendMs = now; _sentOnce = true; }

    private:
        uint32_t _startMs = 0;
        uint32_t _lastSendMs = 0;
        bool _sentOnce = false;
    };

    class StatusLeds {
    public:
        StatusLeds(uint8_t pinStatus, bool statusActiveLow, uint8_t pinHelp, bool helpActiveLow)
            : _pinStatus(pinStatus), _pinHelp(pinHelp), _statusActiveLow(statusActiveLow), _helpActiveLow(helpActiveLow) {}

        void begin();
        void update(uint32_t now, bool radioOk, bool helpComing);

    private:
        static void set(uint8_t pin, bool activeLow, bool on) { digitalWrite(pin, on != activeLow ? HIGH : LOW); }

        uint8_t _pinStatus, _pinHelp;
        bool _statusActiveLow, _helpActiveLow;
    };
}

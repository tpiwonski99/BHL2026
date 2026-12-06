#pragma once

#include <Arduino.h>

namespace firmware {

    // Kiedy wysyłać SOS: od włączenia zasilania co 2 s przez 2 min, potem co 30 s (oszczędza baterię).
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

    // Dwie diody nadajnika:
    //  - status: świeci cały czas = układ działa; szybkie miganie = radio nie wysyła; zgaszona = radio nie wystartowało
    //  - pomoc:  zapala się po pierwszym potwierdzeniu od odbiornika ratowników ("służby jadą") i już świeci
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

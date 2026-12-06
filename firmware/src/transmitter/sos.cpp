#include "transmitter/sos.h"

namespace firmware {

    namespace {
        const uint32_t FAST_INTERVAL_MS = 2000;    // na początku często (dużo pomiarów dla ratowników)
        const uint32_t FAST_PHASE_MS    = 120000;  // jak długo wysyłamy często (2 min)
        const uint32_t SLOW_INTERVAL_MS = 30000;   // potem rzadziej, żeby oszczędzać baterię

        const uint32_t ERROR_BLINK_MS   = 150;     // szybkie miganie przy błędzie radia

    }

    bool SosSchedule::due(uint32_t now) const
    {
        if (!_sentOnce) return true;
        uint32_t interval = (now - _startMs < FAST_PHASE_MS) ? FAST_INTERVAL_MS : SLOW_INTERVAL_MS;
        return now - _lastSendMs >= interval;
    }

    void StatusLeds::begin()
    {
        // Najpierw stan "zgaszona", dopiero potem wyjście - GPIO2 wpływa na start ESP
        set(_pinStatus, _statusActiveLow, false);
        pinMode(_pinStatus, OUTPUT);
        set(_pinHelp, _helpActiveLow, false);
        pinMode(_pinHelp, OUTPUT);
    }

    void StatusLeds::update(uint32_t now, bool radioOk, bool helpComing)
    {
        if (radioOk) {
            set(_pinStatus, _statusActiveLow, true);                // działa = świeci cały czas
        } else {
            set(_pinStatus, _statusActiveLow, (now / ERROR_BLINK_MS) % 2 == 0);
        }
        set(_pinHelp, _helpActiveLow, helpComing);
    }
}

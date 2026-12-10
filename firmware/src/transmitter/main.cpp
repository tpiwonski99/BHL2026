#include <Arduino.h>
#include "transmitter/transmitter.h"
#include "transmitter/sos.h"

firmware::TransmitterConfig config;
firmware::Transmitter transmitter(config);
firmware::SosSchedule schedule;
firmware::StatusLeds leds(config.pinLedStatus, config.ledStatusActiveLow,
                          config.pinLedHelp, config.ledHelpActiveLow);

bool radioReady = false;   // radio uruchomione poprawnie
bool radioOk = false;      // ostatnie SOS wysłane poprawnie

void setup() {
    leds.begin();
    radioReady = transmitter.begin() == RADIOLIB_ERR_NONE;
    radioOk = radioReady;
    schedule.begin(millis());
}

void loop() {
    transmitter.update();

    uint32_t now = millis();
    if (radioReady && schedule.due(now)) {
        radioOk = transmitter.sendSos(firmware::EmergencyType::MEDCIAL_HELP);
        schedule.sent(millis());
    }
    leds.update(millis(), radioOk, transmitter.helpComing());
}

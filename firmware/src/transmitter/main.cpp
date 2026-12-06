#include <Arduino.h>
#include "transmitter/transmitter.h"
#include "transmitter/sos.h"

firmware::TransmitterConfig config;
firmware::Transmitter transmitter(config);
firmware::SosSchedule schedule;                                       // kiedy wysyłać
firmware::StatusLeds leds(config.pinLedStatus, config.ledStatusActiveLow,   // "układ działa"
                          config.pinLedHelp, config.ledHelpActiveLow);      // "służby jadą"

bool radioOk = true;   // ostatnie SOS wysłane bez błędu

void setup() {
    leds.begin();                // od razu: diody zgaszone (GPIO2 nie może być LOW przy starcie)
    Serial.begin(115200);
    delay(2000);
    transmitter.begin();
    schedule.begin(millis());    // SOS nadaje samo od włączenia zasilania
}

void loop() {
    // Bez delay(): GPS cały czas wysyła dane i trzeba je na bieżąco czytać,
    // a radio po każdym SOS chwilę czeka na potwierdzenie z odbiornika.
    transmitter.update();

    uint32_t now = millis();
    if (schedule.due(now)) {
        radioOk = transmitter.sendSos(firmware::EmergencyType::MEDCIAL_HELP);
        schedule.sent(millis());
    }
    leds.update(millis(), radioOk, transmitter.helpComing());
}

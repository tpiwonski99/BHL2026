#include <Arduino.h>
#include "transmitter/transmitter.h"

firmware::TransmitterConfig config;
firmware::Transmitter transmitter(config);

const uint32_t SEND_INTERVAL_MS = 2000;   // co ile wysyłamy SOS
uint32_t lastSendMs = 0;

void setup() {
    Serial.begin(115200);
    delay(2000);                 
    transmitter.begin();
}

void loop() {
    // Bez delay(): GPS cały czas wysyła dane i trzeba je na bieżąco czytać
    transmitter.update();

    if (millis() - lastSendMs >= SEND_INTERVAL_MS) {
        lastSendMs = millis();
        transmitter.sendSos(firmware::EmergencyType::MEDCIAL_HELP);
    }
}

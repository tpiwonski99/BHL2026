#include <Arduino.h>
#include "transmitter/transmitter.h"

firmware::TransmitterConfig config;
firmware::Transmitter transmitter(config);

void setup() {
    Serial.begin(115200);
    delay(2000);                 
    transmitter.begin();
}

void loop() {
    transmitter.sendSos(firmware::EmergencyType::MEDCIAL_HELP);
    delay(2000);
}
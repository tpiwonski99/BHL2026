#include <Arduino.h>
#include "receiver/receiver.h"

firmware::ReceiverConfig config;
firmware::Receiver receiver(config);

void setup() {
    Serial.begin(115200);
    delay(2000);

    int16_t state = receiver.begin();
    if (state != RADIOLIB_ERR_NONE) {
        while (true) {
            Serial.printf("Radio begin FAILED, kod: %d\n", state);
            delay(1000);
        }
    }
}

void loop() {
    receiver.update();
}

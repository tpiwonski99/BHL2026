#include <Arduino.h>
#include "receiver/receiver.h"

firmware::ReceiverConfig config;
firmware::Receiver receiver(config);

void setup() {
    Serial.begin(115200);
    delay(2000);                 // czas na otwarcie monitora portu

    int16_t state = receiver.begin();
    if (state != RADIOLIB_ERR_NONE) {
        while (true) {           // powtarzamy, żeby błąd był widoczny nawet po późnym otwarciu monitora
            Serial.printf("Radio begin FAILED, kod: %d\n", state);
            delay(1000);
        }
    }
    Serial.println("Radio OK - odbiornik slucha");
}

void loop() {
    receiver.update();
}

#pragma once

#include <Arduino.h>
#include <RadioLib.h>

#include "common/config.h"
#include "common/message.h"

namespace firmware {

class Receiver {
public:
    Receiver(const ReceiverConfig& config);

    // Zwraca RADIOLIB_ERR_NONE (0) gdy radio wystartowało, inaczej kod błędu RadioLib.
    int16_t begin();

    // Wołać w loop() - nie blokuje.
    void update();

    float getAverageRssi() const;
    float estimateDistanceMeters() const;

private:
    ReceiverConfig _config;     // kopia, nie referencja - oryginał może zniknąć
    SX1262 _radio;

    // Ustawiane w przerwaniu, gdy radio odbierze pakiet.
    static volatile bool s_packetReceived;
    static void IRAM_ATTR onPacketReceived();

    static constexpr size_t MAX_RSSI_SAMPLES = 32;
    float _rssiSamples[MAX_RSSI_SAMPLES]{};
    size_t _rssiCount = 0;
    size_t _rssiIndex = 0;

    void handlePacket();
    void recordRssi(float rssi);
    void printPacket(const Message& msg, float rssi, float snr);
    void sendAck(const Message& msg);
};

} // namespace firmware

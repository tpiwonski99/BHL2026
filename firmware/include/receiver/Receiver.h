#pragma once

#include <Arduino.h>
#include <RadioLib.h>
#include <SPI.h>
#include "config.h"

namespace firmware {

struct LoraPinsConfig {
    uint8_t nss = D7;       // dopasuj do podłączenia Wio-SX1262 na XIAO ESP32-C3
    uint8_t dio1 = D1;
    uint8_t reset = D0;
    uint8_t busy = D3;
    uint8_t rfSw = 0xFF;    // 0xFF jeśli nie sterujesz ręcznie pinem RF_SW
};

struct ReceiverIoConfig {
    int8_t ledPin = -1;
    int8_t buzzerPin = -1;
    uint32_t serialBaud = 115200;
    uint8_t rssiWindow = 5;
    float rssiAt1m = -40.0f;
    float pathLossExponent = 2.7f;
    float hotColdThresholdM = 20.0f;
    int16_t filterSenderId = -1; // -1 = wszystkie nadajniki, >= 0 = konkretny deviceId
};

struct __attribute__((packed)) EmergencyPacket {
    uint8_t networkId;
    uint16_t senderId;
    uint8_t emergencyType; // rzutowane z EmergencyType
    uint16_t sequence;
};

class Receiver {
public:
    Receiver(const ReceiverConfig& rxConfig,
             const LoraPinsConfig& pins = LoraPinsConfig{},
             const ReceiverIoConfig& io = ReceiverIoConfig{});

    bool begin();
    void update();

    float getAverageRssi() const;
    float estimateDistanceMeters() const;

private:
    const ReceiverConfig& _rxConfig;
    const LoraPinsConfig& _pins;
    const ReceiverIoConfig& _io;

    Module _module;
    SX1262 _radio;

    static constexpr size_t MAX_RSSI_SAMPLES = 32;
    float _rssiSamples[MAX_RSSI_SAMPLES]{};
    size_t _rssiCount = 0;
    size_t _rssiIndex = 0;

    bool _alarmActive = false;
    EmergencyType _lastEmergency = EmergencyType::UNDER_CONSTRUCTION;
    uint32_t _lastPulseMs = 0;
    bool _pulseState = false;

    void configureRfSwitchRx();
    void recordRssi(float rssi);
    void processPacket(const EmergencyPacket& pkt, float rssi, float snr);
    void updateAlert(float distanceM);
};

} // namespace firmware
# BHL 2026 – ISKRa

<img src="./docs/photos/team.jpg" width="800"/>

# 🥉 BHL 2026 Hardware, 3rd place: ISKRa

**ISKRa** is an emergency SOS system that keeps working when the power grid, the mobile network and the Internet are down.

A resident turns on a small LoRa transmitter. It sends an SOS with its GPS position over 868 MHz radio, and a rescue team's base station shows the call on a map, even when the transmitter has no GPS fix.

Built during **BEST Hacking League 2026** by team **GIGA KNR**.

---

## Demo

### Base station app

https://github.com/user-attachments/assets/a1f779c4-c357-4bb3-9767-51419defa410

### Finding the transmitter with a phone

https://github.com/user-attachments/assets/f14dc63f-78dc-42a0-b96b-b47e65aaec2f

---

## Why

When a blackout lasts for hours, mobile base stations and the Internet go dark, and calling 112 is no longer possible. 

In the first hours of a crisis, firefighters (PSP and OSP) have to find out on their own where people need help. ISKRa gives residents a way to call for help and gives rescuers a live map of those calls, with no infrastructure in between.

---

## Key Features

### SOS Transmitter

* **Works without any network:** XIAO ESP32-C3 with a Wio-SX1262 LoRa module (869.525 MHz, SF9, 125 kHz).
* **GPS position:** the GY-GPS6MV2 module adds the position to every message when it has a fix.
* **Starts on power-up:** turning the transmitter on starts the SOS. It sends every 2 s for the first 2 minutes, then every 30 s to save energy.
* **"Help is coming" LED:** the base station confirms every message (ACK), and the transmitter lights a LED, so the person knows they were heard.
* **Status LED:** steady when the radio works, fast blinking on a radio error.
* **Manual power:** a battery pack plus a hand-cranked DC motor working as a generator (bridge rectifier, capacitors and an XL4015 step-down converter).

### Receiver

* The same XIAO ESP32-C3 and Wio-SX1262 pair, powered from the Raspberry Pi.
* Sends an ACK for every SOS and passes each message to the Raspberry Pi over UART as one JSON line.

### Base Station Application

* **Live map:** a Flask web app on a Raspberry Pi 4 with a Leaflet map and a live message feed. Map tiles are cached, so the map keeps working offline.
* **Locating without GPS:** when a transmitter has no GPS fix, the rescuer walks around with a phone. The app combines the phone's position with the signal strength (RSSI) of each message and estimates the area the SOS came from.
* **"How close are you" panel:** distance and direction to the transmitter, with the signal getting "warmer" or "colder".
* **Rescuer's screen:** a 2.9" Waveshare e-paper display (or a small OLED) with a compass arrow, distance and transmitter status.
* **Phone access:** HTTPS mode, so the phone browser can share its GPS position.
* **Logging:** every received message is saved to CSV.
* **Demo and simulator modes:** show the whole system without any hardware.

### Radio Message

A 16-byte binary packet: network ID, message type, device ID, sequence number, GPS fix, number of satellites, latitude and longitude. The ACK is 8 bytes. The sequence numbers let the base station count lost messages and transmitter restarts.

---

## Repository Structure

```
base-station/    Raspberry Pi app (Python, Flask)
firmware/        ESP32-C3 firmware for the transmitter and the receiver (PlatformIO)
hardware/        KiCad schematics of the transmitter and the receiver
docs/            schematics (PDF, SVG) and photos from the hackathon
models/          STL files of the enclosures
platformio.ini   firmware build configuration
```

---

## Getting Started

### Firmware

Requires [PlatformIO](https://platformio.org/).

```
pio run -e transmitter -t upload
pio run -e receiver -t upload
```

### Base Station

```
cd base-station
pip install -r requirements.txt

python run.py --demo                     # demo, no hardware needed
python run.py --simulate                 # simulated transmitters
python run.py --port /dev/ttyACM0        # real receiver (COM4 on Windows)
```

Then open `http://localhost:8000`.

Optional flags:

* `--https`: HTTPS for phones (needed for GPS in the browser).
* `--display epd2in9_V3`: e-paper screen (also `epd2in9_V2`, `epd2in9`, `ssd1306`, `sh1106`).

Run `python run.py --help` to see all options.

---

## Schematics

### Transmitter

<img src="./docs/transmitter_schematic.svg" width="800"/>

### Receiver

<img src="./docs/receiver_schematic.svg" width="800"/>

The KiCad projects are in [`hardware/`](./hardware). PDF versions are in [`docs/`](./docs).

---

## 3D Models

The enclosures were 3D printed (FDM). The parts are joined with screws and heat-set brass inserts, so they are easy to open for service.

STL files will be added soon.

---

## Gallery

<img src="./docs/photos/photo1.jpg" height="600"/>
<img src="./docs/photos/photo2.jpg" height="600"/>

---

## Team

* Tymoteusz Piwoński
* Jakub Dzięciołowski
* Paweł Witczak
* Wojciech Ernestowicz
* Jonasz Mularski

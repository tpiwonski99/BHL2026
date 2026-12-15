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

Drag to rotate both assembled enclosures and scroll to zoom. The transmitter is on the left and the receiver is on the right. This simplified preview shows the printed parts only.

```stl
solid ISKRa
facet normal 1 0.009 -0.004
outer loop
vertex 14.79 58.29 14.15
vertex 15.84 -53.74 30
vertex 15.75 -56.39 0
endloop
endfacet
facet normal -0.004 0.979 -0.205
outer loop
vertex 14.79 58.29 14.15
vertex -139.11 57.11 11.86
vertex -136.63 60.93 30
endloop
endfacet
facet normal -0.994 -0.076 -0.082
outer loop
vertex 12.86 -51.08 30
vertex 15.75 -56.39 0
vertex 14.43 -61.43 20.57
endloop
endfacet
facet normal 0.994 0.076 0.082
outer loop
vertex 12.86 -51.08 30
vertex 14.43 -61.43 20.57
vertex 15.75 -56.39 0
endloop
endfacet
facet normal -0.152 -0.976 -0.154
outer loop
vertex 10 -57.5 0
vertex 14.43 -61.43 20.57
vertex -62.92 -50.84 30
endloop
endfacet
facet normal 0.98 -0.198 0.015
outer loop
vertex 15.84 -53.74 30
vertex 14.43 -61.43 20.57
vertex 15.75 -56.39 0
endloop
endfacet
facet normal 0.033 -0.956 0.292
outer loop
vertex -62.92 -50.84 30
vertex -138.79 -58.29 14.22
vertex 10 -57.5 0
endloop
endfacet
facet normal -0.998 0 0.069
outer loop
vertex 11 54.5 3
vertex 11 -54.5 3
vertex 12.86 -51.08 30
endloop
endfacet
facet normal 0 0.992 -0.126
outer loop
vertex 11 -54.5 3
vertex -135 -54.5 3
vertex 12.86 -51.08 30
endloop
endfacet
facet normal 0.003 0.99 -0.143
outer loop
vertex 12.86 -51.08 30
vertex -135 -54.5 3
vertex -62.92 -50.84 30
endloop
endfacet
facet normal 0.053 -0.244 0.968
outer loop
vertex -93.6 25.91 1.52
vertex 11 54.5 3
vertex -139.11 57.11 11.86
endloop
endfacet
facet normal -0.061 -0.248 -0.967
outer loop
vertex -139.11 57.11 11.86
vertex 11 54.5 3
vertex 12.86 -51.08 30
endloop
endfacet
facet normal 0.353 -0.198 -0.914
outer loop
vertex -135 -54.5 3
vertex -93.6 25.91 1.52
vertex -62.92 -50.84 30
endloop
endfacet
facet normal 0.488 0.468 0.736
outer loop
vertex -62.92 -50.84 30
vertex -93.6 25.91 1.52
vertex -139.11 57.11 11.86
endloop
endfacet
facet normal 0.105 0.141 0.984
outer loop
vertex 14.79 58.29 14.15
vertex -136.63 60.93 30
vertex 12.86 -51.08 30
endloop
endfacet
facet normal -0.582 -0.776 0.243
outer loop
vertex 12.86 -51.08 30
vertex -136.63 60.93 30
vertex -139.11 57.11 11.86
endloop
endfacet
facet normal -0.205 0.019 0.978
outer loop
vertex -139.11 57.11 11.86
vertex -138.79 -58.29 14.22
vertex -62.92 -50.84 30
endloop
endfacet
facet normal -0.002 -0.674 0.739
outer loop
vertex 14.43 -61.43 20.57
vertex 12.86 -51.08 30
vertex -62.92 -50.84 30
endloop
endfacet
facet normal -0.544 -0.609 0.578
outer loop
vertex 14.43 -61.43 20.57
vertex 15.84 -53.74 30
vertex 12.86 -51.08 30
endloop
endfacet
facet normal 0.125 0.14 0.982
outer loop
vertex 12.86 -51.08 30
vertex 15.84 -53.74 30
vertex 14.79 58.29 14.15
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 11 -54.5 3
vertex -84.67 -51.04 3
vertex -135 -54.5 3
endloop
endfacet
facet normal -0.437 0 0.899
outer loop
vertex 11 54.5 3
vertex 7.71 20.9 1.4
vertex 11 -54.5 3
endloop
endfacet
facet normal 0.024 -0.139 0.99
outer loop
vertex 11 54.5 3
vertex -93.6 25.91 1.52
vertex -21.36 39.38 1.66
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -83.25 21.8 3
vertex -23.78 37.68 3
vertex -83.49 21.91 3
endloop
endfacet
facet normal -0.203 0.768 0.608
outer loop
vertex -83.49 21.91 3
vertex -23.78 37.68 3
vertex -21.36 39.38 1.66
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -23.78 37.68 3
vertex -83.25 21.8 3
vertex -23.87 37.35 3
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -23.87 37.35 3
vertex -83.25 21.8 3
vertex -83.04 21.65 3
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -23.87 37.35 3
vertex -83.04 21.65 3
vertex -23.9 37 3
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -23.9 37 3
vertex -83.04 21.65 3
vertex -82.85 21.46 3
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -23.9 37 3
vertex -82.85 21.46 3
vertex -23.87 36.65 3
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -23.87 36.65 3
vertex -82.85 21.46 3
vertex -82.7 21.25 3
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -23.87 36.65 3
vertex -82.7 21.25 3
vertex -23.78 36.32 3
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -23.78 36.32 3
vertex -82.7 21.25 3
vertex -82.59 21.01 3
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -23.78 36.32 3
vertex -82.59 21.01 3
vertex -23.63 36 3
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -23.63 36 3
vertex -82.59 21.01 3
vertex -82.52 20.76 3
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -23.63 36 3
vertex -82.52 20.76 3
vertex -23.43 35.71 3
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -23.43 35.71 3
vertex -82.52 20.76 3
vertex -82.5 20.5 3
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -23.43 35.71 3
vertex -82.5 20.5 3
vertex -23.19 35.47 3
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -23.19 35.47 3
vertex -82.5 20.5 3
vertex -82.52 20.24 3
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -23.19 35.47 3
vertex -82.52 20.24 3
vertex -22.9 35.27 3
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -22.9 35.27 3
vertex -82.52 20.24 3
vertex -82.59 19.99 3
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -22.9 35.27 3
vertex -82.59 19.99 3
vertex -82.7 19.75 3
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -22.9 35.27 3
vertex -82.7 19.75 3
vertex -22.58 35.12 3
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -22.58 35.12 3
vertex -82.7 19.75 3
vertex -82.85 19.54 3
endloop
endfacet
facet normal 0.243 -0.94 0.239
outer loop
vertex -22.58 35.12 3
vertex -82.85 19.54 3
vertex -20.4 35.27 1.37
endloop
endfacet
facet normal 0.016 0.042 0.999
outer loop
vertex -20.4 35.27 1.37
vertex -82.85 19.54 3
vertex 4.45 21.47 1.56
endloop
endfacet
facet normal 0.001 0.562 0.827
outer loop
vertex 4.45 21.47 1.56
vertex -82.85 19.54 3
vertex 5.04 19.35 3
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 5.04 19.35 3
vertex -82.85 19.54 3
vertex -83.04 19.35 3
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 5.04 19.35 3
vertex -83.04 19.35 3
vertex 5.04 -48.35 3
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 5.04 -48.35 3
vertex -83.04 19.35 3
vertex -83.04 -48.35 3
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 5.04 -48.35 3
vertex -83.04 -48.35 3
vertex 4.85 -48.54 3
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 4.85 -48.54 3
vertex -83.04 -48.35 3
vertex -82.85 -48.54 3
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 4.85 -48.54 3
vertex -82.85 -48.54 3
vertex 4.7 -48.75 3
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 4.7 -48.75 3
vertex -82.85 -48.54 3
vertex -82.7 -48.75 3
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 4.7 -48.75 3
vertex -82.7 -48.75 3
vertex 4.59 -48.99 3
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 4.59 -48.99 3
vertex -82.7 -48.75 3
vertex -82.59 -48.99 3
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 4.59 -48.99 3
vertex -82.59 -48.99 3
vertex 4.52 -49.24 3
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 4.52 -49.24 3
vertex -82.59 -48.99 3
vertex -82.52 -49.24 3
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 4.52 -49.24 3
vertex -82.52 -49.24 3
vertex 4.5 -49.5 3
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 4.5 -49.5 3
vertex -82.52 -49.24 3
vertex -82.5 -49.5 3
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 4.5 -49.5 3
vertex -82.5 -49.5 3
vertex 4.52 -49.76 3
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 4.52 -49.76 3
vertex -82.5 -49.5 3
vertex -82.52 -49.76 3
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 4.52 -49.76 3
vertex -82.52 -49.76 3
vertex 4.59 -50.01 3
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 4.59 -50.01 3
vertex -82.52 -49.76 3
vertex -82.59 -50.01 3
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 4.59 -50.01 3
vertex -82.59 -50.01 3
vertex 4.7 -50.25 3
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 4.7 -50.25 3
vertex -82.59 -50.01 3
vertex -82.7 -50.25 3
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 4.7 -50.25 3
vertex -82.7 -50.25 3
vertex 4.85 -50.46 3
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 4.85 -50.46 3
vertex -82.7 -50.25 3
vertex -82.85 -50.46 3
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 4.85 -50.46 3
vertex -82.85 -50.46 3
vertex 5.04 -50.65 3
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 5.04 -50.65 3
vertex -82.85 -50.46 3
vertex -83.04 -50.65 3
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 5.04 -50.65 3
vertex -83.04 -50.65 3
vertex 5.25 -50.8 3
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 5.25 -50.8 3
vertex -83.04 -50.65 3
vertex -83.25 -50.8 3
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 5.25 -50.8 3
vertex -83.25 -50.8 3
vertex 11 -54.5 3
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 11 -54.5 3
vertex -83.25 -50.8 3
vertex -84.67 -51.04 3
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -83.04 19.35 3
vertex -83.25 19.2 3
vertex -83.04 -48.35 3
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -83.04 -48.35 3
vertex -83.25 19.2 3
vertex -83.25 -48.2 3
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -83.25 -48.2 3
vertex -83.25 19.2 3
vertex -83.49 19.09 3
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -83.25 -48.2 3
vertex -83.49 19.09 3
vertex -83.49 -48.09 3
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -83.49 -48.09 3
vertex -83.49 19.09 3
vertex -83.74 19.02 3
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -83.49 -48.09 3
vertex -83.74 19.02 3
vertex -83.74 -48.02 3
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -83.74 -48.02 3
vertex -83.74 19.02 3
vertex -84 19 3
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -83.74 -48.02 3
vertex -84 19 3
vertex -84 -48 3
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -84 -48 3
vertex -84 19 3
vertex -84.26 -48.02 3
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -84.26 -48.02 3
vertex -84 19 3
vertex -84.26 19.02 3
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -84.26 -48.02 3
vertex -84.26 19.02 3
vertex -84.51 19.09 3
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -84.26 -48.02 3
vertex -84.51 19.09 3
vertex -84.51 -48.09 3
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -84.51 -48.09 3
vertex -84.51 19.09 3
vertex -84.75 19.2 3
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -84.51 -48.09 3
vertex -84.75 19.2 3
vertex -85.48 -48.86 3
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -85.48 -48.86 3
vertex -84.75 19.2 3
vertex -135 -54.5 3
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -85.48 -48.86 3
vertex -135 -54.5 3
vertex -84.67 -51.04 3
endloop
endfacet
facet normal -0.109 0.075 0.991
outer loop
vertex -84.75 19.2 3
vertex -93.6 25.91 1.52
vertex -135 -54.5 3
endloop
endfacet
facet normal 0.057 0.045 0.997
outer loop
vertex -6.74 37 1.49
vertex 4.45 21.47 1.56
vertex 7.71 20.9 1.4
endloop
endfacet
facet normal -0.042 -0.043 0.998
outer loop
vertex -6.74 37 1.49
vertex 7.71 20.9 1.4
vertex 11 54.5 3
endloop
endfacet
facet normal -0.002 -0.084 0.996
outer loop
vertex -6.74 37 1.49
vertex 11 54.5 3
vertex -21.36 39.38 1.66
endloop
endfacet
facet normal 0.035 0.023 0.999
outer loop
vertex 11 -54.5 3
vertex 7.71 20.9 1.4
vertex 7.3 -48.75 3
endloop
endfacet
facet normal -0.694 -0.447 0.564
outer loop
vertex 11 -54.5 3
vertex 7.3 -48.75 3
vertex 7.22 -50.9 1.2
endloop
endfacet
facet normal 0.943 0.002 0.332
outer loop
vertex 7.71 20.9 1.4
vertex 7.15 19.54 3
vertex 7.3 -48.75 3
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 7.3 -48.75 3
vertex 7.15 19.54 3
vertex 7.15 -48.54 3
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 7.15 -48.54 3
vertex 7.15 19.54 3
vertex 6.96 19.35 3
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 7.15 -48.54 3
vertex 6.96 19.35 3
vertex 6.96 -48.35 3
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 6.96 -48.35 3
vertex 6.96 19.35 3
vertex 6.75 19.2 3
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 6.96 -48.35 3
vertex 6.75 19.2 3
vertex 6.75 -48.2 3
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 6.75 -48.2 3
vertex 6.75 19.2 3
vertex 6.51 19.09 3
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 6.75 -48.2 3
vertex 6.51 19.09 3
vertex 6.51 -48.09 3
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 6.51 -48.09 3
vertex 6.51 19.09 3
vertex 6.26 19.02 3
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 6.51 -48.09 3
vertex 6.26 19.02 3
vertex 6.26 -48.02 3
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 6.26 -48.02 3
vertex 6.26 19.02 3
vertex 6 19 3
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 6.26 -48.02 3
vertex 6 19 3
vertex 6 -48 3
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 6 -48 3
vertex 6 19 3
vertex 5.74 -48.02 3
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 5.74 -48.02 3
vertex 6 19 3
vertex 5.74 19.02 3
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 5.74 -48.02 3
vertex 5.74 19.02 3
vertex 5.49 -48.09 3
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 5.49 -48.09 3
vertex 5.74 19.02 3
vertex 5.49 19.09 3
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 5.49 -48.09 3
vertex 5.49 19.09 3
vertex 5.25 -48.2 3
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 5.25 -48.2 3
vertex 5.49 19.09 3
vertex 5.25 19.2 3
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 5.25 -48.2 3
vertex 5.25 19.2 3
vertex 5.04 -48.35 3
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 5.04 -48.35 3
vertex 5.25 19.2 3
vertex 5.04 19.35 3
endloop
endfacet
facet normal 0.475 0.738 0.479
outer loop
vertex 11 -54.5 3
vertex 7.22 -50.9 1.2
vertex 5.25 -50.8 3
endloop
endfacet
facet normal -0.047 0.241 0.97
outer loop
vertex -83.49 21.91 3
vertex -21.36 39.38 1.66
vertex -93.6 25.91 1.52
endloop
endfacet
facet normal 0 -0.07 0.998
outer loop
vertex -6.74 37 1.49
vertex -21.36 39.38 1.66
vertex -20.4 35.27 1.37
endloop
endfacet
facet normal -0.009 -0.002 1
outer loop
vertex -6.74 37 1.49
vertex -20.4 35.27 1.37
vertex 4.45 21.47 1.56
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex -23.87 36.65 0
vertex -82.85 21.46 0
vertex -23.9 37 0
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex -23.9 37 0
vertex -82.85 21.46 0
vertex -83.04 21.65 0
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex -23.9 37 0
vertex -83.04 21.65 0
vertex -23.87 37.35 0
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex -23.87 37.35 0
vertex -83.04 21.65 0
vertex -83.25 21.8 0
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex -23.87 37.35 0
vertex -83.25 21.8 0
vertex -23.78 37.68 0
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex -23.78 37.68 0
vertex -83.25 21.8 0
vertex -23.63 38 0
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex -23.63 38 0
vertex -83.25 21.8 0
vertex -83.49 21.91 0
endloop
endfacet
facet normal -0.237 0.881 -0.409
outer loop
vertex -23.63 38 0
vertex -83.49 21.91 0
vertex -21.36 39.38 1.66
endloop
endfacet
facet normal -0.045 0.253 -0.966
outer loop
vertex -21.36 39.38 1.66
vertex -83.49 21.91 0
vertex -93.6 25.91 1.52
endloop
endfacet
facet normal -0.131 0.708 -0.694
outer loop
vertex -21.36 39.38 1.66
vertex -93.6 25.91 1.52
vertex 14.79 58.29 14.15
endloop
endfacet
facet normal 0.065 0.461 -0.885
outer loop
vertex -21.36 39.38 1.66
vertex 14.79 58.29 14.15
vertex -6.74 37 1.49
endloop
endfacet
facet normal -0 0.07 -0.998
outer loop
vertex -21.36 39.38 1.66
vertex -6.74 37 1.49
vertex -20.4 35.27 1.37
endloop
endfacet
facet normal 0.009 0.002 -1
outer loop
vertex -20.4 35.27 1.37
vertex -6.74 37 1.49
vertex 4.45 21.47 1.56
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex -82.85 21.46 0
vertex -23.87 36.65 0
vertex -82.7 21.25 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -82.7 21.25 0
vertex -23.87 36.65 0
vertex -23.78 36.32 0
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex -82.7 21.25 0
vertex -23.78 36.32 0
vertex -82.59 21.01 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -82.59 21.01 0
vertex -23.78 36.32 0
vertex -23.63 36 0
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex -82.59 21.01 0
vertex -23.63 36 0
vertex -82.52 20.76 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -82.52 20.76 0
vertex -23.63 36 0
vertex -23.43 35.71 0
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex -82.52 20.76 0
vertex -23.43 35.71 0
vertex -82.5 20.5 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -82.5 20.5 0
vertex -23.43 35.71 0
vertex -23.19 35.47 0
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex -82.5 20.5 0
vertex -23.19 35.47 0
vertex -82.52 20.24 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -82.52 20.24 0
vertex -23.19 35.47 0
vertex -22.9 35.27 0
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex -82.52 20.24 0
vertex -22.9 35.27 0
vertex -82.59 19.99 0
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex -82.59 19.99 0
vertex -22.9 35.27 0
vertex -82.7 19.75 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -82.7 19.75 0
vertex -22.9 35.27 0
vertex -22.58 35.12 0
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex -82.7 19.75 0
vertex -22.58 35.12 0
vertex -82.85 19.54 0
endloop
endfacet
facet normal 0.24 -0.929 -0.281
outer loop
vertex -82.85 19.54 0
vertex -22.58 35.12 0
vertex -20.4 35.27 1.37
endloop
endfacet
facet normal 0 0.087 -0.996
outer loop
vertex -82.85 19.54 0
vertex -20.4 35.27 1.37
vertex 4.85 19.54 0
endloop
endfacet
facet normal 0.356 0.631 -0.689
outer loop
vertex 4.85 19.54 0
vertex -20.4 35.27 1.37
vertex 4.45 21.47 1.56
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 4.52 -49.76 0
vertex -82.52 -49.76 0
vertex 4.5 -49.5 0
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 4.5 -49.5 0
vertex -82.52 -49.76 0
vertex -82.5 -49.5 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 4.5 -49.5 0
vertex -82.5 -49.5 0
vertex 4.52 -49.24 0
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 4.52 -49.24 0
vertex -82.5 -49.5 0
vertex -82.52 -49.24 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 4.52 -49.24 0
vertex -82.52 -49.24 0
vertex 4.59 -48.99 0
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 4.59 -48.99 0
vertex -82.52 -49.24 0
vertex -82.59 -48.99 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 4.59 -48.99 0
vertex -82.59 -48.99 0
vertex 4.7 -48.75 0
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 4.7 -48.75 0
vertex -82.59 -48.99 0
vertex -82.7 -48.75 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 4.7 -48.75 0
vertex -82.7 -48.75 0
vertex 4.85 -48.54 0
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 4.85 -48.54 0
vertex -82.7 -48.75 0
vertex -82.85 -48.54 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 4.85 -48.54 0
vertex -82.85 -48.54 0
vertex 5.04 -48.35 0
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 5.04 -48.35 0
vertex -82.85 -48.54 0
vertex -83.04 -48.35 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 5.04 -48.35 0
vertex -83.04 -48.35 0
vertex 5.04 19.35 0
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 5.04 19.35 0
vertex -83.04 -48.35 0
vertex -83.04 19.35 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 5.04 19.35 0
vertex -83.04 19.35 0
vertex 4.85 19.54 0
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 4.85 19.54 0
vertex -83.04 19.35 0
vertex -82.85 19.54 0
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex -82.52 -49.76 0
vertex 4.52 -49.76 0
vertex -82.59 -50.01 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -82.59 -50.01 0
vertex 4.52 -49.76 0
vertex 4.59 -50.01 0
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex -82.59 -50.01 0
vertex 4.59 -50.01 0
vertex -82.7 -50.25 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -82.7 -50.25 0
vertex 4.59 -50.01 0
vertex 4.7 -50.25 0
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex -82.7 -50.25 0
vertex 4.7 -50.25 0
vertex -82.85 -50.46 0
endloop
endfacet
facet normal 0.002 -0.877 -0.48
outer loop
vertex -82.85 -50.46 0
vertex 4.7 -50.25 0
vertex 7.22 -50.9 1.2
endloop
endfacet
facet normal 0.014 0.185 -0.983
outer loop
vertex -82.85 -50.46 0
vertex 7.22 -50.9 1.2
vertex 10 -57.5 0
endloop
endfacet
facet normal -0.032 0.166 -0.986
outer loop
vertex 10 -57.5 0
vertex 7.22 -50.9 1.2
vertex 15.75 -56.39 0
endloop
endfacet
facet normal -0.388 -0.425 -0.818
outer loop
vertex 15.75 -56.39 0
vertex 7.22 -50.9 1.2
vertex 6.96 -48.35 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 6.75 -48.2 0
vertex 6.75 19.2 0
vertex 6.96 -48.35 0
endloop
endfacet
facet normal 0.823 0.003 -0.568
outer loop
vertex 6.96 -48.35 0
vertex 6.75 19.2 0
vertex 7.71 20.9 1.4
endloop
endfacet
facet normal 0.018 0.02 -1
outer loop
vertex 6.96 -48.35 0
vertex 7.71 20.9 1.4
vertex 15.75 -56.39 0
endloop
endfacet
facet normal -0 -0 -1
outer loop
vertex 6.75 19.2 0
vertex 6.75 -48.2 0
vertex 6.51 19.09 0
endloop
endfacet
facet normal -0 -0 -1
outer loop
vertex 6.51 19.09 0
vertex 6.75 -48.2 0
vertex 6.51 -48.09 0
endloop
endfacet
facet normal -0 -0 -1
outer loop
vertex 6.51 19.09 0
vertex 6.51 -48.09 0
vertex 6.26 19.02 0
endloop
endfacet
facet normal -0 -0 -1
outer loop
vertex 6.26 19.02 0
vertex 6.51 -48.09 0
vertex 6.26 -48.02 0
endloop
endfacet
facet normal -0 -0 -1
outer loop
vertex 6.26 19.02 0
vertex 6.26 -48.02 0
vertex 6 19 0
endloop
endfacet
facet normal -0 -0 -1
outer loop
vertex 6 19 0
vertex 6.26 -48.02 0
vertex 6 -48 0
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 6 19 0
vertex 6 -48 0
vertex 5.74 -48.02 0
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 6 19 0
vertex 5.74 -48.02 0
vertex 5.74 19.02 0
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 5.74 19.02 0
vertex 5.74 -48.02 0
vertex 5.49 -48.09 0
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 5.74 19.02 0
vertex 5.49 -48.09 0
vertex 5.49 19.09 0
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 5.49 19.09 0
vertex 5.49 -48.09 0
vertex 5.25 -48.2 0
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 5.49 19.09 0
vertex 5.25 -48.2 0
vertex 5.25 19.2 0
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 5.25 19.2 0
vertex 5.25 -48.2 0
vertex 5.04 -48.35 0
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 5.25 19.2 0
vertex 5.04 -48.35 0
vertex 5.04 19.35 0
endloop
endfacet
facet normal -0.056 -0.772 -0.633
outer loop
vertex -138.79 -58.29 14.22
vertex -85.56 -50.52 0
vertex 10 -57.5 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 10 -57.5 0
vertex -85.56 -50.52 0
vertex -82.85 -50.46 0
endloop
endfacet
facet normal -0 -0 -1
outer loop
vertex -83.04 19.35 0
vertex -83.04 -48.35 0
vertex -83.25 19.2 0
endloop
endfacet
facet normal -0 -0 -1
outer loop
vertex -83.25 19.2 0
vertex -83.04 -48.35 0
vertex -83.25 -48.2 0
endloop
endfacet
facet normal -0 -0 -1
outer loop
vertex -83.25 19.2 0
vertex -83.25 -48.2 0
vertex -83.49 19.09 0
endloop
endfacet
facet normal -0 -0 -1
outer loop
vertex -83.49 19.09 0
vertex -83.25 -48.2 0
vertex -83.49 -48.09 0
endloop
endfacet
facet normal -0 -0 -1
outer loop
vertex -83.49 19.09 0
vertex -83.49 -48.09 0
vertex -83.74 19.02 0
endloop
endfacet
facet normal -0 -0 -1
outer loop
vertex -83.74 19.02 0
vertex -83.49 -48.09 0
vertex -83.74 -48.02 0
endloop
endfacet
facet normal -0 -0 -1
outer loop
vertex -83.74 19.02 0
vertex -83.74 -48.02 0
vertex -84 19 0
endloop
endfacet
facet normal -0 -0 -1
outer loop
vertex -84 19 0
vertex -83.74 -48.02 0
vertex -84 -48 0
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex -84 19 0
vertex -84 -48 0
vertex -84.26 -48.02 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -84.51 -48.09 0
vertex -84.51 19.09 0
vertex -84.26 -48.02 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -84.26 -48.02 0
vertex -84.51 19.09 0
vertex -84.26 19.02 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -84.26 -48.02 0
vertex -84.26 19.02 0
vertex -84 19 0
endloop
endfacet
facet normal -0 -0 -1
outer loop
vertex -84.51 19.09 0
vertex -84.51 -48.09 0
vertex -84.75 19.2 0
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex -84.75 19.2 0
vertex -84.51 -48.09 0
vertex -85.56 -50.52 0
endloop
endfacet
facet normal -0.258 0.003 -0.966
outer loop
vertex -84.75 19.2 0
vertex -85.56 -50.52 0
vertex -138.79 -58.29 14.22
endloop
endfacet
facet normal 0.737 0.089 -0.67
outer loop
vertex 15.75 -56.39 0
vertex 7.71 20.9 1.4
vertex 14.79 58.29 14.15
endloop
endfacet
facet normal 0.285 0.261 -0.923
outer loop
vertex 14.79 58.29 14.15
vertex 7.71 20.9 1.4
vertex -6.74 37 1.49
endloop
endfacet
facet normal -0.057 -0.045 -0.997
outer loop
vertex -6.74 37 1.49
vertex 7.71 20.9 1.4
vertex 4.45 21.47 1.56
endloop
endfacet
facet normal -0.199 -0.041 -0.979
outer loop
vertex -138.79 -58.29 14.22
vertex -93.6 25.91 1.52
vertex -84.75 19.2 0
endloop
endfacet
facet normal 0.012 0.33 -0.944
outer loop
vertex 14.79 58.29 14.15
vertex -93.6 25.91 1.52
vertex -139.11 57.11 11.86
endloop
endfacet
facet normal -0.235 -0.021 -0.972
outer loop
vertex -139.11 57.11 11.86
vertex -93.6 25.91 1.52
vertex -138.79 -58.29 14.22
endloop
endfacet
facet normal 0.185 -0.957 -0.223
outer loop
vertex 10 -57.5 0
vertex 15.75 -56.39 0
vertex 14.43 -61.43 20.57
endloop
endfacet
facet normal 0.996 0.085 0
outer loop
vertex -23.87 36.65 3
vertex -23.87 36.65 0
vertex -23.9 37 3
endloop
endfacet
facet normal 0.996 0.085 0
outer loop
vertex -23.9 37 3
vertex -23.87 36.65 0
vertex -23.9 37 0
endloop
endfacet
facet normal 0.996 -0.085 0
outer loop
vertex -23.9 37 3
vertex -23.9 37 0
vertex -23.87 37.35 3
endloop
endfacet
facet normal 0.996 -0.085 0
outer loop
vertex -23.87 37.35 3
vertex -23.9 37 0
vertex -23.87 37.35 0
endloop
endfacet
facet normal 0.965 -0.263 0
outer loop
vertex -23.87 37.35 3
vertex -23.87 37.35 0
vertex -23.78 37.68 3
endloop
endfacet
facet normal 0.965 -0.263 0
outer loop
vertex -23.78 37.68 3
vertex -23.87 37.35 0
vertex -23.78 37.68 0
endloop
endfacet
facet normal 0.575 -0.818 0
outer loop
vertex -23.78 37.68 3
vertex -23.78 37.68 0
vertex -21.36 39.38 1.66
endloop
endfacet
facet normal 0.678 -0.318 -0.663
outer loop
vertex -21.36 39.38 1.66
vertex -23.78 37.68 0
vertex -23.63 38 0
endloop
endfacet
facet normal -0.069 0.998 0
outer loop
vertex -22.58 35.12 3
vertex -20.4 35.27 1.37
vertex -22.58 35.12 0
endloop
endfacet
facet normal 0.424 0.905 0
outer loop
vertex -22.58 35.12 3
vertex -22.58 35.12 0
vertex -22.9 35.27 3
endloop
endfacet
facet normal 0.424 0.905 0
outer loop
vertex -22.9 35.27 3
vertex -22.58 35.12 0
vertex -22.9 35.27 0
endloop
endfacet
facet normal 0.568 0.823 0
outer loop
vertex -22.9 35.27 3
vertex -22.9 35.27 0
vertex -23.19 35.47 3
endloop
endfacet
facet normal 0.568 0.823 0
outer loop
vertex -23.19 35.47 3
vertex -22.9 35.27 0
vertex -23.19 35.47 0
endloop
endfacet
facet normal 0.707 0.707 0
outer loop
vertex -23.19 35.47 3
vertex -23.19 35.47 0
vertex -23.43 35.71 3
endloop
endfacet
facet normal 0.707 0.707 0
outer loop
vertex -23.43 35.71 3
vertex -23.19 35.47 0
vertex -23.43 35.71 0
endloop
endfacet
facet normal 0.823 0.568 0
outer loop
vertex -23.43 35.71 3
vertex -23.43 35.71 0
vertex -23.63 36 3
endloop
endfacet
facet normal 0.823 0.568 0
outer loop
vertex -23.63 36 3
vertex -23.43 35.71 0
vertex -23.63 36 0
endloop
endfacet
facet normal 0.905 0.424 0
outer loop
vertex -23.63 36 3
vertex -23.63 36 0
vertex -23.78 36.32 3
endloop
endfacet
facet normal 0.905 0.424 0
outer loop
vertex -23.78 36.32 3
vertex -23.63 36 0
vertex -23.78 36.32 0
endloop
endfacet
facet normal 0.965 0.263 0
outer loop
vertex -23.78 36.32 3
vertex -23.78 36.32 0
vertex -23.87 36.65 3
endloop
endfacet
facet normal 0.965 0.263 0
outer loop
vertex -23.87 36.65 3
vertex -23.78 36.32 0
vertex -23.87 36.65 0
endloop
endfacet
facet normal 0.997 0.077 0
outer loop
vertex 4.52 -49.76 3
vertex 4.52 -49.76 0
vertex 4.5 -49.5 3
endloop
endfacet
facet normal 0.997 0.077 0
outer loop
vertex 4.5 -49.5 3
vertex 4.52 -49.76 0
vertex 4.5 -49.5 0
endloop
endfacet
facet normal 0.997 -0.077 0
outer loop
vertex 4.5 -49.5 3
vertex 4.5 -49.5 0
vertex 4.52 -49.24 3
endloop
endfacet
facet normal 0.997 -0.077 0
outer loop
vertex 4.52 -49.24 3
vertex 4.5 -49.5 0
vertex 4.52 -49.24 0
endloop
endfacet
facet normal 0.963 -0.27 0
outer loop
vertex 4.52 -49.24 3
vertex 4.52 -49.24 0
vertex 4.59 -48.99 3
endloop
endfacet
facet normal 0.963 -0.27 0
outer loop
vertex 4.59 -48.99 3
vertex 4.52 -49.24 0
vertex 4.59 -48.99 0
endloop
endfacet
facet normal 0.909 -0.417 0
outer loop
vertex 4.59 -48.99 3
vertex 4.59 -48.99 0
vertex 4.7 -48.75 3
endloop
endfacet
facet normal 0.909 -0.417 0
outer loop
vertex 4.7 -48.75 3
vertex 4.59 -48.99 0
vertex 4.7 -48.75 0
endloop
endfacet
facet normal 0.814 -0.581 0
outer loop
vertex 4.7 -48.75 3
vertex 4.7 -48.75 0
vertex 4.85 -48.54 3
endloop
endfacet
facet normal 0.814 -0.581 0
outer loop
vertex 4.85 -48.54 3
vertex 4.7 -48.75 0
vertex 4.85 -48.54 0
endloop
endfacet
facet normal 0.707 -0.707 0
outer loop
vertex 4.85 -48.54 3
vertex 4.85 -48.54 0
vertex 5.04 -48.35 3
endloop
endfacet
facet normal 0.707 -0.707 0
outer loop
vertex 5.04 -48.35 3
vertex 4.85 -48.54 0
vertex 5.04 -48.35 0
endloop
endfacet
facet normal 0.581 -0.814 0
outer loop
vertex 5.04 -48.35 3
vertex 5.04 -48.35 0
vertex 5.25 -48.2 3
endloop
endfacet
facet normal 0.581 -0.814 0
outer loop
vertex 5.25 -48.2 3
vertex 5.04 -48.35 0
vertex 5.25 -48.2 0
endloop
endfacet
facet normal 0.417 -0.909 0
outer loop
vertex 5.25 -48.2 3
vertex 5.25 -48.2 0
vertex 5.49 -48.09 3
endloop
endfacet
facet normal 0.417 -0.909 0
outer loop
vertex 5.49 -48.09 3
vertex 5.25 -48.2 0
vertex 5.49 -48.09 0
endloop
endfacet
facet normal 0.27 -0.963 0
outer loop
vertex 5.49 -48.09 3
vertex 5.49 -48.09 0
vertex 5.74 -48.02 3
endloop
endfacet
facet normal 0.27 -0.963 0
outer loop
vertex 5.74 -48.02 3
vertex 5.49 -48.09 0
vertex 5.74 -48.02 0
endloop
endfacet
facet normal 0.077 -0.997 0
outer loop
vertex 5.74 -48.02 3
vertex 5.74 -48.02 0
vertex 6 -48 3
endloop
endfacet
facet normal 0.077 -0.997 0
outer loop
vertex 6 -48 3
vertex 5.74 -48.02 0
vertex 6 -48 0
endloop
endfacet
facet normal -0.077 -0.997 -0
outer loop
vertex 6 -48 3
vertex 6 -48 0
vertex 6.26 -48.02 3
endloop
endfacet
facet normal -0.077 -0.997 0
outer loop
vertex 6.26 -48.02 3
vertex 6 -48 0
vertex 6.26 -48.02 0
endloop
endfacet
facet normal -0.27 -0.963 -0
outer loop
vertex 6.26 -48.02 3
vertex 6.26 -48.02 0
vertex 6.51 -48.09 3
endloop
endfacet
facet normal -0.27 -0.963 0
outer loop
vertex 6.51 -48.09 3
vertex 6.26 -48.02 0
vertex 6.51 -48.09 0
endloop
endfacet
facet normal -0.417 -0.909 -0
outer loop
vertex 6.51 -48.09 3
vertex 6.51 -48.09 0
vertex 6.75 -48.2 3
endloop
endfacet
facet normal -0.417 -0.909 0
outer loop
vertex 6.75 -48.2 3
vertex 6.51 -48.09 0
vertex 6.75 -48.2 0
endloop
endfacet
facet normal -0.581 -0.814 -0
outer loop
vertex 6.75 -48.2 3
vertex 6.75 -48.2 0
vertex 6.96 -48.35 3
endloop
endfacet
facet normal -0.581 -0.814 0
outer loop
vertex 6.96 -48.35 3
vertex 6.75 -48.2 0
vertex 6.96 -48.35 0
endloop
endfacet
facet normal -0.707 -0.707 -0
outer loop
vertex 6.96 -48.35 3
vertex 6.96 -48.35 0
vertex 7.15 -48.54 3
endloop
endfacet
facet normal -0.996 -0.074 0.058
outer loop
vertex 7.15 -48.54 3
vertex 6.96 -48.35 0
vertex 7.22 -50.9 1.2
endloop
endfacet
facet normal -0.657 -0.469 0.59
outer loop
vertex 7.15 -48.54 3
vertex 7.22 -50.9 1.2
vertex 7.3 -48.75 3
endloop
endfacet
facet normal 0.5 0.701 0.509
outer loop
vertex 5.25 -50.8 3
vertex 7.22 -50.9 1.2
vertex 5.04 -50.65 3
endloop
endfacet
facet normal 0.563 0.563 0.604
outer loop
vertex 5.04 -50.65 3
vertex 7.22 -50.9 1.2
vertex 4.85 -50.46 3
endloop
endfacet
facet normal 0.596 0.426 0.681
outer loop
vertex 4.85 -50.46 3
vertex 7.22 -50.9 1.2
vertex 4.7 -50.25 3
endloop
endfacet
facet normal 0.25 0.968 0
outer loop
vertex 4.7 -50.25 3
vertex 7.22 -50.9 1.2
vertex 4.7 -50.25 0
endloop
endfacet
facet normal 0.909 0.417 0
outer loop
vertex 4.7 -50.25 3
vertex 4.7 -50.25 0
vertex 4.59 -50.01 3
endloop
endfacet
facet normal 0.909 0.417 0
outer loop
vertex 4.59 -50.01 3
vertex 4.7 -50.25 0
vertex 4.59 -50.01 0
endloop
endfacet
facet normal 0.963 0.27 0
outer loop
vertex 4.59 -50.01 3
vertex 4.59 -50.01 0
vertex 4.52 -49.76 3
endloop
endfacet
facet normal 0.963 0.27 0
outer loop
vertex 4.52 -49.76 3
vertex 4.59 -50.01 0
vertex 4.52 -49.76 0
endloop
endfacet
facet normal 0.574 -0.723 0.385
outer loop
vertex -85.48 -48.86 3
vertex -85.56 -50.52 0
vertex -84.51 -48.09 3
endloop
endfacet
facet normal 0.918 -0.397 0
outer loop
vertex -84.51 -48.09 3
vertex -85.56 -50.52 0
vertex -84.51 -48.09 0
endloop
endfacet
facet normal 0.27 -0.963 0
outer loop
vertex -84.51 -48.09 3
vertex -84.51 -48.09 0
vertex -84.26 -48.02 3
endloop
endfacet
facet normal 0.27 -0.963 0
outer loop
vertex -84.26 -48.02 3
vertex -84.51 -48.09 0
vertex -84.26 -48.02 0
endloop
endfacet
facet normal 0.077 -0.997 0
outer loop
vertex -84.26 -48.02 3
vertex -84.26 -48.02 0
vertex -84 -48 3
endloop
endfacet
facet normal 0.077 -0.997 0
outer loop
vertex -84 -48 3
vertex -84.26 -48.02 0
vertex -84 -48 0
endloop
endfacet
facet normal -0.077 -0.997 -0
outer loop
vertex -84 -48 3
vertex -84 -48 0
vertex -83.74 -48.02 3
endloop
endfacet
facet normal -0.077 -0.997 0
outer loop
vertex -83.74 -48.02 3
vertex -84 -48 0
vertex -83.74 -48.02 0
endloop
endfacet
facet normal -0.27 -0.963 -0
outer loop
vertex -83.74 -48.02 3
vertex -83.74 -48.02 0
vertex -83.49 -48.09 3
endloop
endfacet
facet normal -0.27 -0.963 0
outer loop
vertex -83.49 -48.09 3
vertex -83.74 -48.02 0
vertex -83.49 -48.09 0
endloop
endfacet
facet normal -0.417 -0.909 -0
outer loop
vertex -83.49 -48.09 3
vertex -83.49 -48.09 0
vertex -83.25 -48.2 3
endloop
endfacet
facet normal -0.417 -0.909 0
outer loop
vertex -83.25 -48.2 3
vertex -83.49 -48.09 0
vertex -83.25 -48.2 0
endloop
endfacet
facet normal -0.581 -0.814 -0
outer loop
vertex -83.25 -48.2 3
vertex -83.25 -48.2 0
vertex -83.04 -48.35 3
endloop
endfacet
facet normal -0.581 -0.814 0
outer loop
vertex -83.04 -48.35 3
vertex -83.25 -48.2 0
vertex -83.04 -48.35 0
endloop
endfacet
facet normal -0.707 -0.707 -0
outer loop
vertex -83.04 -48.35 3
vertex -83.04 -48.35 0
vertex -82.85 -48.54 3
endloop
endfacet
facet normal -0.707 -0.707 0
outer loop
vertex -82.85 -48.54 3
vertex -83.04 -48.35 0
vertex -82.85 -48.54 0
endloop
endfacet
facet normal -0.814 -0.581 -0
outer loop
vertex -82.85 -48.54 3
vertex -82.85 -48.54 0
vertex -82.7 -48.75 3
endloop
endfacet
facet normal -0.814 -0.581 0
outer loop
vertex -82.7 -48.75 3
vertex -82.85 -48.54 0
vertex -82.7 -48.75 0
endloop
endfacet
facet normal -0.909 -0.417 -0
outer loop
vertex -82.7 -48.75 3
vertex -82.7 -48.75 0
vertex -82.59 -48.99 3
endloop
endfacet
facet normal -0.909 -0.417 0
outer loop
vertex -82.59 -48.99 3
vertex -82.7 -48.75 0
vertex -82.59 -48.99 0
endloop
endfacet
facet normal -0.963 -0.27 -0
outer loop
vertex -82.59 -48.99 3
vertex -82.59 -48.99 0
vertex -82.52 -49.24 3
endloop
endfacet
facet normal -0.963 -0.27 0
outer loop
vertex -82.52 -49.24 3
vertex -82.59 -48.99 0
vertex -82.52 -49.24 0
endloop
endfacet
facet normal -0.997 -0.077 -0
outer loop
vertex -82.52 -49.24 3
vertex -82.52 -49.24 0
vertex -82.5 -49.5 3
endloop
endfacet
facet normal -0.997 -0.077 0
outer loop
vertex -82.5 -49.5 3
vertex -82.52 -49.24 0
vertex -82.5 -49.5 0
endloop
endfacet
facet normal -0.997 0.077 0
outer loop
vertex -82.5 -49.5 3
vertex -82.5 -49.5 0
vertex -82.52 -49.76 3
endloop
endfacet
facet normal -0.997 0.077 0
outer loop
vertex -82.52 -49.76 3
vertex -82.5 -49.5 0
vertex -82.52 -49.76 0
endloop
endfacet
facet normal -0.963 0.27 0
outer loop
vertex -82.52 -49.76 3
vertex -82.52 -49.76 0
vertex -82.59 -50.01 3
endloop
endfacet
facet normal -0.963 0.27 0
outer loop
vertex -82.59 -50.01 3
vertex -82.52 -49.76 0
vertex -82.59 -50.01 0
endloop
endfacet
facet normal -0.909 0.417 0
outer loop
vertex -82.59 -50.01 3
vertex -82.59 -50.01 0
vertex -82.7 -50.25 3
endloop
endfacet
facet normal -0.909 0.417 0
outer loop
vertex -82.7 -50.25 3
vertex -82.59 -50.01 0
vertex -82.7 -50.25 0
endloop
endfacet
facet normal -0.814 0.581 0
outer loop
vertex -82.7 -50.25 3
vertex -82.7 -50.25 0
vertex -82.85 -50.46 3
endloop
endfacet
facet normal -0.814 0.581 0
outer loop
vertex -82.85 -50.46 3
vertex -82.7 -50.25 0
vertex -82.85 -50.46 0
endloop
endfacet
facet normal -0.707 0.707 0
outer loop
vertex -82.85 -50.46 3
vertex -82.85 -50.46 0
vertex -83.04 -50.65 3
endloop
endfacet
facet normal -0.022 0.998 0.062
outer loop
vertex -83.04 -50.65 3
vertex -82.85 -50.46 0
vertex -85.56 -50.52 0
endloop
endfacet
facet normal -0.515 0.721 0.464
outer loop
vertex -83.04 -50.65 3
vertex -85.56 -50.52 0
vertex -83.25 -50.8 3
endloop
endfacet
facet normal -0.163 0.963 0.215
outer loop
vertex -83.25 -50.8 3
vertex -85.56 -50.52 0
vertex -84.67 -51.04 3
endloop
endfacet
facet normal 0.916 0.34 -0.213
outer loop
vertex -84.67 -51.04 3
vertex -85.56 -50.52 0
vertex -85.48 -48.86 3
endloop
endfacet
facet normal -0.667 0.667 0.333
outer loop
vertex 7.15 19.54 3
vertex 7.71 20.9 1.4
vertex 6.96 19.35 3
endloop
endfacet
facet normal -0.517 0.723 0.458
outer loop
vertex 6.96 19.35 3
vertex 7.71 20.9 1.4
vertex 6.75 19.2 3
endloop
endfacet
facet normal -0.871 0.492 0
outer loop
vertex 6.75 19.2 3
vertex 7.71 20.9 1.4
vertex 6.75 19.2 0
endloop
endfacet
facet normal -0.417 0.909 0
outer loop
vertex 6.75 19.2 3
vertex 6.75 19.2 0
vertex 6.51 19.09 3
endloop
endfacet
facet normal -0.417 0.909 0
outer loop
vertex 6.51 19.09 3
vertex 6.75 19.2 0
vertex 6.51 19.09 0
endloop
endfacet
facet normal -0.27 0.963 0
outer loop
vertex 6.51 19.09 3
vertex 6.51 19.09 0
vertex 6.26 19.02 3
endloop
endfacet
facet normal -0.27 0.963 0
outer loop
vertex 6.26 19.02 3
vertex 6.51 19.09 0
vertex 6.26 19.02 0
endloop
endfacet
facet normal -0.077 0.997 0
outer loop
vertex 6.26 19.02 3
vertex 6.26 19.02 0
vertex 6 19 3
endloop
endfacet
facet normal -0.077 0.997 0
outer loop
vertex 6 19 3
vertex 6.26 19.02 0
vertex 6 19 0
endloop
endfacet
facet normal 0.077 0.997 0
outer loop
vertex 6 19 3
vertex 6 19 0
vertex 5.74 19.02 3
endloop
endfacet
facet normal 0.077 0.997 0
outer loop
vertex 5.74 19.02 3
vertex 6 19 0
vertex 5.74 19.02 0
endloop
endfacet
facet normal 0.27 0.963 0
outer loop
vertex 5.74 19.02 3
vertex 5.74 19.02 0
vertex 5.49 19.09 3
endloop
endfacet
facet normal 0.27 0.963 0
outer loop
vertex 5.49 19.09 3
vertex 5.74 19.02 0
vertex 5.49 19.09 0
endloop
endfacet
facet normal 0.417 0.909 0
outer loop
vertex 5.49 19.09 3
vertex 5.49 19.09 0
vertex 5.25 19.2 3
endloop
endfacet
facet normal 0.417 0.909 0
outer loop
vertex 5.25 19.2 3
vertex 5.49 19.09 0
vertex 5.25 19.2 0
endloop
endfacet
facet normal 0.581 0.814 0
outer loop
vertex 5.25 19.2 3
vertex 5.25 19.2 0
vertex 5.04 19.35 3
endloop
endfacet
facet normal 0.581 0.814 0
outer loop
vertex 5.04 19.35 3
vertex 5.25 19.2 0
vertex 5.04 19.35 0
endloop
endfacet
facet normal 0.963 0.268 0
outer loop
vertex 5.04 19.35 3
vertex 5.04 19.35 0
vertex 4.45 21.47 1.56
endloop
endfacet
facet normal 0.581 0.581 -0.57
outer loop
vertex 4.45 21.47 1.56
vertex 5.04 19.35 0
vertex 4.85 19.54 0
endloop
endfacet
facet normal -0.368 -0.93 0
outer loop
vertex -83.49 21.91 3
vertex -93.6 25.91 1.52
vertex -83.49 21.91 0
endloop
endfacet
facet normal -0.417 -0.909 -0
outer loop
vertex -83.49 21.91 3
vertex -83.49 21.91 0
vertex -83.25 21.8 3
endloop
endfacet
facet normal -0.417 -0.909 0
outer loop
vertex -83.25 21.8 3
vertex -83.49 21.91 0
vertex -83.25 21.8 0
endloop
endfacet
facet normal -0.581 -0.814 -0
outer loop
vertex -83.25 21.8 3
vertex -83.25 21.8 0
vertex -83.04 21.65 3
endloop
endfacet
facet normal -0.581 -0.814 0
outer loop
vertex -83.04 21.65 3
vertex -83.25 21.8 0
vertex -83.04 21.65 0
endloop
endfacet
facet normal -0.707 -0.707 -0
outer loop
vertex -83.04 21.65 3
vertex -83.04 21.65 0
vertex -82.85 21.46 3
endloop
endfacet
facet normal -0.707 -0.707 0
outer loop
vertex -82.85 21.46 3
vertex -83.04 21.65 0
vertex -82.85 21.46 0
endloop
endfacet
facet normal -0.814 -0.581 -0
outer loop
vertex -82.85 21.46 3
vertex -82.85 21.46 0
vertex -82.7 21.25 3
endloop
endfacet
facet normal -0.814 -0.581 0
outer loop
vertex -82.7 21.25 3
vertex -82.85 21.46 0
vertex -82.7 21.25 0
endloop
endfacet
facet normal -0.909 -0.417 -0
outer loop
vertex -82.7 21.25 3
vertex -82.7 21.25 0
vertex -82.59 21.01 3
endloop
endfacet
facet normal -0.909 -0.417 0
outer loop
vertex -82.59 21.01 3
vertex -82.7 21.25 0
vertex -82.59 21.01 0
endloop
endfacet
facet normal -0.963 -0.27 -0
outer loop
vertex -82.59 21.01 3
vertex -82.59 21.01 0
vertex -82.52 20.76 3
endloop
endfacet
facet normal -0.963 -0.27 0
outer loop
vertex -82.52 20.76 3
vertex -82.59 21.01 0
vertex -82.52 20.76 0
endloop
endfacet
facet normal -0.997 -0.077 -0
outer loop
vertex -82.52 20.76 3
vertex -82.52 20.76 0
vertex -82.5 20.5 3
endloop
endfacet
facet normal -0.997 -0.077 0
outer loop
vertex -82.5 20.5 3
vertex -82.52 20.76 0
vertex -82.5 20.5 0
endloop
endfacet
facet normal -0.997 0.077 0
outer loop
vertex -82.5 20.5 3
vertex -82.5 20.5 0
vertex -82.52 20.24 3
endloop
endfacet
facet normal -0.997 0.077 0
outer loop
vertex -82.52 20.24 3
vertex -82.5 20.5 0
vertex -82.52 20.24 0
endloop
endfacet
facet normal -0.963 0.27 0
outer loop
vertex -82.52 20.24 3
vertex -82.52 20.24 0
vertex -82.59 19.99 3
endloop
endfacet
facet normal -0.963 0.27 0
outer loop
vertex -82.59 19.99 3
vertex -82.52 20.24 0
vertex -82.59 19.99 0
endloop
endfacet
facet normal -0.909 0.417 0
outer loop
vertex -82.59 19.99 3
vertex -82.59 19.99 0
vertex -82.7 19.75 3
endloop
endfacet
facet normal -0.909 0.417 0
outer loop
vertex -82.7 19.75 3
vertex -82.59 19.99 0
vertex -82.7 19.75 0
endloop
endfacet
facet normal -0.814 0.581 0
outer loop
vertex -82.7 19.75 3
vertex -82.7 19.75 0
vertex -82.85 19.54 3
endloop
endfacet
facet normal -0.814 0.581 0
outer loop
vertex -82.85 19.54 3
vertex -82.7 19.75 0
vertex -82.85 19.54 0
endloop
endfacet
facet normal -0.707 0.707 0
outer loop
vertex -82.85 19.54 3
vertex -82.85 19.54 0
vertex -83.04 19.35 3
endloop
endfacet
facet normal -0.707 0.707 0
outer loop
vertex -83.04 19.35 3
vertex -82.85 19.54 0
vertex -83.04 19.35 0
endloop
endfacet
facet normal -0.581 0.814 0
outer loop
vertex -83.04 19.35 3
vertex -83.04 19.35 0
vertex -83.25 19.2 3
endloop
endfacet
facet normal -0.581 0.814 0
outer loop
vertex -83.25 19.2 3
vertex -83.04 19.35 0
vertex -83.25 19.2 0
endloop
endfacet
facet normal -0.417 0.909 0
outer loop
vertex -83.25 19.2 3
vertex -83.25 19.2 0
vertex -83.49 19.09 3
endloop
endfacet
facet normal -0.417 0.909 0
outer loop
vertex -83.49 19.09 3
vertex -83.25 19.2 0
vertex -83.49 19.09 0
endloop
endfacet
facet normal -0.27 0.963 0
outer loop
vertex -83.49 19.09 3
vertex -83.49 19.09 0
vertex -83.74 19.02 3
endloop
endfacet
facet normal -0.27 0.963 0
outer loop
vertex -83.74 19.02 3
vertex -83.49 19.09 0
vertex -83.74 19.02 0
endloop
endfacet
facet normal -0.077 0.997 0
outer loop
vertex -83.74 19.02 3
vertex -83.74 19.02 0
vertex -84 19 3
endloop
endfacet
facet normal -0.077 0.997 0
outer loop
vertex -84 19 3
vertex -83.74 19.02 0
vertex -84 19 0
endloop
endfacet
facet normal 0.077 0.997 0
outer loop
vertex -84 19 3
vertex -84 19 0
vertex -84.26 19.02 3
endloop
endfacet
facet normal 0.077 0.997 0
outer loop
vertex -84.26 19.02 3
vertex -84 19 0
vertex -84.26 19.02 0
endloop
endfacet
facet normal 0.27 0.963 0
outer loop
vertex -84.26 19.02 3
vertex -84.26 19.02 0
vertex -84.51 19.09 3
endloop
endfacet
facet normal 0.27 0.963 0
outer loop
vertex -84.51 19.09 3
vertex -84.26 19.02 0
vertex -84.51 19.09 0
endloop
endfacet
facet normal 0.417 0.909 0
outer loop
vertex -84.51 19.09 3
vertex -84.51 19.09 0
vertex -84.75 19.2 3
endloop
endfacet
facet normal 0.417 0.909 0
outer loop
vertex -84.75 19.2 3
vertex -84.51 19.09 0
vertex -84.75 19.2 0
endloop
endfacet
facet normal 0.604 0.797 0
outer loop
vertex -84.75 19.2 3
vertex -84.75 19.2 0
vertex -93.6 25.91 1.52
endloop
endfacet
facet normal 1 0 -0
outer loop
vertex -98.26 -12.82 33
vertex -98.26 17.18 33
vertex -98.26 -12.82 35
endloop
endfacet
facet normal 1 -0 0
outer loop
vertex -98.26 -12.82 35
vertex -98.26 17.18 33
vertex -98.26 17.18 35
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -106.06 -12.82 33
vertex -98.26 -12.82 33
vertex -106.06 -12.82 35
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -106.06 -12.82 35
vertex -98.26 -12.82 33
vertex -98.26 -12.82 35
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -106.06 17.18 33
vertex -106.06 -12.82 33
vertex -106.06 17.18 35
endloop
endfacet
facet normal -1 -0 0
outer loop
vertex -106.06 17.18 35
vertex -106.06 -12.82 33
vertex -106.06 -12.82 35
endloop
endfacet
facet normal 0 1 -0
outer loop
vertex -98.26 17.18 33
vertex -106.06 17.18 33
vertex -98.26 17.18 35
endloop
endfacet
facet normal 0 1 -0
outer loop
vertex -98.26 17.18 35
vertex -106.06 17.18 33
vertex -106.06 17.18 35
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -98.26 17.18 35
vertex -106.06 17.18 35
vertex -98.26 -12.82 35
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -98.26 -12.82 35
vertex -106.06 17.18 35
vertex -106.06 -12.82 35
endloop
endfacet
facet normal 0.82 -0.565 -0.088
outer loop
vertex -28.11 -3.6 35
vertex -27.74 -2.75 33
vertex -27.07 -2.09 35
endloop
endfacet
facet normal 0.654 -0.755 0.03
outer loop
vertex -27.07 -2.09 35
vertex -27.74 -2.75 33
vertex -25.87 -1.13 33
endloop
endfacet
facet normal 0.625 -0.781 0
outer loop
vertex -27.07 -2.09 35
vertex -25.87 -1.13 33
vertex -25.87 -1.13 35
endloop
endfacet
facet normal 0.999 0.009 -0.049
outer loop
vertex -28.17 -7.89 33
vertex -28.2 -4.53 33
vertex -28.11 -3.6 35
endloop
endfacet
facet normal 0.966 -0.25 0.073
outer loop
vertex -28.11 -3.6 35
vertex -28.2 -4.53 33
vertex -27.74 -2.75 33
endloop
endfacet
facet normal 1 -0.007 -0.016
outer loop
vertex -28.14 -8.05 35
vertex -28.17 -7.89 33
vertex -28.11 -3.6 35
endloop
endfacet
facet normal 0.127 0.99 0.059
outer loop
vertex -27.45 -8.92 35
vertex -26.6 -8.91 33
vertex -27.69 -8.77 33
endloop
endfacet
facet normal 0.783 0.621 -0.047
outer loop
vertex -27.45 -8.92 35
vertex -27.69 -8.77 33
vertex -28.14 -8.05 35
endloop
endfacet
facet normal 0.878 0.479 0.025
outer loop
vertex -28.14 -8.05 35
vertex -27.69 -8.77 33
vertex -28.17 -7.89 33
endloop
endfacet
facet normal -0.67 0.739 0.065
outer loop
vertex -26.01 -8.55 35
vertex -25.96 -8.33 33
vertex -26.6 -8.91 33
endloop
endfacet
facet normal -0.248 0.964 -0.1
outer loop
vertex -26.01 -8.55 35
vertex -26.6 -8.91 33
vertex -27.45 -8.92 35
endloop
endfacet
facet normal -1 0.012 0
outer loop
vertex -25.87 -1.13 33
vertex -25.96 -8.33 33
vertex -25.87 -1.13 35
endloop
endfacet
facet normal -1 0.019 -0.023
outer loop
vertex -25.87 -1.13 35
vertex -25.96 -8.33 33
vertex -26.01 -8.55 35
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -35.26 2.24 33
vertex -28.24 2.24 33
vertex -35.27 2.24 35
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -35.27 2.24 35
vertex -28.24 2.24 33
vertex -28.24 2.24 35
endloop
endfacet
facet normal -1 0.02 -0.005
outer loop
vertex -35.18 6.19 33
vertex -35.26 2.24 33
vertex -35.27 2.24 35
endloop
endfacet
facet normal -0.962 0.272 0.016
outer loop
vertex -34.4 8.83 35
vertex -34.51 8.56 33
vertex -35.18 6.19 33
endloop
endfacet
facet normal -0.96 0.279 0.007
outer loop
vertex -34.4 8.83 35
vertex -35.18 6.19 33
vertex -35.16 6.21 35
endloop
endfacet
facet normal -1 0.028 0.01
outer loop
vertex -35.16 6.21 35
vertex -35.18 6.19 33
vertex -35.27 2.24 35
endloop
endfacet
facet normal -0.704 0.708 0.059
outer loop
vertex -32.49 10.73 35
vertex -33.09 10.3 33
vertex -34.4 8.83 35
endloop
endfacet
facet normal -0.774 0.632 -0.043
outer loop
vertex -34.4 8.83 35
vertex -33.09 10.3 33
vertex -34.51 8.56 33
endloop
endfacet
facet normal -0.075 0.997 -0.028
outer loop
vertex -26.81 12.21 33
vertex -29.75 11.99 33
vertex -29.31 12.08 35
endloop
endfacet
facet normal -0.39 0.92 0.045
outer loop
vertex -29.31 12.08 35
vertex -29.75 11.99 33
vertex -32.49 10.73 35
endloop
endfacet
facet normal -0.451 0.891 -0.056
outer loop
vertex -32.49 10.73 35
vertex -29.75 11.99 33
vertex -33.09 10.3 33
endloop
endfacet
facet normal 0.282 0.956 0.076
outer loop
vertex -21.43 11.17 35
vertex -22.25 11.57 33
vertex -24.62 12.11 35
endloop
endfacet
facet normal 0.194 0.98 -0.035
outer loop
vertex -24.62 12.11 35
vertex -22.25 11.57 33
vertex -25.03 12.12 33
endloop
endfacet
facet normal 0.081 0.997 -0.012
outer loop
vertex -24.62 12.11 35
vertex -25.03 12.12 33
vertex -25.89 12.19 33
endloop
endfacet
facet normal 0.022 0.999 0.026
outer loop
vertex -24.62 12.11 35
vertex -25.89 12.19 33
vertex -26.81 12.21 33
endloop
endfacet
facet normal -0.006 0.998 0.057
outer loop
vertex -24.62 12.11 35
vertex -26.81 12.21 33
vertex -29.31 12.08 35
endloop
endfacet
facet normal 0.889 0.449 -0.092
outer loop
vertex -18.87 8.39 35
vertex -18.82 7.88 33
vertex -19.74 9.7 33
endloop
endfacet
facet normal 0.73 0.672 0.123
outer loop
vertex -18.87 8.39 35
vertex -19.74 9.7 33
vertex -21.43 11.17 35
endloop
endfacet
facet normal 0.595 0.799 -0.084
outer loop
vertex -21.43 11.17 35
vertex -19.74 9.7 33
vertex -22.25 11.57 33
endloop
endfacet
facet normal 0.995 0.087 0.042
outer loop
vertex -18.41 3.1 35
vertex -18.44 4.42 33
vertex -18.87 8.39 35
endloop
endfacet
facet normal 0.994 0.109 -0.003
outer loop
vertex -18.87 8.39 35
vertex -18.44 4.42 33
vertex -18.82 7.88 33
endloop
endfacet
facet normal 1 0.003 0
outer loop
vertex -18.38 -12.82 33
vertex -18.44 4.42 33
vertex -18.38 -12.82 35
endloop
endfacet
facet normal 1 0.002 -0.014
outer loop
vertex -18.38 -12.82 35
vertex -18.44 4.42 33
vertex -18.41 3.1 35
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -25.66 -12.82 33
vertex -18.38 -12.82 33
vertex -25.66 -12.82 35
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -25.66 -12.82 35
vertex -18.38 -12.82 33
vertex -18.38 -12.82 35
endloop
endfacet
facet normal -0.999 -0.009 -0.041
outer loop
vertex -25.68 -10.71 33
vertex -25.66 -12.82 33
vertex -25.76 -10.96 35
endloop
endfacet
facet normal -0.999 -0.054 0
outer loop
vertex -25.76 -10.96 35
vertex -25.66 -12.82 33
vertex -25.66 -12.82 35
endloop
endfacet
facet normal 0.695 -0.714 0.078
outer loop
vertex -27.64 -12.79 35
vertex -26.83 -12.22 33
vertex -25.76 -10.96 35
endloop
endfacet
facet normal 0.795 -0.605 -0.044
outer loop
vertex -25.76 -10.96 35
vertex -26.83 -12.22 33
vertex -25.68 -10.71 33
endloop
endfacet
facet normal 0.186 -0.978 0.094
outer loop
vertex -30.58 -13.35 35
vertex -28.78 -13.2 33
vertex -27.64 -12.79 35
endloop
endfacet
facet normal 0.448 -0.891 -0.073
outer loop
vertex -27.64 -12.79 35
vertex -28.78 -13.2 33
vertex -26.83 -12.22 33
endloop
endfacet
facet normal -0.363 -0.922 0.134
outer loop
vertex -33.91 -12.04 35
vertex -32.26 -12.98 33
vertex -30.58 -13.35 35
endloop
endfacet
facet normal -0.063 -0.989 -0.131
outer loop
vertex -30.58 -13.35 35
vertex -32.26 -12.98 33
vertex -28.78 -13.2 33
endloop
endfacet
facet normal -0.911 -0.413 -0.007
outer loop
vertex -35.16 -9.61 35
vertex -35.14 -9.62 33
vertex -34.21 -11.67 33
endloop
endfacet
facet normal -0.888 -0.457 0.049
outer loop
vertex -35.16 -9.61 35
vertex -34.21 -11.67 33
vertex -33.91 -12.04 35
endloop
endfacet
facet normal -0.556 -0.828 -0.07
outer loop
vertex -33.91 -12.04 35
vertex -34.21 -11.67 33
vertex -32.26 -12.98 33
endloop
endfacet
facet normal -1 -0 -0.01
outer loop
vertex -35.14 -3.11 33
vertex -35.14 -9.62 33
vertex -35.16 -9.61 35
endloop
endfacet
facet normal -0.877 0.467 -0.109
outer loop
vertex -34.99 -2.36 35
vertex -34.16 -1.27 33
vertex -35.14 -3.11 33
endloop
endfacet
facet normal -0.998 0.023 0.066
outer loop
vertex -34.99 -2.36 35
vertex -35.14 -3.11 33
vertex -35.16 -9.61 35
endloop
endfacet
facet normal -0.494 0.867 -0.063
outer loop
vertex -33.03 -0.48 35
vertex -31.81 0.07 33
vertex -34.16 -1.27 33
endloop
endfacet
facet normal -0.688 0.718 0.105
outer loop
vertex -33.03 -0.48 35
vertex -34.16 -1.27 33
vertex -34.99 -2.36 35
endloop
endfacet
facet normal -0.832 0.555 0
outer loop
vertex -26.13 2.72 33
vertex -26.15 2.69 33
vertex -26.13 2.72 35
endloop
endfacet
facet normal -0.832 0.555 0
outer loop
vertex -26.13 2.72 35
vertex -26.15 2.69 33
vertex -26.15 2.69 35
endloop
endfacet
facet normal -0.832 0.555 0
outer loop
vertex -26.15 2.69 35
vertex -26.15 2.69 33
vertex -26.17 2.66 33
endloop
endfacet
facet normal -0.682 0.732 -0.004
outer loop
vertex -26.15 2.69 35
vertex -26.17 2.66 33
vertex -26.59 2.28 35
endloop
endfacet
facet normal -0.707 0.707 -0.014
outer loop
vertex -26.59 2.28 35
vertex -26.17 2.66 33
vertex -26.3 2.53 33
endloop
endfacet
facet normal -0.506 0.862 0.034
outer loop
vertex -26.59 2.28 35
vertex -26.3 2.53 33
vertex -27.39 1.89 33
endloop
endfacet
facet normal -0.394 0.919 -0.022
outer loop
vertex -26.59 2.28 35
vertex -27.39 1.89 33
vertex -33.03 -0.48 35
endloop
endfacet
facet normal -0.381 0.924 0.022
outer loop
vertex -33.03 -0.48 35
vertex -27.39 1.89 33
vertex -31.81 0.07 33
endloop
endfacet
facet normal -0.954 0.3 -0.001
outer loop
vertex -25.88 3.52 35
vertex -25.91 3.42 33
vertex -26.13 2.72 33
endloop
endfacet
facet normal -0.954 0.298 0
outer loop
vertex -25.88 3.52 35
vertex -26.13 2.72 33
vertex -26.13 2.72 35
endloop
endfacet
facet normal -0.999 -0.036 -0.014
outer loop
vertex -26 6.86 35
vertex -25.97 6.78 33
vertex -25.88 3.52 35
endloop
endfacet
facet normal -1 -0.018 0.016
outer loop
vertex -25.88 3.52 35
vertex -25.97 6.78 33
vertex -25.91 3.42 33
endloop
endfacet
facet normal -0.832 -0.555 0.018
outer loop
vertex -26.64 7.85 35
vertex -26.69 7.86 33
vertex -25.97 6.78 33
endloop
endfacet
facet normal -0.84 -0.543 0.009
outer loop
vertex -26.64 7.85 35
vertex -25.97 6.78 33
vertex -26 6.86 35
endloop
endfacet
facet normal 0.209 -0.977 -0.043
outer loop
vertex -28.1 7.47 35
vertex -27.95 7.59 33
vertex -26.69 7.86 33
endloop
endfacet
facet normal 0.252 -0.968 -0.011
outer loop
vertex -28.1 7.47 35
vertex -26.69 7.86 33
vertex -26.64 7.85 35
endloop
endfacet
facet normal 0.976 -0.211 0.06
outer loop
vertex -28.1 7.47 35
vertex -28.21 6.39 33
vertex -27.95 7.59 33
endloop
endfacet
facet normal 1 -0.007 0
outer loop
vertex -28.24 2.24 33
vertex -28.21 6.39 33
vertex -28.24 2.24 35
endloop
endfacet
facet normal 0.999 -0.027 -0.04
outer loop
vertex -28.24 2.24 35
vertex -28.21 6.39 33
vertex -28.1 7.47 35
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -35.27 2.24 35
vertex -28.24 2.24 35
vertex -28.1 7.47 35
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -35.27 2.24 35
vertex -28.1 7.47 35
vertex -35.16 6.21 35
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -35.16 6.21 35
vertex -28.1 7.47 35
vertex -34.4 8.83 35
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -34.4 8.83 35
vertex -28.1 7.47 35
vertex -26.64 7.85 35
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex -34.4 8.83 35
vertex -26.64 7.85 35
vertex -32.49 10.73 35
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex -32.49 10.73 35
vertex -26.64 7.85 35
vertex -29.31 12.08 35
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -29.31 12.08 35
vertex -26.64 7.85 35
vertex -24.62 12.11 35
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -24.62 12.11 35
vertex -26.64 7.85 35
vertex -26 6.86 35
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -24.62 12.11 35
vertex -26 6.86 35
vertex -21.43 11.17 35
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -21.43 11.17 35
vertex -26 6.86 35
vertex -25.88 3.52 35
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -21.43 11.17 35
vertex -25.88 3.52 35
vertex -18.87 8.39 35
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -18.87 8.39 35
vertex -25.88 3.52 35
vertex -18.41 3.1 35
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -18.41 3.1 35
vertex -25.88 3.52 35
vertex -25.87 -1.13 35
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -25.87 -1.13 35
vertex -25.88 3.52 35
vertex -26.13 2.72 35
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -26.13 2.72 35
vertex -26.15 2.69 35
vertex -25.87 -1.13 35
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -25.87 -1.13 35
vertex -26.15 2.69 35
vertex -26.59 2.28 35
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -25.87 -1.13 35
vertex -26.59 2.28 35
vertex -27.07 -2.09 35
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -27.07 -2.09 35
vertex -26.59 2.28 35
vertex -33.03 -0.48 35
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -27.07 -2.09 35
vertex -33.03 -0.48 35
vertex -28.11 -3.6 35
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -28.11 -3.6 35
vertex -33.03 -0.48 35
vertex -35.16 -9.61 35
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -28.11 -3.6 35
vertex -35.16 -9.61 35
vertex -28.14 -8.05 35
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -35.16 -9.61 35
vertex -33.03 -0.48 35
vertex -34.99 -2.36 35
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -28.14 -8.05 35
vertex -35.16 -9.61 35
vertex -27.45 -8.92 35
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -27.45 -8.92 35
vertex -35.16 -9.61 35
vertex -30.58 -13.35 35
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -35.16 -9.61 35
vertex -33.91 -12.04 35
vertex -30.58 -13.35 35
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -30.58 -13.35 35
vertex -27.64 -12.79 35
vertex -27.45 -8.92 35
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -27.45 -8.92 35
vertex -27.64 -12.79 35
vertex -25.76 -10.96 35
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex -27.45 -8.92 35
vertex -25.76 -10.96 35
vertex -26.01 -8.55 35
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -26.01 -8.55 35
vertex -25.76 -10.96 35
vertex -18.38 -12.82 35
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex -26.01 -8.55 35
vertex -18.38 -12.82 35
vertex -18.41 3.1 35
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -26.01 -8.55 35
vertex -18.41 3.1 35
vertex -25.87 -1.13 35
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -25.76 -10.96 35
vertex -25.66 -12.82 35
vertex -18.38 -12.82 35
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -25.87 -1.13 33
vertex -27.74 -2.75 33
vertex -25.96 -8.33 33
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -25.96 -8.33 33
vertex -27.74 -2.75 33
vertex -26.6 -8.91 33
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -26.6 -8.91 33
vertex -27.74 -2.75 33
vertex -27.69 -8.77 33
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -27.69 -8.77 33
vertex -27.74 -2.75 33
vertex -28.2 -4.53 33
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -28.2 -4.53 33
vertex -28.17 -7.89 33
vertex -27.69 -8.77 33
endloop
endfacet
facet normal 0.998 0 -0.055
outer loop
vertex -47.34 5.36 33
vertex -47.34 12.06 33
vertex -47.23 5.28 35
endloop
endfacet
facet normal 1 0.016 -0
outer loop
vertex -47.23 5.28 35
vertex -47.34 12.06 33
vertex -47.34 12.06 35
endloop
endfacet
facet normal -0.337 0.934 -0.118
outer loop
vertex -45.15 6.03 35
vertex -45.53 5.64 33
vertex -47.23 5.28 35
endloop
endfacet
facet normal -0.153 0.987 0.048
outer loop
vertex -47.23 5.28 35
vertex -45.53 5.64 33
vertex -47.34 5.36 33
endloop
endfacet
facet normal -0.912 0.398 0.096
outer loop
vertex -45.15 6.03 35
vertex -45.02 6.81 33
vertex -45.53 5.64 33
endloop
endfacet
facet normal -1 -0 -0.015
outer loop
vertex -45.02 10.7 33
vertex -45.02 6.81 33
vertex -45.05 10.93 35
endloop
endfacet
facet normal -0.998 0.02 -0.057
outer loop
vertex -45.05 10.93 35
vertex -45.02 6.81 33
vertex -45.15 6.03 35
endloop
endfacet
facet normal -0.791 -0.611 -0.027
outer loop
vertex -45.73 11.81 35
vertex -45.63 11.77 33
vertex -45.05 10.93 35
endloop
endfacet
facet normal -0.868 -0.495 0.044
outer loop
vertex -45.05 10.93 35
vertex -45.63 11.77 33
vertex -45.02 10.7 33
endloop
endfacet
facet normal -0.167 -0.986 -0
outer loop
vertex -47.34 12.06 35
vertex -47.34 12.06 33
vertex -45.63 11.77 33
endloop
endfacet
facet normal -0.153 -0.988 0.012
outer loop
vertex -47.34 12.06 35
vertex -45.63 11.77 33
vertex -45.73 11.81 35
endloop
endfacet
facet normal 0.007 1 0.017
outer loop
vertex -45.03 17.11 33
vertex -55.14 17.18 33
vertex -44.11 17.07 35
endloop
endfacet
facet normal 0.01 1 -0
outer loop
vertex -44.11 17.07 35
vertex -55.14 17.18 33
vertex -55.14 17.18 35
endloop
endfacet
facet normal 0.133 0.99 -0.041
outer loop
vertex -44.11 17.07 35
vertex -41.76 16.67 33
vertex -45.03 17.11 33
endloop
endfacet
facet normal 0.687 0.723 -0.069
outer loop
vertex -40.2 16.01 35
vertex -38.79 14.48 33
vertex -40.38 15.99 33
endloop
endfacet
facet normal 0.52 0.852 -0.055
outer loop
vertex -40.2 16.01 35
vertex -40.38 15.99 33
vertex -40.79 16.24 33
endloop
endfacet
facet normal 0.405 0.914 -0.014
outer loop
vertex -40.2 16.01 35
vertex -40.79 16.24 33
vertex -41.76 16.67 33
endloop
endfacet
facet normal 0.26 0.959 0.114
outer loop
vertex -40.2 16.01 35
vertex -41.76 16.67 33
vertex -44.11 17.07 35
endloop
endfacet
facet normal 0.954 0.269 -0.135
outer loop
vertex -37.94 12.47 35
vertex -37.77 10.86 33
vertex -38.79 14.48 33
endloop
endfacet
facet normal 0.829 0.529 0.18
outer loop
vertex -37.94 12.47 35
vertex -38.79 14.48 33
vertex -40.2 16.01 35
endloop
endfacet
facet normal 0.892 -0.442 -0.093
outer loop
vertex -38.54 4.27 35
vertex -39.04 3.68 33
vertex -37.9 5.98 33
endloop
endfacet
facet normal 0.954 -0.295 0.053
outer loop
vertex -38.54 4.27 35
vertex -37.9 5.98 33
vertex -37.83 6.57 35
endloop
endfacet
facet normal 0.999 -0.027 -0.027
outer loop
vertex -37.83 6.57 35
vertex -37.9 5.98 33
vertex -37.77 10.86 33
endloop
endfacet
facet normal 0.997 0.019 0.07
outer loop
vertex -37.83 6.57 35
vertex -37.77 10.86 33
vertex -37.94 12.47 35
endloop
endfacet
facet normal 0.217 -0.976 0.004
outer loop
vertex -41.85 2.83 35
vertex -41.9 2.81 33
vertex -39.96 3.25 35
endloop
endfacet
facet normal 0.29 -0.954 -0.072
outer loop
vertex -39.96 3.25 35
vertex -41.9 2.81 33
vertex -39.04 3.68 33
endloop
endfacet
facet normal 0.581 -0.809 0.093
outer loop
vertex -39.96 3.25 35
vertex -39.04 3.68 33
vertex -38.54 4.27 35
endloop
endfacet
facet normal 0.429 0.899 0.088
outer loop
vertex -38.87 1.41 35
vertex -39.51 1.91 33
vertex -41.85 2.83 35
endloop
endfacet
facet normal 0.352 0.936 -0.018
outer loop
vertex -41.85 2.83 35
vertex -39.51 1.91 33
vertex -41.9 2.81 33
endloop
endfacet
facet normal 0.918 0.38 0.115
outer loop
vertex -37.79 -1.2 35
vertex -37.83 -0.5 33
vertex -38.87 1.41 35
endloop
endfacet
facet normal 0.815 0.568 -0.119
outer loop
vertex -38.87 1.41 35
vertex -37.83 -0.5 33
vertex -39.51 1.91 33
endloop
endfacet
facet normal 1 0.008 0
outer loop
vertex -37.73 -12.82 33
vertex -37.83 -0.5 33
vertex -37.73 -12.82 35
endloop
endfacet
facet normal 1 0.005 -0.018
outer loop
vertex -37.73 -12.82 35
vertex -37.83 -0.5 33
vertex -37.79 -1.2 35
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -44.97 -12.82 33
vertex -37.73 -12.82 33
vertex -44.97 -12.82 35
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -44.97 -12.82 35
vertex -37.73 -12.82 33
vertex -37.73 -12.82 35
endloop
endfacet
facet normal -0.999 -0.01 0.045
outer loop
vertex -45.1 -0.3 33
vertex -44.97 -12.82 33
vertex -45 -1.31 35
endloop
endfacet
facet normal -1 -0.003 0
outer loop
vertex -45 -1.31 35
vertex -44.97 -12.82 33
vertex -44.97 -12.82 35
endloop
endfacet
facet normal -0.955 -0.281 -0.094
outer loop
vertex -45.5 0.39 35
vertex -45.1 -0.3 33
vertex -45 -1.31 35
endloop
endfacet
facet normal -0.171 -0.985 -0.005
outer loop
vertex -47.34 0.71 35
vertex -47.34 0.72 33
vertex -45.5 0.39 35
endloop
endfacet
facet normal -0.144 -0.989 -0.031
outer loop
vertex -45.5 0.39 35
vertex -47.34 0.72 33
vertex -45.76 0.49 33
endloop
endfacet
facet normal -0.766 -0.64 0.068
outer loop
vertex -45.5 0.39 35
vertex -45.76 0.49 33
vertex -45.1 -0.3 33
endloop
endfacet
facet normal 1 0 -0
outer loop
vertex -47.34 -12.82 33
vertex -47.34 0.72 33
vertex -47.34 -12.82 35
endloop
endfacet
facet normal 1 -0 -0
outer loop
vertex -47.34 -12.82 35
vertex -47.34 0.72 33
vertex -47.34 0.71 35
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -55.14 -12.82 33
vertex -47.34 -12.82 33
vertex -55.14 -12.82 35
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -55.14 -12.82 35
vertex -47.34 -12.82 33
vertex -47.34 -12.82 35
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -55.14 17.18 33
vertex -55.14 -12.82 33
vertex -55.14 17.18 35
endloop
endfacet
facet normal -1 -0 0
outer loop
vertex -55.14 17.18 35
vertex -55.14 -12.82 33
vertex -55.14 -12.82 35
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -55.14 -12.82 35
vertex -47.34 0.71 35
vertex -55.14 17.18 35
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -55.14 17.18 35
vertex -47.34 0.71 35
vertex -47.23 5.28 35
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex -55.14 17.18 35
vertex -47.23 5.28 35
vertex -47.34 12.06 35
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -55.14 -12.82 35
vertex -47.34 -12.82 35
vertex -47.34 0.71 35
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -47.23 5.28 35
vertex -47.34 0.71 35
vertex -45.5 0.39 35
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -47.23 5.28 35
vertex -45.5 0.39 35
vertex -41.85 2.83 35
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -41.85 2.83 35
vertex -45.5 0.39 35
vertex -45 -1.31 35
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -41.85 2.83 35
vertex -45 -1.31 35
vertex -37.79 -1.2 35
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -44.97 -12.82 35
vertex -37.79 -1.2 35
vertex -45 -1.31 35
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -44.97 -12.82 35
vertex -37.73 -12.82 35
vertex -37.79 -1.2 35
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex -41.85 2.83 35
vertex -37.79 -1.2 35
vertex -38.87 1.41 35
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -39.96 3.25 35
vertex -45.05 10.93 35
vertex -41.85 2.83 35
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -41.85 2.83 35
vertex -45.05 10.93 35
vertex -45.15 6.03 35
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -45.05 10.93 35
vertex -39.96 3.25 35
vertex -37.94 12.47 35
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -37.94 12.47 35
vertex -39.96 3.25 35
vertex -37.83 6.57 35
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -37.83 6.57 35
vertex -39.96 3.25 35
vertex -38.54 4.27 35
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -37.94 12.47 35
vertex -40.2 16.01 35
vertex -45.05 10.93 35
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -45.05 10.93 35
vertex -40.2 16.01 35
vertex -44.11 17.07 35
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -45.05 10.93 35
vertex -44.11 17.07 35
vertex -45.73 11.81 35
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -45.73 11.81 35
vertex -44.11 17.07 35
vertex -47.34 12.06 35
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -47.34 12.06 35
vertex -44.11 17.07 35
vertex -55.14 17.18 35
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -41.85 2.83 35
vertex -45.15 6.03 35
vertex -47.23 5.28 35
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -47.34 12.06 33
vertex -47.34 5.36 33
vertex -45.53 5.64 33
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex -47.34 12.06 33
vertex -45.53 5.64 33
vertex -45.63 11.77 33
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -45.63 11.77 33
vertex -45.53 5.64 33
vertex -45.02 6.81 33
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -45.63 11.77 33
vertex -45.02 6.81 33
vertex -45.02 10.7 33
endloop
endfacet
facet normal 0.95 -0.313 0
outer loop
vertex -61.39 3.63 33
vertex -56.92 17.18 33
vertex -61.39 3.63 35
endloop
endfacet
facet normal 0.95 -0.313 0
outer loop
vertex -61.39 3.63 35
vertex -56.92 17.18 33
vertex -56.92 17.18 35
endloop
endfacet
facet normal 0.959 0.285 0
outer loop
vertex -56.5 -12.82 33
vertex -61.39 3.63 33
vertex -56.5 -12.82 35
endloop
endfacet
facet normal 0.959 0.285 -0
outer loop
vertex -56.5 -12.82 35
vertex -61.39 3.63 33
vertex -61.39 3.63 35
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -64.56 -12.82 33
vertex -56.5 -12.82 33
vertex -64.56 -12.82 35
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -64.56 -12.82 35
vertex -56.5 -12.82 33
vertex -56.5 -12.82 35
endloop
endfacet
facet normal -0.971 -0.238 0
outer loop
vertex -67.71 0.04 33
vertex -64.56 -12.82 33
vertex -67.71 0.04 35
endloop
endfacet
facet normal -0.971 -0.238 0
outer loop
vertex -67.71 0.04 35
vertex -64.56 -12.82 33
vertex -64.56 -12.82 35
endloop
endfacet
facet normal 1 0 -0
outer loop
vertex -67.71 -12.82 33
vertex -67.71 0.04 33
vertex -67.71 -12.82 35
endloop
endfacet
facet normal 1 -0 0
outer loop
vertex -67.71 -12.82 35
vertex -67.71 0.04 33
vertex -67.71 0.04 35
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -75.51 -12.82 33
vertex -67.71 -12.82 33
vertex -75.51 -12.82 35
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -75.51 -12.82 35
vertex -67.71 -12.82 33
vertex -67.71 -12.82 35
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -75.51 17.18 33
vertex -75.51 -12.82 33
vertex -75.51 17.18 35
endloop
endfacet
facet normal -1 -0 0
outer loop
vertex -75.51 17.18 35
vertex -75.51 -12.82 33
vertex -75.51 -12.82 35
endloop
endfacet
facet normal 0 1 -0
outer loop
vertex -67.71 17.18 33
vertex -75.51 17.18 33
vertex -67.71 17.18 35
endloop
endfacet
facet normal 0 1 -0
outer loop
vertex -67.71 17.18 35
vertex -75.51 17.18 33
vertex -75.51 17.18 35
endloop
endfacet
facet normal 1 0 -0
outer loop
vertex -67.71 5.52 33
vertex -67.71 17.18 33
vertex -67.71 5.52 35
endloop
endfacet
facet normal 1 -0 0
outer loop
vertex -67.71 5.52 35
vertex -67.71 17.18 33
vertex -67.71 17.18 35
endloop
endfacet
facet normal -0.958 0.285 0
outer loop
vertex -64.24 17.18 33
vertex -67.71 5.52 33
vertex -64.24 17.18 35
endloop
endfacet
facet normal -0.958 0.285 0
outer loop
vertex -64.24 17.18 35
vertex -67.71 5.52 33
vertex -67.71 5.52 35
endloop
endfacet
facet normal 0 1 -0
outer loop
vertex -56.92 17.18 33
vertex -64.24 17.18 33
vertex -56.92 17.18 35
endloop
endfacet
facet normal 0 1 -0
outer loop
vertex -56.92 17.18 35
vertex -64.24 17.18 33
vertex -64.24 17.18 35
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -56.92 17.18 35
vertex -64.24 17.18 35
vertex -61.39 3.63 35
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -61.39 3.63 35
vertex -64.24 17.18 35
vertex -67.71 5.52 35
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -61.39 3.63 35
vertex -67.71 5.52 35
vertex -67.71 0.04 35
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -67.71 0.04 35
vertex -67.71 5.52 35
vertex -75.51 17.18 35
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -67.71 0.04 35
vertex -75.51 17.18 35
vertex -75.51 -12.82 35
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -67.71 5.52 35
vertex -67.71 17.18 35
vertex -75.51 17.18 35
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -75.51 -12.82 35
vertex -67.71 -12.82 35
vertex -67.71 0.04 35
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -67.71 0.04 35
vertex -64.56 -12.82 35
vertex -61.39 3.63 35
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -61.39 3.63 35
vertex -64.56 -12.82 35
vertex -56.5 -12.82 35
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -85.85 8.1 33
vertex -78.6 8.1 33
vertex -85.85 8.1 35
endloop
endfacet
facet normal 0.007 -1 0.025
outer loop
vertex -85.85 8.1 35
vertex -78.6 8.1 33
vertex -78.51 8.15 35
endloop
endfacet
facet normal -1 -0.021 -0.008
outer loop
vertex -85.93 11.91 33
vertex -85.85 8.1 33
vertex -85.95 12.07 35
endloop
endfacet
facet normal -1 -0.025 0
outer loop
vertex -85.95 12.07 35
vertex -85.85 8.1 33
vertex -85.85 8.1 35
endloop
endfacet
facet normal -0.558 -0.825 -0.09
outer loop
vertex -87.06 12.82 35
vertex -86.53 12.68 33
vertex -85.95 12.07 35
endloop
endfacet
facet normal -0.788 -0.614 0.041
outer loop
vertex -85.95 12.07 35
vertex -86.53 12.68 33
vertex -85.93 11.91 33
endloop
endfacet
facet normal 0.6 -0.791 -0.12
outer loop
vertex -88.39 11.81 35
vertex -87.79 12.57 33
vertex -87.06 12.82 35
endloop
endfacet
facet normal 0.087 -0.992 0.092
outer loop
vertex -87.06 12.82 35
vertex -87.79 12.57 33
vertex -86.53 12.68 33
endloop
endfacet
facet normal 0.88 -0.468 0.086
outer loop
vertex -88.39 11.81 35
vertex -88.46 11.31 33
vertex -87.79 12.57 33
endloop
endfacet
facet normal 0.889 0.457 -0.033
outer loop
vertex -87.65 7.51 35
vertex -88.32 8.67 33
vertex -88.37 8.91 35
endloop
endfacet
facet normal 0.998 0.053 0.019
outer loop
vertex -88.37 8.91 35
vertex -88.32 8.67 33
vertex -88.46 11.31 33
endloop
endfacet
facet normal 0.999 0.007 -0.037
outer loop
vertex -88.37 8.91 35
vertex -88.46 11.31 33
vertex -88.39 11.81 35
endloop
endfacet
facet normal 0.829 0.557 0.045
outer loop
vertex -87.65 7.51 35
vertex -87.42 7.33 33
vertex -88.32 8.67 33
endloop
endfacet
facet normal 0.703 0.711 -0.01
outer loop
vertex -79.07 1.06 35
vertex -79.24 1.2 33
vertex -81.78 3.71 33
endloop
endfacet
facet normal 0.674 0.736 0.062
outer loop
vertex -79.07 1.06 35
vertex -81.78 3.71 33
vertex -82.52 4.22 35
endloop
endfacet
facet normal 0.54 0.841 -0.015
outer loop
vertex -82.52 4.22 35
vertex -81.78 3.71 33
vertex -87.42 7.33 33
endloop
endfacet
facet normal 0.54 0.842 -0.014
outer loop
vertex -82.52 4.22 35
vertex -87.42 7.33 33
vertex -87.65 7.51 35
endloop
endfacet
facet normal 0.993 0.106 -0.05
outer loop
vertex -78.02 -2.87 35
vertex -77.94 -4.56 33
vertex -78.31 -1.09 33
endloop
endfacet
facet normal 0.962 0.257 0.089
outer loop
vertex -78.02 -2.87 35
vertex -78.31 -1.09 33
vertex -79.07 1.06 35
endloop
endfacet
facet normal 0.925 0.376 -0.052
outer loop
vertex -79.07 1.06 35
vertex -78.31 -1.09 33
vertex -79.24 1.2 33
endloop
endfacet
facet normal 0.977 -0.205 0.064
outer loop
vertex -78.58 -9.72 35
vertex -78.26 -8.82 33
vertex -78.01 -7 35
endloop
endfacet
facet normal 0.996 -0.075 -0.056
outer loop
vertex -78.01 -7 35
vertex -78.26 -8.82 33
vertex -77.94 -4.56 33
endloop
endfacet
facet normal 0.999 0.002 0.038
outer loop
vertex -78.01 -7 35
vertex -77.94 -4.56 33
vertex -78.02 -2.87 35
endloop
endfacet
facet normal 0.763 -0.643 0.066
outer loop
vertex -80.23 -11.68 35
vertex -79.88 -11.47 33
vertex -78.58 -9.72 35
endloop
endfacet
facet normal 0.849 -0.519 -0.098
outer loop
vertex -78.58 -9.72 35
vertex -79.88 -11.47 33
vertex -78.26 -8.82 33
endloop
endfacet
facet normal 0.053 -0.997 0.047
outer loop
vertex -87.7 -13.44 35
vertex -84.22 -13.35 33
vertex -83.74 -13.23 35
endloop
endfacet
facet normal 0.397 -0.917 -0.04
outer loop
vertex -83.74 -13.23 35
vertex -84.22 -13.35 33
vertex -79.88 -11.47 33
endloop
endfacet
facet normal 0.404 -0.914 -0.025
outer loop
vertex -83.74 -13.23 35
vertex -79.88 -11.47 33
vertex -80.23 -11.68 35
endloop
endfacet
facet normal -0.189 -0.979 0.075
outer loop
vertex -90.76 -12.85 35
vertex -90.1 -13.13 33
vertex -87.7 -13.44 35
endloop
endfacet
facet normal -0.037 -0.993 -0.109
outer loop
vertex -87.7 -13.44 35
vertex -90.1 -13.13 33
vertex -84.22 -13.35 33
endloop
endfacet
facet normal -0.703 -0.708 0.075
outer loop
vertex -94.42 -10.21 35
vertex -94.16 -10.68 33
vertex -92.95 -11.67 35
endloop
endfacet
facet normal -0.513 -0.851 -0.111
outer loop
vertex -92.95 -11.67 35
vertex -94.16 -10.68 33
vertex -90.1 -13.13 33
endloop
endfacet
facet normal -0.474 -0.88 -0.033
outer loop
vertex -92.95 -11.67 35
vertex -90.1 -13.13 33
vertex -90.76 -12.85 35
endloop
endfacet
facet normal -0.945 -0.327 -0.022
outer loop
vertex -95.42 -7.17 35
vertex -95.44 -6.98 33
vertex -94.16 -10.68 33
endloop
endfacet
facet normal -0.949 -0.312 -0.05
outer loop
vertex -95.42 -7.17 35
vertex -94.16 -10.68 33
vertex -94.42 -10.21 35
endloop
endfacet
facet normal -1 -0.02 0
outer loop
vertex -95.54 -2.08 33
vertex -95.44 -6.98 33
vertex -95.54 -2.08 35
endloop
endfacet
facet normal -1 -0.024 0.008
outer loop
vertex -95.54 -2.08 35
vertex -95.44 -6.98 33
vertex -95.42 -7.17 35
endloop
endfacet
facet normal 0 1 -0
outer loop
vertex -88.29 -2.08 33
vertex -95.54 -2.08 33
vertex -88.29 -2.08 35
endloop
endfacet
facet normal 0 1 -0
outer loop
vertex -88.29 -2.08 35
vertex -95.54 -2.08 33
vertex -95.54 -2.08 35
endloop
endfacet
facet normal 1 0.021 0.005
outer loop
vertex -88.17 -7.7 33
vertex -88.29 -2.08 33
vertex -88.18 -7.66 35
endloop
endfacet
facet normal 1 0.02 -0
outer loop
vertex -88.18 -7.66 35
vertex -88.29 -2.08 33
vertex -88.29 -2.08 35
endloop
endfacet
facet normal 0.554 0.832 0.033
outer loop
vertex -87.24 -8.4 35
vertex -87.06 -8.44 33
vertex -88.17 -7.7 33
endloop
endfacet
facet normal 0.619 0.786 -0.013
outer loop
vertex -87.24 -8.4 35
vertex -88.17 -7.7 33
vertex -88.18 -7.66 35
endloop
endfacet
facet normal -0.388 0.92 0.06
outer loop
vertex -86.04 -8.14 35
vertex -85.78 -7.9 33
vertex -87.06 -8.44 33
endloop
endfacet
facet normal -0.212 0.977 -0.039
outer loop
vertex -86.04 -8.14 35
vertex -87.06 -8.44 33
vertex -87.24 -8.4 35
endloop
endfacet
facet normal -0.962 0.266 0.055
outer loop
vertex -85.43 -7.05 35
vertex -85.36 -6.38 33
vertex -85.78 -7.9 33
endloop
endfacet
facet normal -0.871 0.488 -0.055
outer loop
vertex -85.43 -7.05 35
vertex -85.78 -7.9 33
vertex -86.04 -8.14 35
endloop
endfacet
facet normal -0.943 -0.325 -0.07
outer loop
vertex -85.98 -2.59 35
vertex -85.67 -3.06 33
vertex -85.45 -4.13 35
endloop
endfacet
facet normal -0.994 -0.093 0.06
outer loop
vertex -85.45 -4.13 35
vertex -85.67 -3.06 33
vertex -85.36 -6.38 33
endloop
endfacet
facet normal -0.999 -0.007 -0.037
outer loop
vertex -85.45 -4.13 35
vertex -85.36 -6.38 33
vertex -85.43 -7.05 35
endloop
endfacet
facet normal -0.615 -0.786 -0.061
outer loop
vertex -88.46 -0.65 35
vertex -87.15 -1.52 33
vertex -85.98 -2.59 35
endloop
endfacet
facet normal -0.72 -0.692 0.051
outer loop
vertex -85.98 -2.59 35
vertex -87.15 -1.52 33
vertex -85.67 -3.06 33
endloop
endfacet
facet normal -0.679 -0.733 0.048
outer loop
vertex -94.37 3.81 35
vertex -93.53 2.9 33
vertex -93 2.54 35
endloop
endfacet
facet normal -0.575 -0.818 0.005
outer loop
vertex -93 2.54 35
vertex -93.53 2.9 33
vertex -88.46 -0.65 35
endloop
endfacet
facet normal -0.569 -0.822 -0.015
outer loop
vertex -88.46 -0.65 35
vertex -93.53 2.9 33
vertex -87.15 -1.52 33
endloop
endfacet
facet normal -0.808 -0.585 -0.073
outer loop
vertex -94.37 3.81 35
vertex -94.89 4.78 33
vertex -93.53 2.9 33
endloop
endfacet
facet normal -0.953 -0.304 0.012
outer loop
vertex -95.79 7.68 35
vertex -95.71 7.35 33
vertex -94.89 4.78 33
endloop
endfacet
facet normal -0.936 -0.343 0.077
outer loop
vertex -95.79 7.68 35
vertex -94.89 4.78 33
vertex -94.37 3.81 35
endloop
endfacet
facet normal -0.995 0.077 0.07
outer loop
vertex -95.33 13.63 35
vertex -95.51 13.12 33
vertex -95.79 7.68 35
endloop
endfacet
facet normal -0.998 0.035 -0.046
outer loop
vertex -95.79 7.68 35
vertex -95.51 13.12 33
vertex -95.71 7.35 33
endloop
endfacet
facet normal -0.555 0.829 0.074
outer loop
vertex -91.94 17.01 35
vertex -93.64 16.05 33
vertex -94 15.63 35
endloop
endfacet
facet normal -0.832 0.553 -0.034
outer loop
vertex -94 15.63 35
vertex -93.64 16.05 33
vertex -95.33 13.63 35
endloop
endfacet
facet normal -0.841 0.537 -0.061
outer loop
vertex -95.33 13.63 35
vertex -93.64 16.05 33
vertex -95.51 13.12 33
endloop
endfacet
facet normal -0.233 0.97 0.072
outer loop
vertex -88.82 17.76 35
vertex -89.65 17.71 33
vertex -91.94 17.01 35
endloop
endfacet
facet normal -0.382 0.917 -0.116
outer loop
vertex -91.94 17.01 35
vertex -89.65 17.71 33
vertex -93.64 16.05 33
endloop
endfacet
facet normal 0.223 0.971 0.083
outer loop
vertex -82.46 17.02 35
vertex -83.94 17.53 33
vertex -85.55 17.73 35
endloop
endfacet
facet normal 0.031 0.997 -0.074
outer loop
vertex -85.55 17.73 35
vertex -83.94 17.53 33
vertex -89.65 17.71 33
endloop
endfacet
facet normal 0.009 1 -0.029
outer loop
vertex -85.55 17.73 35
vertex -89.65 17.71 33
vertex -88.82 17.76 35
endloop
endfacet
facet normal 0.571 0.817 0.087
outer loop
vertex -79.57 15 35
vertex -79.98 15.5 33
vertex -82.46 17.02 35
endloop
endfacet
facet normal 0.453 0.884 -0.11
outer loop
vertex -82.46 17.02 35
vertex -79.98 15.5 33
vertex -83.94 17.53 33
endloop
endfacet
facet normal 0.997 0.064 0.037
outer loop
vertex -78.51 8.15 35
vertex -78.71 12.41 33
vertex -78.78 12.33 35
endloop
endfacet
facet normal 0.986 0.164 0.041
outer loop
vertex -78.78 12.33 35
vertex -78.71 12.41 33
vertex -78.88 12.93 35
endloop
endfacet
facet normal 0.949 0.316 -0.002
outer loop
vertex -78.88 12.93 35
vertex -78.71 12.41 33
vertex -79.57 15 35
endloop
endfacet
facet normal 0.921 0.378 -0.094
outer loop
vertex -79.57 15 35
vertex -78.71 12.41 33
vertex -79.98 15.5 33
endloop
endfacet
facet normal 0.999 0.025 -0.046
outer loop
vertex -78.6 8.1 33
vertex -78.71 12.41 33
vertex -78.51 8.15 35
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -85.85 8.1 35
vertex -78.51 8.15 35
vertex -85.95 12.07 35
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex -85.95 12.07 35
vertex -78.51 8.15 35
vertex -78.78 12.33 35
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -85.95 12.07 35
vertex -78.78 12.33 35
vertex -87.06 12.82 35
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex -87.06 12.82 35
vertex -78.78 12.33 35
vertex -78.88 12.93 35
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -87.06 12.82 35
vertex -78.88 12.93 35
vertex -82.46 17.02 35
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -78.88 12.93 35
vertex -79.57 15 35
vertex -82.46 17.02 35
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -82.46 17.02 35
vertex -85.55 17.73 35
vertex -87.06 12.82 35
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -87.06 12.82 35
vertex -85.55 17.73 35
vertex -88.82 17.76 35
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -87.06 12.82 35
vertex -88.82 17.76 35
vertex -88.39 11.81 35
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -88.39 11.81 35
vertex -88.82 17.76 35
vertex -91.94 17.01 35
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -88.39 11.81 35
vertex -91.94 17.01 35
vertex -94 15.63 35
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -88.39 11.81 35
vertex -94 15.63 35
vertex -95.79 7.68 35
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -95.79 7.68 35
vertex -94 15.63 35
vertex -95.33 13.63 35
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -88.39 11.81 35
vertex -95.79 7.68 35
vertex -88.37 8.91 35
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -88.37 8.91 35
vertex -95.79 7.68 35
vertex -94.37 3.81 35
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -82.52 4.22 35
vertex -94.37 3.81 35
vertex -79.07 1.06 35
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -79.07 1.06 35
vertex -94.37 3.81 35
vertex -93 2.54 35
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -79.07 1.06 35
vertex -93 2.54 35
vertex -88.46 -0.65 35
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -79.07 1.06 35
vertex -88.46 -0.65 35
vertex -78.02 -2.87 35
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -78.02 -2.87 35
vertex -88.46 -0.65 35
vertex -85.98 -2.59 35
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -78.02 -2.87 35
vertex -85.98 -2.59 35
vertex -85.45 -4.13 35
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -78.02 -2.87 35
vertex -85.45 -4.13 35
vertex -78.01 -7 35
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -78.01 -7 35
vertex -85.45 -4.13 35
vertex -85.43 -7.05 35
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -78.01 -7 35
vertex -85.43 -7.05 35
vertex -86.04 -8.14 35
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -78.01 -7 35
vertex -86.04 -8.14 35
vertex -78.58 -9.72 35
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -78.58 -9.72 35
vertex -86.04 -8.14 35
vertex -87.24 -8.4 35
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -78.58 -9.72 35
vertex -87.24 -8.4 35
vertex -80.23 -11.68 35
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -87.24 -8.4 35
vertex -87.7 -13.44 35
vertex -83.74 -13.23 35
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -87.24 -8.4 35
vertex -88.18 -7.66 35
vertex -87.7 -13.44 35
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -87.7 -13.44 35
vertex -88.18 -7.66 35
vertex -90.76 -12.85 35
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -90.76 -12.85 35
vertex -88.18 -7.66 35
vertex -92.95 -11.67 35
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -92.95 -11.67 35
vertex -88.18 -7.66 35
vertex -94.42 -10.21 35
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -94.42 -10.21 35
vertex -88.18 -7.66 35
vertex -95.42 -7.17 35
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex -95.42 -7.17 35
vertex -88.18 -7.66 35
vertex -88.29 -2.08 35
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -95.42 -7.17 35
vertex -88.29 -2.08 35
vertex -95.54 -2.08 35
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -83.74 -13.23 35
vertex -80.23 -11.68 35
vertex -87.24 -8.4 35
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -94.37 3.81 35
vertex -82.52 4.22 35
vertex -87.65 7.51 35
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -94.37 3.81 35
vertex -87.65 7.51 35
vertex -88.37 8.91 35
endloop
endfacet
facet normal 0.928 -0.368 0.066
outer loop
vertex 11.67 -56.94 33
vertex 11.68 -57.45 30
vertex 12.35 -55.76 30
endloop
endfacet
facet normal 0.783 -0.618 -0.065
outer loop
vertex 11.67 -56.94 33
vertex 12.35 -55.76 30
vertex 12.79 -55.52 33
endloop
endfacet
facet normal 0.194 -0.98 0.05
outer loop
vertex 12.79 -55.52 33
vertex 12.35 -55.76 30
vertex 14.56 -55.17 33
endloop
endfacet
facet normal 0.322 -0.945 -0.052
outer loop
vertex 14.56 -55.17 33
vertex 12.35 -55.76 30
vertex 14.05 -55.18 30
endloop
endfacet
facet normal -0.368 -0.928 0.066
outer loop
vertex 14.56 -55.17 33
vertex 14.05 -55.18 30
vertex 15.74 -55.85 30
endloop
endfacet
facet normal -0.618 -0.783 -0.065
outer loop
vertex 14.56 -55.17 33
vertex 15.74 -55.85 30
vertex 15.98 -56.29 33
endloop
endfacet
facet normal -0.98 -0.194 0.05
outer loop
vertex 15.98 -56.29 33
vertex 15.74 -55.85 30
vertex 16.33 -58.06 33
endloop
endfacet
facet normal -0.945 -0.322 -0.052
outer loop
vertex 16.33 -58.06 33
vertex 15.74 -55.85 30
vertex 16.32 -57.55 30
endloop
endfacet
facet normal -0.928 0.368 0.066
outer loop
vertex 16.33 -58.06 33
vertex 16.32 -57.55 30
vertex 15.65 -59.24 30
endloop
endfacet
facet normal -0.783 0.618 -0.065
outer loop
vertex 16.33 -58.06 33
vertex 15.65 -59.24 30
vertex 15.21 -59.48 33
endloop
endfacet
facet normal -0.194 0.98 0.05
outer loop
vertex 15.21 -59.48 33
vertex 15.65 -59.24 30
vertex 13.44 -59.83 33
endloop
endfacet
facet normal -0.322 0.945 -0.052
outer loop
vertex 13.44 -59.83 33
vertex 15.65 -59.24 30
vertex 13.95 -59.82 30
endloop
endfacet
facet normal 0.368 0.928 0.066
outer loop
vertex 13.44 -59.83 33
vertex 13.95 -59.82 30
vertex 12.26 -59.15 30
endloop
endfacet
facet normal 0.618 0.783 -0.065
outer loop
vertex 13.44 -59.83 33
vertex 12.26 -59.15 30
vertex 12.02 -58.71 33
endloop
endfacet
facet normal 0.98 0.194 0.05
outer loop
vertex 12.02 -58.71 33
vertex 12.26 -59.15 30
vertex 11.67 -56.94 33
endloop
endfacet
facet normal 0.945 0.322 -0.052
outer loop
vertex 11.67 -56.94 33
vertex 12.26 -59.15 30
vertex 11.68 -57.45 30
endloop
endfacet
facet normal 0.368 0.928 0.066
outer loop
vertex 13.44 55.17 33
vertex 13.95 55.18 30
vertex 12.26 55.85 30
endloop
endfacet
facet normal 0.618 0.783 -0.065
outer loop
vertex 13.44 55.17 33
vertex 12.26 55.85 30
vertex 12.02 56.29 33
endloop
endfacet
facet normal 0.98 0.194 0.05
outer loop
vertex 12.02 56.29 33
vertex 12.26 55.85 30
vertex 11.67 58.06 33
endloop
endfacet
facet normal 0.945 0.322 -0.052
outer loop
vertex 11.67 58.06 33
vertex 12.26 55.85 30
vertex 11.68 57.55 30
endloop
endfacet
facet normal 0.928 -0.368 0.066
outer loop
vertex 11.67 58.06 33
vertex 11.68 57.55 30
vertex 12.35 59.24 30
endloop
endfacet
facet normal 0.783 -0.618 -0.065
outer loop
vertex 11.67 58.06 33
vertex 12.35 59.24 30
vertex 12.79 59.48 33
endloop
endfacet
facet normal 0.194 -0.98 0.05
outer loop
vertex 12.79 59.48 33
vertex 12.35 59.24 30
vertex 14.56 59.83 33
endloop
endfacet
facet normal 0.322 -0.945 -0.052
outer loop
vertex 14.56 59.83 33
vertex 12.35 59.24 30
vertex 14.05 59.82 30
endloop
endfacet
facet normal -0.368 -0.928 0.066
outer loop
vertex 14.56 59.83 33
vertex 14.05 59.82 30
vertex 15.74 59.15 30
endloop
endfacet
facet normal -0.618 -0.783 -0.065
outer loop
vertex 14.56 59.83 33
vertex 15.74 59.15 30
vertex 15.98 58.71 33
endloop
endfacet
facet normal -0.98 -0.194 0.05
outer loop
vertex 15.98 58.71 33
vertex 15.74 59.15 30
vertex 16.33 56.94 33
endloop
endfacet
facet normal -0.945 -0.322 -0.052
outer loop
vertex 16.33 56.94 33
vertex 15.74 59.15 30
vertex 16.32 57.45 30
endloop
endfacet
facet normal -0.928 0.368 0.066
outer loop
vertex 16.33 56.94 33
vertex 16.32 57.45 30
vertex 15.65 55.76 30
endloop
endfacet
facet normal -0.783 0.618 -0.065
outer loop
vertex 16.33 56.94 33
vertex 15.65 55.76 30
vertex 15.21 55.52 33
endloop
endfacet
facet normal -0.194 0.98 0.05
outer loop
vertex 15.21 55.52 33
vertex 15.65 55.76 30
vertex 13.44 55.17 33
endloop
endfacet
facet normal -0.322 0.945 -0.052
outer loop
vertex 13.44 55.17 33
vertex 15.65 55.76 30
vertex 13.95 55.18 30
endloop
endfacet
facet normal -0.928 0.368 0.066
outer loop
vertex -135.67 56.94 33
vertex -135.68 57.45 30
vertex -136.35 55.76 30
endloop
endfacet
facet normal -0.783 0.618 -0.065
outer loop
vertex -135.67 56.94 33
vertex -136.35 55.76 30
vertex -136.79 55.52 33
endloop
endfacet
facet normal -0.194 0.98 0.05
outer loop
vertex -136.79 55.52 33
vertex -136.35 55.76 30
vertex -138.56 55.17 33
endloop
endfacet
facet normal -0.322 0.945 -0.052
outer loop
vertex -138.56 55.17 33
vertex -136.35 55.76 30
vertex -138.05 55.18 30
endloop
endfacet
facet normal 0.368 0.928 0.066
outer loop
vertex -138.56 55.17 33
vertex -138.05 55.18 30
vertex -139.74 55.85 30
endloop
endfacet
facet normal 0.618 0.783 -0.065
outer loop
vertex -138.56 55.17 33
vertex -139.74 55.85 30
vertex -139.98 56.29 33
endloop
endfacet
facet normal 0.98 0.194 0.05
outer loop
vertex -139.98 56.29 33
vertex -139.74 55.85 30
vertex -140.33 58.06 33
endloop
endfacet
facet normal 0.945 0.322 -0.052
outer loop
vertex -140.33 58.06 33
vertex -139.74 55.85 30
vertex -140.32 57.55 30
endloop
endfacet
facet normal 0.928 -0.368 0.066
outer loop
vertex -140.33 58.06 33
vertex -140.32 57.55 30
vertex -139.65 59.24 30
endloop
endfacet
facet normal 0.783 -0.618 -0.065
outer loop
vertex -140.33 58.06 33
vertex -139.65 59.24 30
vertex -139.21 59.48 33
endloop
endfacet
facet normal 0.194 -0.98 0.05
outer loop
vertex -139.21 59.48 33
vertex -139.65 59.24 30
vertex -137.44 59.83 33
endloop
endfacet
facet normal 0.322 -0.945 -0.052
outer loop
vertex -137.44 59.83 33
vertex -139.65 59.24 30
vertex -137.95 59.82 30
endloop
endfacet
facet normal -0.368 -0.928 0.066
outer loop
vertex -137.44 59.83 33
vertex -137.95 59.82 30
vertex -136.26 59.15 30
endloop
endfacet
facet normal -0.618 -0.783 -0.065
outer loop
vertex -137.44 59.83 33
vertex -136.26 59.15 30
vertex -136.02 58.71 33
endloop
endfacet
facet normal -0.98 -0.194 0.05
outer loop
vertex -136.02 58.71 33
vertex -136.26 59.15 30
vertex -135.67 56.94 33
endloop
endfacet
facet normal -0.945 -0.322 -0.052
outer loop
vertex -135.67 56.94 33
vertex -136.26 59.15 30
vertex -135.68 57.45 30
endloop
endfacet
facet normal -0.368 -0.928 0.066
outer loop
vertex -137.44 -55.17 33
vertex -137.95 -55.18 30
vertex -136.26 -55.85 30
endloop
endfacet
facet normal -0.618 -0.783 -0.065
outer loop
vertex -137.44 -55.17 33
vertex -136.26 -55.85 30
vertex -136.02 -56.29 33
endloop
endfacet
facet normal -0.98 -0.194 0.05
outer loop
vertex -136.02 -56.29 33
vertex -136.26 -55.85 30
vertex -135.67 -58.06 33
endloop
endfacet
facet normal -0.945 -0.322 -0.052
outer loop
vertex -135.67 -58.06 33
vertex -136.26 -55.85 30
vertex -135.68 -57.55 30
endloop
endfacet
facet normal -0.928 0.368 0.066
outer loop
vertex -135.67 -58.06 33
vertex -135.68 -57.55 30
vertex -136.35 -59.24 30
endloop
endfacet
facet normal -0.783 0.618 -0.065
outer loop
vertex -135.67 -58.06 33
vertex -136.35 -59.24 30
vertex -136.79 -59.48 33
endloop
endfacet
facet normal -0.194 0.98 0.05
outer loop
vertex -136.79 -59.48 33
vertex -136.35 -59.24 30
vertex -138.56 -59.83 33
endloop
endfacet
facet normal -0.322 0.945 -0.052
outer loop
vertex -138.56 -59.83 33
vertex -136.35 -59.24 30
vertex -138.05 -59.82 30
endloop
endfacet
facet normal 0.368 0.928 0.066
outer loop
vertex -138.56 -59.83 33
vertex -138.05 -59.82 30
vertex -139.74 -59.15 30
endloop
endfacet
facet normal 0.618 0.783 -0.065
outer loop
vertex -138.56 -59.83 33
vertex -139.74 -59.15 30
vertex -139.98 -58.71 33
endloop
endfacet
facet normal 0.98 0.194 0.05
outer loop
vertex -139.98 -58.71 33
vertex -139.74 -59.15 30
vertex -140.33 -56.94 33
endloop
endfacet
facet normal 0.945 0.322 -0.052
outer loop
vertex -140.33 -56.94 33
vertex -139.74 -59.15 30
vertex -140.32 -57.45 30
endloop
endfacet
facet normal 0.928 -0.368 0.066
outer loop
vertex -140.33 -56.94 33
vertex -140.32 -57.45 30
vertex -139.65 -55.76 30
endloop
endfacet
facet normal 0.783 -0.618 -0.065
outer loop
vertex -140.33 -56.94 33
vertex -139.65 -55.76 30
vertex -139.21 -55.52 33
endloop
endfacet
facet normal 0.194 -0.98 0.05
outer loop
vertex -139.21 -55.52 33
vertex -139.65 -55.76 30
vertex -137.44 -55.17 33
endloop
endfacet
facet normal 0.322 -0.945 -0.052
outer loop
vertex -137.44 -55.17 33
vertex -139.65 -55.76 30
vertex -137.95 -55.18 30
endloop
endfacet
facet normal 1 0 -0
outer loop
vertex 14 -53.5 30
vertex 14 53.5 30
vertex 14 -53.5 33
endloop
endfacet
facet normal 1 -0 0
outer loop
vertex 14 -53.5 33
vertex 14 53.5 30
vertex 14 53.5 33
endloop
endfacet
facet normal -0.985 -0.171 -0
outer loop
vertex 10 -57.5 33
vertex 10 -57.5 30
vertex 10.32 -59.34 33
endloop
endfacet
facet normal -0.991 -0.127 0.028
outer loop
vertex 10.32 -59.34 33
vertex 10 -57.5 30
vertex 10.15 -58.67 30
endloop
endfacet
facet normal -0.836 -0.543 -0.074
outer loop
vertex 10.32 -59.34 33
vertex 10.15 -58.67 30
vertex 11.52 -60.78 30
endloop
endfacet
facet normal -0.687 -0.723 0.072
outer loop
vertex 10.32 -59.34 33
vertex 11.52 -60.78 30
vertex 12.14 -61.07 33
endloop
endfacet
facet normal -0.201 -0.978 -0.053
outer loop
vertex 12.14 -61.07 33
vertex 11.52 -60.78 30
vertex 14.57 -61.57 33
endloop
endfacet
facet normal -0.299 -0.953 0.053
outer loop
vertex 14.57 -61.57 33
vertex 11.52 -60.78 30
vertex 13.88 -61.52 30
endloop
endfacet
facet normal 0.249 -0.966 -0.073
outer loop
vertex 14.57 -61.57 33
vertex 13.88 -61.52 30
vertex 16.32 -60.89 30
endloop
endfacet
facet normal 0.466 -0.882 0.072
outer loop
vertex 14.57 -61.57 33
vertex 16.32 -60.89 30
vertex 16.8 -60.39 33
endloop
endfacet
facet normal 0.864 -0.501 -0.055
outer loop
vertex 16.8 -60.39 33
vertex 16.32 -60.89 30
vertex 18.04 -58.25 33
endloop
endfacet
facet normal 0.806 -0.589 0.056
outer loop
vertex 18.04 -58.25 33
vertex 16.32 -60.89 30
vertex 17.78 -58.89 30
endloop
endfacet
facet normal 0.995 -0.067 -0.072
outer loop
vertex 18.04 -58.25 33
vertex 17.78 -58.89 30
vertex 17.95 -56.38 30
endloop
endfacet
facet normal 0.984 0.163 0.072
outer loop
vertex 18.04 -58.25 33
vertex 17.95 -56.38 30
vertex 17.63 -55.77 33
endloop
endfacet
facet normal 0.749 0.66 -0.054
outer loop
vertex 17.63 -55.77 33
vertex 17.95 -56.38 30
vertex 15.99 -53.91 33
endloop
endfacet
facet normal 0.815 0.577 0.057
outer loop
vertex 15.99 -53.91 33
vertex 17.95 -56.38 30
vertex 16.52 -54.36 30
endloop
endfacet
facet normal 0.449 0.892 -0.054
outer loop
vertex 15.99 -53.91 33
vertex 16.52 -54.36 30
vertex 15.03 -53.61 30
endloop
endfacet
facet normal 0.202 0.979 0.033
outer loop
vertex 15.99 -53.91 33
vertex 15.03 -53.61 30
vertex 14 -53.5 33
endloop
endfacet
facet normal 0.106 0.994 0
outer loop
vertex 14 -53.5 33
vertex 15.03 -53.61 30
vertex 14 -53.5 30
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -134 -57.5 30
vertex 10 -57.5 30
vertex -134 -57.5 33
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -134 -57.5 33
vertex 10 -57.5 30
vertex 10 -57.5 33
endloop
endfacet
facet normal -0.202 0.979 -0.043
outer loop
vertex -138.16 -53.4 33
vertex -138 -53.5 30
vertex -139.99 -53.91 30
endloop
endfacet
facet normal -0.376 0.924 0.072
outer loop
vertex -138.16 -53.4 33
vertex -139.99 -53.91 30
vertex -140.52 -54.36 33
endloop
endfacet
facet normal -0.815 0.577 -0.057
outer loop
vertex -140.52 -54.36 33
vertex -139.99 -53.91 30
vertex -141.95 -56.38 33
endloop
endfacet
facet normal -0.749 0.66 0.054
outer loop
vertex -141.95 -56.38 33
vertex -139.99 -53.91 30
vertex -141.63 -55.77 30
endloop
endfacet
facet normal -0.984 0.163 -0.072
outer loop
vertex -141.95 -56.38 33
vertex -141.63 -55.77 30
vertex -142.04 -58.25 30
endloop
endfacet
facet normal -0.995 -0.067 0.072
outer loop
vertex -141.95 -56.38 33
vertex -142.04 -58.25 30
vertex -141.78 -58.89 33
endloop
endfacet
facet normal -0.806 -0.589 -0.056
outer loop
vertex -141.78 -58.89 33
vertex -142.04 -58.25 30
vertex -140.32 -60.89 33
endloop
endfacet
facet normal -0.864 -0.501 0.055
outer loop
vertex -140.32 -60.89 33
vertex -142.04 -58.25 30
vertex -140.8 -60.39 30
endloop
endfacet
facet normal -0.466 -0.882 -0.072
outer loop
vertex -140.32 -60.89 33
vertex -140.8 -60.39 30
vertex -138.57 -61.57 30
endloop
endfacet
facet normal -0.249 -0.966 0.073
outer loop
vertex -140.32 -60.89 33
vertex -138.57 -61.57 30
vertex -137.88 -61.52 33
endloop
endfacet
facet normal 0.299 -0.953 -0.053
outer loop
vertex -137.88 -61.52 33
vertex -138.57 -61.57 30
vertex -135.52 -60.78 33
endloop
endfacet
facet normal 0.201 -0.978 0.053
outer loop
vertex -135.52 -60.78 33
vertex -138.57 -61.57 30
vertex -136.14 -61.07 30
endloop
endfacet
facet normal 0.687 -0.723 -0.072
outer loop
vertex -135.52 -60.78 33
vertex -136.14 -61.07 30
vertex -134.32 -59.34 30
endloop
endfacet
facet normal 0.836 -0.543 0.074
outer loop
vertex -135.52 -60.78 33
vertex -134.32 -59.34 30
vertex -134.15 -58.67 33
endloop
endfacet
facet normal 0.991 -0.127 -0.028
outer loop
vertex -134.15 -58.67 33
vertex -134.32 -59.34 30
vertex -134 -57.5 33
endloop
endfacet
facet normal 0.985 -0.171 0
outer loop
vertex -134 -57.5 33
vertex -134.32 -59.34 30
vertex -134 -57.5 30
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -138 53.5 30
vertex -138 -53.5 30
vertex -138 53.5 33
endloop
endfacet
facet normal -0.999 0.001 -0.053
outer loop
vertex -138 53.5 33
vertex -138 -53.5 30
vertex -138.16 -53.4 33
endloop
endfacet
facet normal 0.985 0.171 0
outer loop
vertex -134 57.5 33
vertex -134 57.5 30
vertex -134.32 59.34 33
endloop
endfacet
facet normal 0.991 0.127 0.028
outer loop
vertex -134.32 59.34 33
vertex -134 57.5 30
vertex -134.15 58.67 30
endloop
endfacet
facet normal 0.836 0.543 -0.074
outer loop
vertex -134.32 59.34 33
vertex -134.15 58.67 30
vertex -135.52 60.78 30
endloop
endfacet
facet normal 0.687 0.723 0.072
outer loop
vertex -134.32 59.34 33
vertex -135.52 60.78 30
vertex -136.14 61.07 33
endloop
endfacet
facet normal 0.201 0.978 -0.053
outer loop
vertex -136.14 61.07 33
vertex -135.52 60.78 30
vertex -138.57 61.57 33
endloop
endfacet
facet normal 0.299 0.953 0.053
outer loop
vertex -138.57 61.57 33
vertex -135.52 60.78 30
vertex -137.88 61.52 30
endloop
endfacet
facet normal -0.249 0.966 -0.073
outer loop
vertex -138.57 61.57 33
vertex -137.88 61.52 30
vertex -140.32 60.89 30
endloop
endfacet
facet normal -0.466 0.882 0.072
outer loop
vertex -138.57 61.57 33
vertex -140.32 60.89 30
vertex -140.8 60.39 33
endloop
endfacet
facet normal -0.864 0.501 -0.055
outer loop
vertex -140.8 60.39 33
vertex -140.32 60.89 30
vertex -142.04 58.25 33
endloop
endfacet
facet normal -0.806 0.589 0.056
outer loop
vertex -142.04 58.25 33
vertex -140.32 60.89 30
vertex -141.78 58.89 30
endloop
endfacet
facet normal -0.995 0.067 -0.072
outer loop
vertex -142.04 58.25 33
vertex -141.78 58.89 30
vertex -141.95 56.38 30
endloop
endfacet
facet normal -0.984 -0.163 0.072
outer loop
vertex -142.04 58.25 33
vertex -141.95 56.38 30
vertex -141.63 55.77 33
endloop
endfacet
facet normal -0.749 -0.66 -0.054
outer loop
vertex -141.63 55.77 33
vertex -141.95 56.38 30
vertex -139.99 53.91 33
endloop
endfacet
facet normal -0.815 -0.577 0.057
outer loop
vertex -139.99 53.91 33
vertex -141.95 56.38 30
vertex -140.52 54.36 30
endloop
endfacet
facet normal -0.449 -0.892 -0.054
outer loop
vertex -139.99 53.91 33
vertex -140.52 54.36 30
vertex -139.03 53.61 30
endloop
endfacet
facet normal -0.202 -0.979 0.033
outer loop
vertex -139.99 53.91 33
vertex -139.03 53.61 30
vertex -138 53.5 33
endloop
endfacet
facet normal -0.106 -0.994 0
outer loop
vertex -138 53.5 33
vertex -139.03 53.61 30
vertex -138 53.5 30
endloop
endfacet
facet normal 0 1 -0
outer loop
vertex 10 57.5 30
vertex -134 57.5 30
vertex 10 57.5 33
endloop
endfacet
facet normal 0 1 -0
outer loop
vertex 10 57.5 33
vertex -134 57.5 30
vertex -134 57.5 33
endloop
endfacet
facet normal 0.171 -0.985 0
outer loop
vertex 14 53.5 33
vertex 14 53.5 30
vertex 15.84 53.82 33
endloop
endfacet
facet normal 0.127 -0.991 0.028
outer loop
vertex 15.84 53.82 33
vertex 14 53.5 30
vertex 15.17 53.65 30
endloop
endfacet
facet normal 0.543 -0.836 -0.074
outer loop
vertex 15.84 53.82 33
vertex 15.17 53.65 30
vertex 17.28 55.02 30
endloop
endfacet
facet normal 0.723 -0.687 0.072
outer loop
vertex 15.84 53.82 33
vertex 17.28 55.02 30
vertex 17.57 55.64 33
endloop
endfacet
facet normal 0.978 -0.201 -0.053
outer loop
vertex 17.57 55.64 33
vertex 17.28 55.02 30
vertex 18.07 58.07 33
endloop
endfacet
facet normal 0.953 -0.299 0.053
outer loop
vertex 18.07 58.07 33
vertex 17.28 55.02 30
vertex 18.02 57.38 30
endloop
endfacet
facet normal 0.966 0.249 -0.073
outer loop
vertex 18.07 58.07 33
vertex 18.02 57.38 30
vertex 17.39 59.82 30
endloop
endfacet
facet normal 0.882 0.466 0.072
outer loop
vertex 18.07 58.07 33
vertex 17.39 59.82 30
vertex 16.89 60.3 33
endloop
endfacet
facet normal 0.501 0.864 -0.055
outer loop
vertex 16.89 60.3 33
vertex 17.39 59.82 30
vertex 14.75 61.54 33
endloop
endfacet
facet normal 0.589 0.806 0.056
outer loop
vertex 14.75 61.54 33
vertex 17.39 59.82 30
vertex 15.39 61.28 30
endloop
endfacet
facet normal 0.067 0.995 -0.072
outer loop
vertex 14.75 61.54 33
vertex 15.39 61.28 30
vertex 12.88 61.45 30
endloop
endfacet
facet normal -0.163 0.984 0.072
outer loop
vertex 14.75 61.54 33
vertex 12.88 61.45 30
vertex 12.27 61.13 33
endloop
endfacet
facet normal -0.66 0.749 -0.054
outer loop
vertex 12.27 61.13 33
vertex 12.88 61.45 30
vertex 10.41 59.49 33
endloop
endfacet
facet normal -0.577 0.815 0.057
outer loop
vertex 10.41 59.49 33
vertex 12.88 61.45 30
vertex 10.86 60.02 30
endloop
endfacet
facet normal -0.892 0.449 -0.054
outer loop
vertex 10.41 59.49 33
vertex 10.86 60.02 30
vertex 10.11 58.53 30
endloop
endfacet
facet normal -0.979 0.202 0.033
outer loop
vertex 10.41 59.49 33
vertex 10.11 58.53 30
vertex 10 57.5 33
endloop
endfacet
facet normal -0.994 0.106 0
outer loop
vertex 10 57.5 33
vertex 10.11 58.53 30
vertex 10 57.5 30
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -35.26 2.24 33
vertex -31.81 0.07 33
vertex -28.24 2.24 33
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -28.24 2.24 33
vertex -31.81 0.07 33
vertex -27.39 1.89 33
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -35.18 6.19 33
vertex -39.04 3.68 33
vertex -35.26 2.24 33
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -35.26 2.24 33
vertex -39.04 3.68 33
vertex -39.51 1.91 33
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -39.51 1.91 33
vertex -39.04 3.68 33
vertex -41.9 2.81 33
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -39.04 3.68 33
vertex -35.18 6.19 33
vertex -37.9 5.98 33
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -37.9 5.98 33
vertex -35.18 6.19 33
vertex -34.51 8.56 33
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -37.9 5.98 33
vertex -34.51 8.56 33
vertex -37.77 10.86 33
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -37.77 10.86 33
vertex -34.51 8.56 33
vertex -33.09 10.3 33
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex -37.77 10.86 33
vertex -33.09 10.3 33
vertex -38.79 14.48 33
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -38.79 14.48 33
vertex -33.09 10.3 33
vertex -29.75 11.99 33
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex -38.79 14.48 33
vertex -29.75 11.99 33
vertex -40.38 15.99 33
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -40.38 15.99 33
vertex -29.75 11.99 33
vertex -26.81 12.21 33
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex -40.38 15.99 33
vertex -26.81 12.21 33
vertex -40.79 16.24 33
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -40.79 16.24 33
vertex -26.81 12.21 33
vertex -25.89 12.19 33
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -40.79 16.24 33
vertex -25.89 12.19 33
vertex -25.03 12.12 33
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -22.25 11.57 33
vertex 10 57.5 33
vertex -25.03 12.12 33
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -25.03 12.12 33
vertex 10 57.5 33
vertex -41.76 16.67 33
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -25.03 12.12 33
vertex -41.76 16.67 33
vertex -40.79 16.24 33
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 10 57.5 33
vertex -22.25 11.57 33
vertex 14 53.5 33
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -22.25 11.57 33
vertex -19.74 9.7 33
vertex 14 53.5 33
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 14 53.5 33
vertex -19.74 9.7 33
vertex -18.82 7.88 33
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 14 53.5 33
vertex -18.82 7.88 33
vertex -18.44 4.42 33
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 14 53.5 33
vertex -18.44 4.42 33
vertex 14 -53.5 33
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 14 -53.5 33
vertex -18.44 4.42 33
vertex -18.38 -12.82 33
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 14 -53.5 33
vertex -18.38 -12.82 33
vertex 10 -57.5 33
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 10 -57.5 33
vertex -18.38 -12.82 33
vertex -25.66 -12.82 33
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 10 -57.5 33
vertex -25.66 -12.82 33
vertex -28.78 -13.2 33
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -28.78 -13.2 33
vertex -25.66 -12.82 33
vertex -26.83 -12.22 33
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex -26.83 -12.22 33
vertex -25.66 -12.82 33
vertex -25.68 -10.71 33
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 10 -57.5 33
vertex -28.78 -13.2 33
vertex -32.26 -12.98 33
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 10 -57.5 33
vertex -32.26 -12.98 33
vertex -37.73 -12.82 33
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 10 -57.5 33
vertex -37.73 -12.82 33
vertex -44.97 -12.82 33
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -32.26 -12.98 33
vertex -34.21 -11.67 33
vertex -37.73 -12.82 33
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -37.73 -12.82 33
vertex -34.21 -11.67 33
vertex -35.14 -9.62 33
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -37.73 -12.82 33
vertex -35.14 -9.62 33
vertex -37.83 -0.5 33
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -37.83 -0.5 33
vertex -35.14 -9.62 33
vertex -35.14 -3.11 33
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -37.83 -0.5 33
vertex -35.14 -3.11 33
vertex -34.16 -1.27 33
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex -37.83 -0.5 33
vertex -34.16 -1.27 33
vertex -35.26 2.24 33
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -35.26 2.24 33
vertex -34.16 -1.27 33
vertex -31.81 0.07 33
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -27.39 1.89 33
vertex -26.3 2.53 33
vertex -28.24 2.24 33
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -28.24 2.24 33
vertex -26.3 2.53 33
vertex -25.91 3.42 33
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -25.91 3.42 33
vertex -26.3 2.53 33
vertex -26.13 2.72 33
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -26.13 2.72 33
vertex -26.3 2.53 33
vertex -26.17 2.66 33
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -28.24 2.24 33
vertex -25.91 3.42 33
vertex -28.21 6.39 33
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex -28.21 6.39 33
vertex -25.91 3.42 33
vertex -25.97 6.78 33
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -28.21 6.39 33
vertex -25.97 6.78 33
vertex -27.95 7.59 33
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex -27.95 7.59 33
vertex -25.97 6.78 33
vertex -26.69 7.86 33
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 15.84 53.82 33
vertex 13.44 55.17 33
vertex 14 53.5 33
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex 13.44 55.17 33
vertex 15.84 53.82 33
vertex 15.21 55.52 33
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 15.21 55.52 33
vertex 15.84 53.82 33
vertex 17.57 55.64 33
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 15.21 55.52 33
vertex 17.57 55.64 33
vertex 16.33 56.94 33
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 16.33 56.94 33
vertex 17.57 55.64 33
vertex 18.07 58.07 33
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 16.33 56.94 33
vertex 18.07 58.07 33
vertex 15.98 58.71 33
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex 15.98 58.71 33
vertex 18.07 58.07 33
vertex 16.89 60.3 33
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 15.98 58.71 33
vertex 16.89 60.3 33
vertex 14.56 59.83 33
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 14.56 59.83 33
vertex 16.89 60.3 33
vertex 14.75 61.54 33
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 14.56 59.83 33
vertex 14.75 61.54 33
vertex 12.27 61.13 33
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 14.56 59.83 33
vertex 12.27 61.13 33
vertex 12.79 59.48 33
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 12.79 59.48 33
vertex 12.27 61.13 33
vertex 10.41 59.49 33
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 12.79 59.48 33
vertex 10.41 59.49 33
vertex 11.67 58.06 33
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 11.67 58.06 33
vertex 10.41 59.49 33
vertex 10 57.5 33
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 11.67 58.06 33
vertex 10 57.5 33
vertex 12.02 56.29 33
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 12.02 56.29 33
vertex 10 57.5 33
vertex 13.44 55.17 33
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 13.44 55.17 33
vertex 10 57.5 33
vertex 14 53.5 33
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -134 57.5 33
vertex -64.24 17.18 33
vertex 10 57.5 33
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 10 57.5 33
vertex -64.24 17.18 33
vertex -56.92 17.18 33
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 10 57.5 33
vertex -56.92 17.18 33
vertex -55.14 17.18 33
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -55.14 17.18 33
vertex -56.92 17.18 33
vertex -61.39 3.63 33
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -55.14 17.18 33
vertex -61.39 3.63 33
vertex -55.14 -12.82 33
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -55.14 -12.82 33
vertex -61.39 3.63 33
vertex -56.5 -12.82 33
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -55.14 -12.82 33
vertex -56.5 -12.82 33
vertex 10 -57.5 33
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 10 -57.5 33
vertex -56.5 -12.82 33
vertex -64.56 -12.82 33
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 10 -57.5 33
vertex -64.56 -12.82 33
vertex -134 -57.5 33
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -134 -57.5 33
vertex -64.56 -12.82 33
vertex -67.71 -12.82 33
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -134 -57.5 33
vertex -67.71 -12.82 33
vertex -75.51 -12.82 33
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -134.32 59.34 33
vertex -135.67 56.94 33
vertex -134 57.5 33
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -135.67 56.94 33
vertex -134.32 59.34 33
vertex -136.02 58.71 33
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -136.02 58.71 33
vertex -134.32 59.34 33
vertex -137.44 59.83 33
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex -137.44 59.83 33
vertex -134.32 59.34 33
vertex -136.14 61.07 33
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -137.44 59.83 33
vertex -136.14 61.07 33
vertex -138.57 61.57 33
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -137.44 59.83 33
vertex -138.57 61.57 33
vertex -139.21 59.48 33
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -139.21 59.48 33
vertex -138.57 61.57 33
vertex -140.8 60.39 33
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -139.21 59.48 33
vertex -140.8 60.39 33
vertex -140.33 58.06 33
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -140.33 58.06 33
vertex -140.8 60.39 33
vertex -142.04 58.25 33
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -140.33 58.06 33
vertex -142.04 58.25 33
vertex -139.98 56.29 33
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -139.98 56.29 33
vertex -142.04 58.25 33
vertex -141.63 55.77 33
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -139.98 56.29 33
vertex -141.63 55.77 33
vertex -138.56 55.17 33
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -138.56 55.17 33
vertex -141.63 55.77 33
vertex -139.99 53.91 33
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -138.56 55.17 33
vertex -139.99 53.91 33
vertex -138 53.5 33
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -138.56 55.17 33
vertex -138 53.5 33
vertex -136.79 55.52 33
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -136.79 55.52 33
vertex -138 53.5 33
vertex -134 57.5 33
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -136.79 55.52 33
vertex -134 57.5 33
vertex -135.67 56.94 33
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -138.16 -53.4 33
vertex -106.06 -12.82 33
vertex -138 53.5 33
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -138 53.5 33
vertex -106.06 -12.82 33
vertex -106.06 17.18 33
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex -138 53.5 33
vertex -106.06 17.18 33
vertex -134 57.5 33
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -134 57.5 33
vertex -106.06 17.18 33
vertex -98.26 17.18 33
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -134 57.5 33
vertex -98.26 17.18 33
vertex -89.65 17.71 33
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -89.65 17.71 33
vertex -98.26 17.18 33
vertex -93.64 16.05 33
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -93.64 16.05 33
vertex -98.26 17.18 33
vertex -95.51 13.12 33
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -95.51 13.12 33
vertex -98.26 17.18 33
vertex -95.71 7.35 33
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -95.71 7.35 33
vertex -98.26 17.18 33
vertex -98.26 -12.82 33
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -95.71 7.35 33
vertex -98.26 -12.82 33
vertex -95.54 -2.08 33
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -95.54 -2.08 33
vertex -98.26 -12.82 33
vertex -95.44 -6.98 33
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -95.44 -6.98 33
vertex -98.26 -12.82 33
vertex -94.16 -10.68 33
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -94.16 -10.68 33
vertex -98.26 -12.82 33
vertex -90.1 -13.13 33
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -90.1 -13.13 33
vertex -98.26 -12.82 33
vertex -134 -57.5 33
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -90.1 -13.13 33
vertex -134 -57.5 33
vertex -84.22 -13.35 33
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -84.22 -13.35 33
vertex -134 -57.5 33
vertex -75.51 -12.82 33
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -84.22 -13.35 33
vertex -75.51 -12.82 33
vertex -79.88 -11.47 33
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex -79.88 -11.47 33
vertex -75.51 -12.82 33
vertex -78.26 -8.82 33
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex -78.26 -8.82 33
vertex -75.51 -12.82 33
vertex -77.94 -4.56 33
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex -77.94 -4.56 33
vertex -75.51 -12.82 33
vertex -78.31 -1.09 33
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -78.31 -1.09 33
vertex -75.51 -12.82 33
vertex -75.51 17.18 33
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -78.31 -1.09 33
vertex -75.51 17.18 33
vertex -78.6 8.1 33
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -78.31 -1.09 33
vertex -78.6 8.1 33
vertex -79.24 1.2 33
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -79.24 1.2 33
vertex -78.6 8.1 33
vertex -81.78 3.71 33
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -81.78 3.71 33
vertex -78.6 8.1 33
vertex -85.85 8.1 33
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -81.78 3.71 33
vertex -85.85 8.1 33
vertex -87.42 7.33 33
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -87.42 7.33 33
vertex -85.85 8.1 33
vertex -88.32 8.67 33
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex -88.32 8.67 33
vertex -85.85 8.1 33
vertex -85.93 11.91 33
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -88.32 8.67 33
vertex -85.93 11.91 33
vertex -88.46 11.31 33
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -88.46 11.31 33
vertex -85.93 11.91 33
vertex -87.79 12.57 33
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex -87.79 12.57 33
vertex -85.93 11.91 33
vertex -86.53 12.68 33
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -137.44 -55.17 33
vertex -138.16 -53.4 33
vertex -139.21 -55.52 33
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -139.21 -55.52 33
vertex -138.16 -53.4 33
vertex -140.52 -54.36 33
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -139.21 -55.52 33
vertex -140.52 -54.36 33
vertex -141.95 -56.38 33
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -139.21 -55.52 33
vertex -141.95 -56.38 33
vertex -140.33 -56.94 33
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -140.33 -56.94 33
vertex -141.95 -56.38 33
vertex -141.78 -58.89 33
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -140.33 -56.94 33
vertex -141.78 -58.89 33
vertex -139.98 -58.71 33
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -139.98 -58.71 33
vertex -141.78 -58.89 33
vertex -140.32 -60.89 33
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -139.98 -58.71 33
vertex -140.32 -60.89 33
vertex -138.56 -59.83 33
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -138.56 -59.83 33
vertex -140.32 -60.89 33
vertex -137.88 -61.52 33
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -138.56 -59.83 33
vertex -137.88 -61.52 33
vertex -135.52 -60.78 33
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex -138.56 -59.83 33
vertex -135.52 -60.78 33
vertex -136.79 -59.48 33
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex -136.79 -59.48 33
vertex -135.52 -60.78 33
vertex -135.67 -58.06 33
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -135.67 -58.06 33
vertex -135.52 -60.78 33
vertex -134.15 -58.67 33
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -135.67 -58.06 33
vertex -134.15 -58.67 33
vertex -134 -57.5 33
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -135.67 -58.06 33
vertex -134 -57.5 33
vertex -136.02 -56.29 33
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex -136.02 -56.29 33
vertex -134 -57.5 33
vertex -137.44 -55.17 33
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex -137.44 -55.17 33
vertex -134 -57.5 33
vertex -138.16 -53.4 33
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 10.32 -59.34 33
vertex 11.67 -56.94 33
vertex 10 -57.5 33
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 11.67 -56.94 33
vertex 10.32 -59.34 33
vertex 12.02 -58.71 33
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 12.02 -58.71 33
vertex 10.32 -59.34 33
vertex 13.44 -59.83 33
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 13.44 -59.83 33
vertex 10.32 -59.34 33
vertex 12.14 -61.07 33
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 13.44 -59.83 33
vertex 12.14 -61.07 33
vertex 14.57 -61.57 33
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 13.44 -59.83 33
vertex 14.57 -61.57 33
vertex 15.21 -59.48 33
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 15.21 -59.48 33
vertex 14.57 -61.57 33
vertex 16.8 -60.39 33
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex 15.21 -59.48 33
vertex 16.8 -60.39 33
vertex 16.33 -58.06 33
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 16.33 -58.06 33
vertex 16.8 -60.39 33
vertex 18.04 -58.25 33
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex 16.33 -58.06 33
vertex 18.04 -58.25 33
vertex 15.98 -56.29 33
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex 15.98 -56.29 33
vertex 18.04 -58.25 33
vertex 17.63 -55.77 33
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 15.98 -56.29 33
vertex 17.63 -55.77 33
vertex 14.56 -55.17 33
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex 14.56 -55.17 33
vertex 17.63 -55.77 33
vertex 15.99 -53.91 33
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 14.56 -55.17 33
vertex 15.99 -53.91 33
vertex 14 -53.5 33
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 14.56 -55.17 33
vertex 14 -53.5 33
vertex 12.79 -55.52 33
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 12.79 -55.52 33
vertex 14 -53.5 33
vertex 10 -57.5 33
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 12.79 -55.52 33
vertex 10 -57.5 33
vertex 11.67 -56.94 33
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -88.29 -2.08 33
vertex -87.15 -1.52 33
vertex -95.54 -2.08 33
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -95.54 -2.08 33
vertex -87.15 -1.52 33
vertex -93.53 2.9 33
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -88.17 -7.7 33
vertex -85.67 -3.06 33
vertex -88.29 -2.08 33
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -88.17 -7.7 33
vertex -85.36 -6.38 33
vertex -85.67 -3.06 33
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -85.36 -6.38 33
vertex -88.17 -7.7 33
vertex -85.78 -7.9 33
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -85.78 -7.9 33
vertex -88.17 -7.7 33
vertex -87.06 -8.44 33
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex -88.29 -2.08 33
vertex -85.67 -3.06 33
vertex -87.15 -1.52 33
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -93.53 2.9 33
vertex -94.89 4.78 33
vertex -95.54 -2.08 33
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -95.54 -2.08 33
vertex -94.89 4.78 33
vertex -95.71 7.35 33
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex -89.65 17.71 33
vertex -83.94 17.53 33
vertex -134 57.5 33
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -134 57.5 33
vertex -83.94 17.53 33
vertex -75.51 17.18 33
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -83.94 17.53 33
vertex -79.98 15.5 33
vertex -75.51 17.18 33
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -75.51 17.18 33
vertex -79.98 15.5 33
vertex -78.71 12.41 33
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -75.51 17.18 33
vertex -78.71 12.41 33
vertex -78.6 8.1 33
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -64.56 -12.82 33
vertex -67.71 0.04 33
vertex -67.71 -12.82 33
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -75.51 17.18 33
vertex -67.71 17.18 33
vertex -134 57.5 33
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -134 57.5 33
vertex -67.71 17.18 33
vertex -64.24 17.18 33
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -67.71 17.18 33
vertex -67.71 5.52 33
vertex -64.24 17.18 33
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -55.14 17.18 33
vertex -45.03 17.11 33
vertex 10 57.5 33
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 10 57.5 33
vertex -45.03 17.11 33
vertex -41.76 16.67 33
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -35.26 2.24 33
vertex -39.51 1.91 33
vertex -37.83 -0.5 33
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 10 -57.5 33
vertex -44.97 -12.82 33
vertex -47.34 -12.82 33
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -47.34 -12.82 33
vertex -44.97 -12.82 33
vertex -45.1 -0.3 33
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -47.34 -12.82 33
vertex -45.1 -0.3 33
vertex -47.34 0.72 33
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex -47.34 0.72 33
vertex -45.1 -0.3 33
vertex -45.76 0.49 33
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -47.34 -12.82 33
vertex -55.14 -12.82 33
vertex 10 -57.5 33
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -98.26 -12.82 33
vertex -106.06 -12.82 33
vertex -134 -57.5 33
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -134 -57.5 33
vertex -106.06 -12.82 33
vertex -138.16 -53.4 33
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 11.68 -57.45 30
vertex 10.15 -58.67 30
vertex 10 -57.5 30
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 11.68 -57.45 30
vertex 10 -57.5 30
vertex 12.35 -55.76 30
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 12.35 -55.76 30
vertex 10 -57.5 30
vertex 14 -53.5 30
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 12.35 -55.76 30
vertex 14 -53.5 30
vertex 14.05 -55.18 30
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 14.05 -55.18 30
vertex 14 -53.5 30
vertex 15.03 -53.61 30
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 10.15 -58.67 30
vertex 11.68 -57.45 30
vertex 12.26 -59.15 30
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 10.15 -58.67 30
vertex 12.26 -59.15 30
vertex 11.52 -60.78 30
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 11.52 -60.78 30
vertex 12.26 -59.15 30
vertex 13.95 -59.82 30
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 11.52 -60.78 30
vertex 13.95 -59.82 30
vertex 13.88 -61.52 30
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 13.88 -61.52 30
vertex 13.95 -59.82 30
vertex 16.32 -60.89 30
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 16.32 -60.89 30
vertex 13.95 -59.82 30
vertex 15.65 -59.24 30
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 16.32 -60.89 30
vertex 15.65 -59.24 30
vertex 17.78 -58.89 30
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 17.78 -58.89 30
vertex 15.65 -59.24 30
vertex 16.32 -57.55 30
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 17.78 -58.89 30
vertex 16.32 -57.55 30
vertex 17.95 -56.38 30
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 17.95 -56.38 30
vertex 16.32 -57.55 30
vertex 15.74 -55.85 30
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 17.95 -56.38 30
vertex 15.74 -55.85 30
vertex 16.52 -54.36 30
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 16.52 -54.36 30
vertex 15.74 -55.85 30
vertex 15.03 -53.61 30
endloop
endfacet
facet normal -0 -0 -1
outer loop
vertex 15.03 -53.61 30
vertex 15.74 -55.85 30
vertex 14.05 -55.18 30
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 13.95 55.18 30
vertex 15.17 53.65 30
vertex 14 53.5 30
endloop
endfacet
facet normal -0 -0 -1
outer loop
vertex 13.95 55.18 30
vertex 14 53.5 30
vertex 12.26 55.85 30
endloop
endfacet
facet normal -0 -0 -1
outer loop
vertex 12.26 55.85 30
vertex 14 53.5 30
vertex 10 57.5 30
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 12.26 55.85 30
vertex 10 57.5 30
vertex 11.68 57.55 30
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 11.68 57.55 30
vertex 10 57.5 30
vertex 10.11 58.53 30
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 11.68 57.55 30
vertex 10.11 58.53 30
vertex 12.35 59.24 30
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 12.35 59.24 30
vertex 10.11 58.53 30
vertex 10.86 60.02 30
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 12.35 59.24 30
vertex 10.86 60.02 30
vertex 12.88 61.45 30
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 15.65 55.76 30
vertex 15.17 53.65 30
vertex 13.95 55.18 30
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 15.17 53.65 30
vertex 15.65 55.76 30
vertex 17.28 55.02 30
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 17.28 55.02 30
vertex 15.65 55.76 30
vertex 18.02 57.38 30
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 18.02 57.38 30
vertex 15.65 55.76 30
vertex 16.32 57.45 30
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 18.02 57.38 30
vertex 16.32 57.45 30
vertex 17.39 59.82 30
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 17.39 59.82 30
vertex 16.32 57.45 30
vertex 15.74 59.15 30
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 17.39 59.82 30
vertex 15.74 59.15 30
vertex 15.39 61.28 30
endloop
endfacet
facet normal -0 -0 -1
outer loop
vertex 15.39 61.28 30
vertex 15.74 59.15 30
vertex 14.05 59.82 30
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 15.39 61.28 30
vertex 14.05 59.82 30
vertex 12.88 61.45 30
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 12.88 61.45 30
vertex 14.05 59.82 30
vertex 12.35 59.24 30
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -135.68 57.45 30
vertex -134.15 58.67 30
vertex -134 57.5 30
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex -135.68 57.45 30
vertex -134 57.5 30
vertex -136.35 55.76 30
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex -136.35 55.76 30
vertex -134 57.5 30
vertex -138 53.5 30
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex -136.35 55.76 30
vertex -138 53.5 30
vertex -138.05 55.18 30
endloop
endfacet
facet normal -0 -0 -1
outer loop
vertex -138.05 55.18 30
vertex -138 53.5 30
vertex -139.03 53.61 30
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex -134.15 58.67 30
vertex -135.68 57.45 30
vertex -136.26 59.15 30
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -134.15 58.67 30
vertex -136.26 59.15 30
vertex -135.52 60.78 30
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex -135.52 60.78 30
vertex -136.26 59.15 30
vertex -137.95 59.82 30
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex -135.52 60.78 30
vertex -137.95 59.82 30
vertex -137.88 61.52 30
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex -137.88 61.52 30
vertex -137.95 59.82 30
vertex -140.32 60.89 30
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex -140.32 60.89 30
vertex -137.95 59.82 30
vertex -139.65 59.24 30
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex -140.32 60.89 30
vertex -139.65 59.24 30
vertex -141.78 58.89 30
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex -141.78 58.89 30
vertex -139.65 59.24 30
vertex -140.32 57.55 30
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex -141.78 58.89 30
vertex -140.32 57.55 30
vertex -141.95 56.38 30
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -141.95 56.38 30
vertex -140.32 57.55 30
vertex -139.74 55.85 30
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex -141.95 56.38 30
vertex -139.74 55.85 30
vertex -140.52 54.36 30
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -140.52 54.36 30
vertex -139.74 55.85 30
vertex -139.03 53.61 30
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -139.03 53.61 30
vertex -139.74 55.85 30
vertex -138.05 55.18 30
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -137.95 -55.18 30
vertex -139.99 -53.91 30
vertex -138 -53.5 30
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -137.95 -55.18 30
vertex -138 -53.5 30
vertex -136.26 -55.85 30
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -136.26 -55.85 30
vertex -138 -53.5 30
vertex -134 -57.5 30
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex -136.26 -55.85 30
vertex -134 -57.5 30
vertex -135.68 -57.55 30
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex -135.68 -57.55 30
vertex -134 -57.5 30
vertex -134.32 -59.34 30
endloop
endfacet
facet normal -0 -0 -1
outer loop
vertex -135.68 -57.55 30
vertex -134.32 -59.34 30
vertex -136.35 -59.24 30
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex -136.35 -59.24 30
vertex -134.32 -59.34 30
vertex -136.14 -61.07 30
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -139.65 -55.76 30
vertex -139.99 -53.91 30
vertex -137.95 -55.18 30
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex -139.99 -53.91 30
vertex -139.65 -55.76 30
vertex -141.63 -55.77 30
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex -141.63 -55.77 30
vertex -139.65 -55.76 30
vertex -142.04 -58.25 30
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex -142.04 -58.25 30
vertex -139.65 -55.76 30
vertex -140.32 -57.45 30
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -142.04 -58.25 30
vertex -140.32 -57.45 30
vertex -139.74 -59.15 30
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex -142.04 -58.25 30
vertex -139.74 -59.15 30
vertex -140.8 -60.39 30
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -140.8 -60.39 30
vertex -139.74 -59.15 30
vertex -138.57 -61.57 30
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -138.57 -61.57 30
vertex -139.74 -59.15 30
vertex -138.05 -59.82 30
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -138.57 -61.57 30
vertex -138.05 -59.82 30
vertex -136.14 -61.07 30
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -136.14 -61.07 30
vertex -138.05 -59.82 30
vertex -136.35 -59.24 30
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 14 -53.5 30
vertex -138 -53.5 30
vertex 14 53.5 30
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 14 53.5 30
vertex -138 -53.5 30
vertex -138 53.5 30
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 14 53.5 30
vertex -138 53.5 30
vertex 10 57.5 30
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 10 57.5 30
vertex -138 53.5 30
vertex -134 57.5 30
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 10 -57.5 30
vertex -134 -57.5 30
vertex 14 -53.5 30
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 14 -53.5 30
vertex -134 -57.5 30
vertex -138 -53.5 30
endloop
endfacet
facet normal 0.23 0.973 -0.027
outer loop
vertex 41.4 38.09 -0
vertex 41.61 38.15 4
vertex 56.5 34.52 0
endloop
endfacet
facet normal 0.226 0.973 -0.041
outer loop
vertex 56.5 34.52 0
vertex 41.61 38.15 4
vertex 57.52 34.45 4
endloop
endfacet
facet normal 0.006 1 0.016
outer loop
vertex 57.52 34.45 4
vertex 116.94 34.09 4
vertex 56.5 34.52 0
endloop
endfacet
facet normal -0 0.994 0.111
outer loop
vertex 56.5 34.52 0
vertex 116.94 34.09 4
vertex 123.43 34.54 -0
endloop
endfacet
facet normal -0.138 0.984 -0.113
outer loop
vertex 123.43 34.54 -0
vertex 116.94 34.09 4
vertex 129.23 35.81 4
endloop
endfacet
facet normal -0.244 0.969 0.047
outer loop
vertex 123.43 34.54 -0
vertex 129.23 35.81 4
vertex 137.39 38.06 -0
endloop
endfacet
facet normal -0.242 0.969 0.051
outer loop
vertex 137.39 38.06 -0
vertex 129.23 35.81 4
vertex 138.4 38.1 4
endloop
endfacet
facet normal 0.343 0.934 -0.096
outer loop
vertex 137.39 38.06 -0
vertex 138.4 38.1 4
vertex 140.44 36.94 0
endloop
endfacet
facet normal 0.674 0.726 0.133
outer loop
vertex 140.44 36.94 0
vertex 138.4 38.1 4
vertex 141.47 35.25 4
endloop
endfacet
facet normal 0.963 0.221 -0.155
outer loop
vertex 140.44 36.94 0
vertex 141.47 35.25 4
vertex 141.48 32.4 -0
endloop
endfacet
facet normal 0.986 -0.137 0.1
outer loop
vertex 141.48 32.4 -0
vertex 141.47 35.25 4
vertex 141.01 31.94 4
endloop
endfacet
facet normal 0.579 -0.815 -0.026
outer loop
vertex 141.48 32.4 -0
vertex 141.01 31.94 4
vertex 138.17 29.92 4
endloop
endfacet
facet normal 0.55 -0.833 -0.061
outer loop
vertex 141.48 32.4 -0
vertex 138.17 29.92 4
vertex 137.65 29.87 0
endloop
endfacet
facet normal 0.408 0.911 -0.066
outer loop
vertex 137.59 -29.93 -0
vertex 138.01 -29.83 4
vertex 140.69 -31.32 0
endloop
endfacet
facet normal 0.63 0.764 0.138
outer loop
vertex 140.69 -31.32 0
vertex 138.01 -29.83 4
vertex 141.44 -32.66 4
endloop
endfacet
facet normal 0.974 0.193 -0.118
outer loop
vertex 140.69 -31.32 0
vertex 141.44 -32.66 4
vertex 141.47 -35.25 0
endloop
endfacet
facet normal 0.978 -0.171 0.118
outer loop
vertex 141.47 -35.25 0
vertex 141.44 -32.66 4
vertex 140.75 -36.6 4
endloop
endfacet
facet normal 0.675 -0.727 -0.124
outer loop
vertex 141.47 -35.25 0
vertex 140.75 -36.6 4
vertex 138.4 -38.1 0
endloop
endfacet
facet normal 0.426 -0.901 0.087
outer loop
vertex 138.4 -38.1 0
vertex 140.75 -36.6 4
vertex 137.6 -38.09 4
endloop
endfacet
facet normal -0.242 -0.969 -0.046
outer loop
vertex 138.4 -38.1 0
vertex 137.6 -38.09 4
vertex 129.23 -35.81 -0
endloop
endfacet
facet normal -0.243 -0.969 -0.044
outer loop
vertex 129.23 -35.81 -0
vertex 137.6 -38.09 4
vertex 123.43 -34.54 4
endloop
endfacet
facet normal -0.138 -0.984 0.113
outer loop
vertex 129.23 -35.81 -0
vertex 123.43 -34.54 4
vertex 116.94 -34.09 0
endloop
endfacet
facet normal 0.992 -0.003 -0.129
outer loop
vertex 138.17 29.92 4
vertex 138.01 -29.83 4
vertex 137.65 29.87 0
endloop
endfacet
facet normal 0.995 -0.001 -0.104
outer loop
vertex 137.65 29.87 0
vertex 138.01 -29.83 4
vertex 137.59 -29.93 -0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 141.44 -32.66 4
vertex 138.75 -33.37 4
vertex 140.75 -36.6 4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 140.75 -36.6 4
vertex 138.75 -33.37 4
vertex 138.34 -35.12 4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 140.75 -36.6 4
vertex 138.34 -35.12 4
vertex 137.6 -38.09 4
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 137.6 -38.09 4
vertex 138.34 -35.12 4
vertex 136.54 -35.02 4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 137.6 -38.09 4
vertex 136.54 -35.02 4
vertex 123.43 -34.54 4
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 123.43 -34.54 4
vertex 136.54 -35.02 4
vertex 136.59 -32.78 4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 123.43 -34.54 4
vertex 136.59 -32.78 4
vertex 138.01 -29.83 4
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 138.75 -33.37 4
vertex 141.44 -32.66 4
vertex 136.59 -32.78 4
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 136.59 -32.78 4
vertex 141.44 -32.66 4
vertex 138.01 -29.83 4
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex 43.71 -33.25 4
vertex 50.77 -35.81 4
vertex 41.96 -19.93 4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 43.71 -33.25 4
vertex 43.48 -34.93 4
vertex 50.77 -35.81 4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 50.77 -35.81 4
vertex 43.48 -34.93 4
vertex 42.31 -38.09 4
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 42.31 -38.09 4
vertex 43.48 -34.93 4
vertex 41.82 -35.26 4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 42.31 -38.09 4
vertex 41.82 -35.26 4
vertex 39.05 -36.38 4
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 39.05 -36.38 4
vertex 41.82 -35.26 4
vertex 41.4 -32.96 4
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 39.05 -36.38 4
vertex 41.4 -32.96 4
vertex 38.51 -33.46 4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 38.51 -33.46 4
vertex 41.4 -32.96 4
vertex 41.96 -19.93 4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 41.96 -19.93 4
vertex 41.4 -32.96 4
vertex 43.71 -33.25 4
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 138.75 34.63 4
vertex 141.47 35.25 4
vertex 138.4 38.1 4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 141.47 35.25 4
vertex 138.75 34.63 4
vertex 138.34 32.88 4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 141.47 35.25 4
vertex 138.34 32.88 4
vertex 141.01 31.94 4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 141.01 31.94 4
vertex 138.34 32.88 4
vertex 138.17 29.92 4
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 138.17 29.92 4
vertex 138.34 32.88 4
vertex 136.54 32.98 4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 138.17 29.92 4
vertex 136.54 32.98 4
vertex 129.23 35.81 4
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 129.23 35.81 4
vertex 136.54 32.98 4
vertex 136.59 35.22 4
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 129.23 35.81 4
vertex 136.59 35.22 4
vertex 138.4 38.1 4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 138.4 38.1 4
vertex 136.59 35.22 4
vertex 138.75 34.63 4
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex 43.75 34.63 4
vertex 57.52 34.45 4
vertex 41.61 38.15 4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 43.75 34.63 4
vertex 41.61 38.15 4
vertex 41.72 35.26 4
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 43.75 34.63 4
vertex 43.34 32.88 4
vertex 57.52 34.45 4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 57.52 34.45 4
vertex 43.34 32.88 4
vertex 40.69 25.73 4
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 40.69 25.73 4
vertex 43.34 32.88 4
vertex 41.43 33.05 4
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 40.69 25.73 4
vertex 41.43 33.05 4
vertex 38.4 34.87 4
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 38.4 34.87 4
vertex 41.43 33.05 4
vertex 41.72 35.26 4
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 38.4 34.87 4
vertex 41.72 35.26 4
vertex 41.61 38.15 4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 57.52 34.45 4
vertex 40.69 25.73 4
vertex 42.41 13.44 4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 57.52 34.45 4
vertex 42.41 13.44 4
vertex 123.43 -34.54 4
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex 57.52 34.45 4
vertex 123.43 -34.54 4
vertex 116.94 34.09 4
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 116.94 34.09 4
vertex 123.43 -34.54 4
vertex 138.01 -29.83 4
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 116.94 34.09 4
vertex 138.01 -29.83 4
vertex 138.17 29.92 4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 42.41 13.44 4
vertex 41.96 -19.93 4
vertex 123.43 -34.54 4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 123.43 -34.54 4
vertex 41.96 -19.93 4
vertex 63.06 -34.09 4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 63.06 -34.09 4
vertex 41.96 -19.93 4
vertex 50.77 -35.81 4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 129.23 35.81 4
vertex 116.94 34.09 4
vertex 138.17 29.92 4
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 137.59 -29.93 -0
vertex 116.94 -34.09 0
vertex 137.65 29.87 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 137.65 29.87 0
vertex 116.94 -34.09 0
vertex 123.43 34.54 -0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 137.66 -32.61 -0
vertex 137.59 -29.93 -0
vertex 140.69 -31.32 0
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 137.66 -32.61 -0
vertex 140.69 -31.32 0
vertex 138.9 -33.92 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 138.9 -33.92 0
vertex 140.69 -31.32 0
vertex 141.47 -35.25 0
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 138.9 -33.92 0
vertex 141.47 -35.25 0
vertex 137.82 -35.36 0
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 137.82 -35.36 0
vertex 141.47 -35.25 0
vertex 138.4 -38.1 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 137.82 -35.36 0
vertex 138.4 -38.1 0
vertex 129.23 -35.81 -0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 137.82 -35.36 0
vertex 129.23 -35.81 -0
vertex 135.99 -34.09 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 135.99 -34.09 0
vertex 129.23 -35.81 -0
vertex 137.59 -29.93 -0
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 135.99 -34.09 0
vertex 137.59 -29.93 -0
vertex 137.66 -32.61 -0
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 129.23 -35.81 -0
vertex 116.94 -34.09 0
vertex 137.59 -29.93 -0
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 123.43 34.54 -0
vertex 116.94 -34.09 0
vertex 56.5 34.52 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 56.5 34.52 0
vertex 116.94 -34.09 0
vertex 41.96 19.93 -0
endloop
endfacet
facet normal -0 -0 -1
outer loop
vertex 41.96 19.93 -0
vertex 116.94 -34.09 0
vertex 42.37 -14.37 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 42.37 -14.37 0
vertex 116.94 -34.09 0
vertex 56.57 -34.54 -0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 42.37 -14.37 0
vertex 56.57 -34.54 -0
vertex 40.45 -26.65 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 40.45 -26.65 0
vertex 56.57 -34.54 -0
vertex 43.86 -33.68 0
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 43.86 -33.68 0
vertex 56.57 -34.54 -0
vertex 42.84 -35.42 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 42.84 -35.42 0
vertex 56.57 -34.54 -0
vertex 41.29 -38.1 0
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 42.84 -35.42 0
vertex 41.29 -38.1 0
vertex 41.26 -34.54 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 41.26 -34.54 0
vertex 41.29 -38.1 0
vertex 38.4 -34.64 -0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 41.26 -34.54 0
vertex 38.4 -34.64 -0
vertex 41.9 -32.61 -0
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 41.9 -32.61 -0
vertex 38.4 -34.64 -0
vertex 40.45 -26.65 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 41.9 -32.61 -0
vertex 40.45 -26.65 0
vertex 43.86 -33.68 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 56.5 34.52 0
vertex 41.96 19.93 -0
vertex 42.82 32.64 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 42.82 32.64 0
vertex 41.96 19.93 -0
vertex 41.29 33.35 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 41.29 33.35 0
vertex 41.96 19.93 -0
vertex 38.38 34.75 0
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 41.29 33.35 0
vertex 38.38 34.75 0
vertex 41.54 35.02 -0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 41.54 35.02 -0
vertex 38.38 34.75 0
vertex 41.4 38.09 -0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 41.54 35.02 -0
vertex 41.4 38.09 -0
vertex 43.86 34.73 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 43.86 34.73 0
vertex 41.4 38.09 -0
vertex 56.5 34.52 0
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 43.86 34.73 0
vertex 56.5 34.52 0
vertex 42.82 32.64 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 137.65 29.87 0
vertex 123.43 34.54 -0
vertex 136.09 33.79 0
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 137.39 38.06 -0
vertex 137.81 35.52 -0
vertex 123.43 34.54 -0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 137.81 35.52 -0
vertex 137.39 38.06 -0
vertex 140.44 36.94 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 137.81 35.52 -0
vertex 140.44 36.94 0
vertex 141.48 32.4 -0
endloop
endfacet
facet normal -0 -0 -1
outer loop
vertex 137.81 35.52 -0
vertex 141.48 32.4 -0
vertex 138.75 33.37 -0
endloop
endfacet
facet normal -0 -0 -1
outer loop
vertex 138.75 33.37 -0
vertex 141.48 32.4 -0
vertex 137.34 32.65 0
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 137.34 32.65 0
vertex 141.48 32.4 -0
vertex 137.65 29.87 0
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 123.43 34.54 -0
vertex 137.81 35.52 -0
vertex 136.09 33.79 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 136.09 33.79 0
vertex 137.34 32.65 0
vertex 137.65 29.87 0
endloop
endfacet
facet normal 0.656 -0.741 0.144
outer loop
vertex 137.66 -32.61 -0
vertex 136.59 -32.78 4
vertex 135.99 -34.09 0
endloop
endfacet
facet normal 0.99 -0.022 -0.141
outer loop
vertex 135.99 -34.09 0
vertex 136.59 -32.78 4
vertex 136.54 -35.02 4
endloop
endfacet
facet normal 0.567 0.816 0.112
outer loop
vertex 135.99 -34.09 0
vertex 136.54 -35.02 4
vertex 137.82 -35.36 0
endloop
endfacet
facet normal 0.055 0.996 -0.067
outer loop
vertex 137.82 -35.36 0
vertex 136.54 -35.02 4
vertex 138.34 -35.12 4
endloop
endfacet
facet normal -0.798 0.599 0.068
outer loop
vertex 137.82 -35.36 0
vertex 138.34 -35.12 4
vertex 138.9 -33.92 0
endloop
endfacet
facet normal -0.971 0.228 -0.068
outer loop
vertex 138.9 -33.92 0
vertex 138.34 -35.12 4
vertex 138.75 -33.37 4
endloop
endfacet
facet normal -0.725 -0.686 0.067
outer loop
vertex 138.9 -33.92 0
vertex 138.75 -33.37 4
vertex 137.66 -32.61 -0
endloop
endfacet
facet normal -0.262 -0.959 -0.111
outer loop
vertex 137.66 -32.61 -0
vertex 138.75 -33.37 4
vertex 136.59 -32.78 4
endloop
endfacet
facet normal 0.945 -0.313 0.091
outer loop
vertex 41.9 -32.61 -0
vertex 41.4 -32.96 4
vertex 41.26 -34.54 0
endloop
endfacet
facet normal 0.978 0.179 -0.105
outer loop
vertex 41.26 -34.54 0
vertex 41.4 -32.96 4
vertex 41.82 -35.26 4
endloop
endfacet
facet normal 0.485 0.87 0.089
outer loop
vertex 41.26 -34.54 0
vertex 41.82 -35.26 4
vertex 42.84 -35.42 0
endloop
endfacet
facet normal -0.194 0.977 -0.089
outer loop
vertex 42.84 -35.42 0
vertex 41.82 -35.26 4
vertex 43.48 -34.93 4
endloop
endfacet
facet normal -0.86 0.504 0.076
outer loop
vertex 42.84 -35.42 0
vertex 43.48 -34.93 4
vertex 43.86 -33.68 0
endloop
endfacet
facet normal -0.989 0.135 -0.052
outer loop
vertex 43.86 -33.68 0
vertex 43.48 -34.93 4
vertex 43.71 -33.25 4
endloop
endfacet
facet normal -0.478 -0.875 0.076
outer loop
vertex 43.86 -33.68 0
vertex 43.71 -33.25 4
vertex 41.9 -32.61 -0
endloop
endfacet
facet normal -0.124 -0.987 -0.102
outer loop
vertex 41.9 -32.61 -0
vertex 43.71 -33.25 4
vertex 41.4 -32.96 4
endloop
endfacet
facet normal 0.055 0.996 -0.071
outer loop
vertex 137.34 32.65 0
vertex 136.54 32.98 4
vertex 138.34 32.88 4
endloop
endfacet
facet normal -0.454 0.889 0.062
outer loop
vertex 137.34 32.65 0
vertex 138.34 32.88 4
vertex 138.75 33.37 -0
endloop
endfacet
facet normal -0.971 0.228 -0.072
outer loop
vertex 138.75 33.37 -0
vertex 138.34 32.88 4
vertex 138.75 34.63 4
endloop
endfacet
facet normal -0.909 -0.397 0.125
outer loop
vertex 138.75 33.37 -0
vertex 138.75 34.63 4
vertex 137.81 35.52 -0
endloop
endfacet
facet normal -0.26 -0.954 -0.151
outer loop
vertex 137.81 35.52 -0
vertex 138.75 34.63 4
vertex 136.59 35.22 4
endloop
endfacet
facet normal 0.7 -0.696 0.161
outer loop
vertex 137.81 35.52 -0
vertex 136.59 35.22 4
vertex 136.09 33.79 0
endloop
endfacet
facet normal 0.993 -0.022 -0.116
outer loop
vertex 136.09 33.79 0
vertex 136.59 35.22 4
vertex 136.54 32.98 4
endloop
endfacet
facet normal 0.672 0.737 0.074
outer loop
vertex 136.09 33.79 0
vertex 136.54 32.98 4
vertex 137.34 32.65 0
endloop
endfacet
facet normal -0.296 -0.955 -0.032
outer loop
vertex 43.86 34.73 0
vertex 43.75 34.63 4
vertex 41.72 35.26 4
endloop
endfacet
facet normal -0.124 -0.99 0.065
outer loop
vertex 43.86 34.73 0
vertex 41.72 35.26 4
vertex 41.54 35.02 -0
endloop
endfacet
facet normal 0.988 -0.148 -0.036
outer loop
vertex 41.54 35.02 -0
vertex 41.72 35.26 4
vertex 41.29 33.35 0
endloop
endfacet
facet normal 0.991 -0.13 -0.044
outer loop
vertex 41.29 33.35 0
vertex 41.72 35.26 4
vertex 41.43 33.05 4
endloop
endfacet
facet normal 0.42 0.906 0.053
outer loop
vertex 41.29 33.35 0
vertex 41.43 33.05 4
vertex 42.82 32.64 0
endloop
endfacet
facet normal 0.088 0.994 -0.071
outer loop
vertex 42.82 32.64 0
vertex 41.43 33.05 4
vertex 43.34 32.88 4
endloop
endfacet
facet normal -0.892 0.444 0.089
outer loop
vertex 42.82 32.64 0
vertex 43.34 32.88 4
vertex 43.86 34.73 0
endloop
endfacet
facet normal -0.973 0.228 -0.021
outer loop
vertex 43.86 34.73 0
vertex 43.34 32.88 4
vertex 43.75 34.63 4
endloop
endfacet
facet normal -0.742 0.671 -0.016
outer loop
vertex 38.38 34.75 0
vertex 38.4 34.87 4
vertex 41.4 38.09 -0
endloop
endfacet
facet normal -0.714 0.699 0.027
outer loop
vertex 41.4 38.09 -0
vertex 38.4 34.87 4
vertex 41.61 38.15 4
endloop
endfacet
facet normal -0.984 -0.138 -0.113
outer loop
vertex 41.96 19.93 -0
vertex 42.41 13.44 4
vertex 40.69 25.73 4
endloop
endfacet
facet normal -0.972 -0.235 0.032
outer loop
vertex 41.96 19.93 -0
vertex 40.69 25.73 4
vertex 38.38 34.75 0
endloop
endfacet
facet normal -0.97 -0.243 0.012
outer loop
vertex 38.38 34.75 0
vertex 40.69 25.73 4
vertex 38.4 34.87 4
endloop
endfacet
facet normal -0.996 0.013 -0.083
outer loop
vertex 41.96 -19.93 4
vertex 42.41 13.44 4
vertex 42.37 -14.37 0
endloop
endfacet
facet normal -0.996 -0.012 0.093
outer loop
vertex 42.37 -14.37 0
vertex 42.41 13.44 4
vertex 41.96 19.93 -0
endloop
endfacet
facet normal -0.968 0.248 -0.047
outer loop
vertex 38.4 -34.64 -0
vertex 38.51 -33.46 4
vertex 40.45 -26.65 0
endloop
endfacet
facet normal -0.968 0.247 -0.049
outer loop
vertex 40.45 -26.65 0
vertex 38.51 -33.46 4
vertex 41.96 -19.93 4
endloop
endfacet
facet normal -0.982 0.153 0.113
outer loop
vertex 40.45 -26.65 0
vertex 41.96 -19.93 4
vertex 42.37 -14.37 0
endloop
endfacet
facet normal -0.461 -0.879 0.12
outer loop
vertex 41.29 -38.1 0
vertex 42.31 -38.09 4
vertex 39.05 -36.38 4
endloop
endfacet
facet normal -0.759 -0.634 -0.152
outer loop
vertex 41.29 -38.1 0
vertex 39.05 -36.38 4
vertex 38.4 -34.64 -0
endloop
endfacet
facet normal -0.98 -0.181 0.08
outer loop
vertex 38.4 -34.64 -0
vertex 39.05 -36.38 4
vertex 38.51 -33.46 4
endloop
endfacet
facet normal 0.138 -0.984 -0.113
outer loop
vertex 56.57 -34.54 -0
vertex 63.06 -34.09 4
vertex 50.77 -35.81 4
endloop
endfacet
facet normal 0.227 -0.974 0.02
outer loop
vertex 56.57 -34.54 -0
vertex 50.77 -35.81 4
vertex 41.29 -38.1 0
endloop
endfacet
facet normal 0.26 -0.964 -0.064
outer loop
vertex 41.29 -38.1 0
vertex 50.77 -35.81 4
vertex 42.31 -38.09 4
endloop
endfacet
facet normal -0.007 -0.995 -0.1
outer loop
vertex 123.43 -34.54 4
vertex 63.06 -34.09 4
vertex 116.94 -34.09 0
endloop
endfacet
facet normal 0.007 -0.995 0.1
outer loop
vertex 116.94 -34.09 0
vertex 63.06 -34.09 4
vertex 56.57 -34.54 -0
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 138.8 -34.39 4
vertex 141.53 -33.78 4
vertex 140.93 -36.29 4
endloop
endfacet
facet normal -0 -0 -1
outer loop
vertex 138.8 -34.39 4
vertex 140.93 -36.29 4
vertex 138.16 -35.13 4
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 141.53 -33.78 4
vertex 138.8 -34.39 4
vertex 138.69 -33.35 4
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 141.53 -33.78 4
vertex 138.69 -33.35 4
vertex 139.91 -30.61 4
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 139.91 -30.61 4
vertex 138.69 -33.35 4
vertex 137.07 -32.72 4
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 139.91 -30.61 4
vertex 137.07 -32.72 4
vertex 137.5 -30 4
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 137.5 -30 4
vertex 137.07 -32.72 4
vertex 135.5 -30.54 4
endloop
endfacet
facet normal -0 -0 -1
outer loop
vertex 135.5 -30.54 4
vertex 137.07 -32.72 4
vertex 135.27 -30.68 4
endloop
endfacet
facet normal -0 -0 -1
outer loop
vertex 135.27 -30.68 4
vertex 137.07 -32.72 4
vertex 134.84 -31 4
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 134.84 -31 4
vertex 137.07 -32.72 4
vertex 136.41 -33.22 4
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 134.84 -31 4
vertex 136.41 -33.22 4
vertex 128.83 -35.73 4
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 128.83 -35.73 4
vertex 136.41 -33.22 4
vertex 136.76 -35.23 4
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 128.83 -35.73 4
vertex 136.76 -35.23 4
vertex 138.06 -38.05 4
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 138.06 -38.05 4
vertex 136.76 -35.23 4
vertex 140.93 -36.29 4
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 140.93 -36.29 4
vertex 136.76 -35.23 4
vertex 138.16 -35.13 4
endloop
endfacet
facet normal -0 -0 -1
outer loop
vertex 43.84 -33.78 4
vertex 49.14 -36.23 4
vertex 43.45 -34.98 4
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 43.45 -34.98 4
vertex 49.14 -36.23 4
vertex 42.56 -38.03 4
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 49.14 -36.23 4
vertex 43.84 -33.78 4
vertex 45.5 -31 4
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 45.5 -31 4
vertex 43.84 -33.78 4
vertex 42.65 -32.66 4
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 45.5 -31 4
vertex 42.65 -32.66 4
vertex 40.77 -25.33 4
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 42.65 -32.66 4
vertex 41.78 -32.85 4
vertex 40.77 -25.33 4
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 41.78 -32.85 4
vertex 41.15 -34 4
vertex 40.77 -25.33 4
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 40.77 -25.33 4
vertex 41.15 -34 4
vertex 38.45 -34.69 4
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 38.45 -34.69 4
vertex 41.15 -34 4
vertex 42.49 -35.38 4
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 38.45 -34.69 4
vertex 42.49 -35.38 4
vertex 40.14 -37.32 4
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 40.14 -37.32 4
vertex 42.49 -35.38 4
vertex 42.56 -38.03 4
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 42.56 -38.03 4
vertex 42.49 -35.38 4
vertex 43.45 -34.98 4
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 138.53 33 4
vertex 141.55 34.45 4
vertex 141.21 32.46 4
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 141.55 34.45 4
vertex 138.53 33 4
vertex 138.28 35.14 4
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 141.55 34.45 4
vertex 138.28 35.14 4
vertex 140.65 36.52 4
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 140.65 36.52 4
vertex 138.28 35.14 4
vertex 137.62 35.36 4
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 140.65 36.52 4
vertex 137.62 35.36 4
vertex 138.82 37.88 4
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 138.82 37.88 4
vertex 137.62 35.36 4
vertex 136.14 37.72 4
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 136.14 37.72 4
vertex 137.62 35.36 4
vertex 136.15 34.15 4
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 136.14 37.72 4
vertex 136.15 34.15 4
vertex 134.85 31 4
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 134.85 31 4
vertex 136.15 34.15 4
vertex 136.87 32.82 4
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 134.85 31 4
vertex 136.87 32.82 4
vertex 135.06 30.83 4
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 135.06 30.83 4
vertex 136.87 32.82 4
vertex 135.27 30.68 4
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 135.27 30.68 4
vertex 136.87 32.82 4
vertex 135.5 30.54 4
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 135.5 30.54 4
vertex 136.87 32.82 4
vertex 137.5 30 4
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 137.5 30 4
vertex 136.87 32.82 4
vertex 139.77 30.49 4
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 139.77 30.49 4
vertex 136.87 32.82 4
vertex 138.53 33 4
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 139.77 30.49 4
vertex 138.53 33 4
vertex 141.21 32.46 4
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 43.66 34.72 4
vertex 52.05 35.51 4
vertex 43.46 32.98 4
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 43.46 32.98 4
vertex 52.05 35.51 4
vertex 45.5 31 4
endloop
endfacet
facet normal -0 -0 -1
outer loop
vertex 43.46 32.98 4
vertex 45.5 31 4
vertex 42.28 32.68 4
endloop
endfacet
facet normal -0 -0 -1
outer loop
vertex 42.28 32.68 4
vertex 45.5 31 4
vertex 38.42 33.99 4
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 42.28 32.68 4
vertex 38.42 33.99 4
vertex 41.4 33.27 4
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 41.4 33.27 4
vertex 38.42 33.99 4
vertex 41.25 34.64 4
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 41.25 34.64 4
vertex 38.42 33.99 4
vertex 39.28 36.5 4
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 43.66 34.72 4
vertex 42.65 35.34 4
vertex 52.05 35.51 4
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 52.05 35.51 4
vertex 42.65 35.34 4
vertex 41.92 38.07 4
endloop
endfacet
facet normal -0 -0 -1
outer loop
vertex 41.92 38.07 4
vertex 42.65 35.34 4
vertex 39.28 36.5 4
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 39.28 36.5 4
vertex 42.65 35.34 4
vertex 41.25 34.64 4
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 45.5 31 4
vertex 52.05 35.51 4
vertex 65.84 33.95 4
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 45.5 31 4
vertex 65.84 33.95 4
vertex 134.85 31 4
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 134.85 31 4
vertex 65.84 33.95 4
vertex 121.42 34.41 4
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 134.85 31 4
vertex 121.42 34.41 4
vertex 136.14 37.72 4
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 135.5 30.54 4
vertex 137.5 30 4
vertex 135.5 -30.54 4
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 135.5 -30.54 4
vertex 137.5 30 4
vertex 137.5 -30 4
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 128.83 -35.73 4
vertex 116.52 -34.07 4
vertex 134.84 -31 4
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 134.84 -31 4
vertex 116.52 -34.07 4
vertex 45.5 -31 4
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 45.5 -31 4
vertex 116.52 -34.07 4
vertex 61.29 -34.17 4
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 61.29 -34.17 4
vertex 49.14 -36.23 4
vertex 45.5 -31 4
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 40.77 -25.33 4
vertex 42.42 -13.16 4
vertex 45.5 -31 4
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 42.42 -13.16 4
vertex 42.02 19.29 4
vertex 45.5 -31 4
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 45.5 -31 4
vertex 42.02 19.29 4
vertex 45.5 31 4
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 42.02 19.29 4
vertex 38.42 33.99 4
vertex 45.5 31 4
endloop
endfacet
facet normal -0.134 -0.991 0.009
outer loop
vertex 119.73 -34.23 33.2
vertex 116.52 -34.07 4
vertex 128.83 -35.73 4
endloop
endfacet
facet normal -0.187 -0.982 -0.008
outer loop
vertex 119.73 -34.23 33.2
vertex 128.83 -35.73 4
vertex 132.16 -36.59 33.2
endloop
endfacet
facet normal -0.244 -0.97 0.002
outer loop
vertex 138.06 -38.05 4
vertex 138.25 -38.05 33.2
vertex 128.83 -35.73 4
endloop
endfacet
facet normal 0.683 -0.73 0.019
outer loop
vertex 138.25 -38.05 33.2
vertex 140.93 -36.29 4
vertex 141.7 -34.82 33.2
endloop
endfacet
facet normal 0.973 -0.232 -0.014
outer loop
vertex 141.7 -34.82 33.2
vertex 140.93 -36.29 4
vertex 141.53 -33.78 4
endloop
endfacet
facet normal 0.466 0.885 0.008
outer loop
vertex 140.62 -31.26 33.2
vertex 139.91 -30.61 4
vertex 138.4 -30.09 33.2
endloop
endfacet
facet normal 0.283 0.959 -0.002
outer loop
vertex 138.4 -30.09 33.2
vertex 139.91 -30.61 4
vertex 138.06 -30.04 13.3
endloop
endfacet
facet normal 0.119 0.993 0
outer loop
vertex 138.4 -30.09 33.2
vertex 138.06 -30.04 13.3
vertex 137.77 -30.01 23.47
endloop
endfacet
facet normal 0.1 0.995 0.002
outer loop
vertex 138.4 -30.09 33.2
vertex 137.77 -30.01 23.47
vertex 137.5 -30 33.2
endloop
endfacet
facet normal 0.037 0.999 0
outer loop
vertex 137.5 -30 33.2
vertex 137.77 -30.01 23.47
vertex 137.5 -30 30.2
endloop
endfacet
facet normal 0.022 1 -0.001
outer loop
vertex 137.5 -30 30.2
vertex 137.77 -30.01 23.47
vertex 137.32 -30 23.47
endloop
endfacet
facet normal -0.064 0.998 0.002
outer loop
vertex 137.5 -30 30.2
vertex 137.32 -30 23.47
vertex 136.88 -30.04 30.2
endloop
endfacet
facet normal -0.099 0.995 -0.001
outer loop
vertex 136.88 -30.04 30.2
vertex 137.32 -30 23.47
vertex 136.87 -30.05 14.31
endloop
endfacet
facet normal -0.231 0.973 -0
outer loop
vertex 136.88 -30.04 30.2
vertex 136.87 -30.05 14.31
vertex 136.43 -30.15 23.47
endloop
endfacet
facet normal -0.294 0.956 0.004
outer loop
vertex 136.88 -30.04 30.2
vertex 136.43 -30.15 23.47
vertex 135.71 -30.4 30.2
endloop
endfacet
facet normal -0.31 0.951 0.002
outer loop
vertex 135.71 -30.4 30.2
vertex 136.43 -30.15 23.47
vertex 136 -30.29 23.47
endloop
endfacet
facet normal -0.42 0.907 -0.003
outer loop
vertex 135.71 -30.4 30.2
vertex 136 -30.29 23.47
vertex 135.59 -30.48 23.47
endloop
endfacet
facet normal -0.534 0.845 -0.001
outer loop
vertex 135.71 -30.4 30.2
vertex 135.59 -30.48 23.47
vertex 135.21 -30.72 23.47
endloop
endfacet
facet normal -0.572 0.82 0.004
outer loop
vertex 135.71 -30.4 30.2
vertex 135.21 -30.72 23.47
vertex 134.85 -31 30.2
endloop
endfacet
facet normal -0.614 0.789 0
outer loop
vertex 134.85 -31 30.2
vertex 135.21 -30.72 23.47
vertex 135.21 -30.72 13.73
endloop
endfacet
facet normal -0.607 0.794 0
outer loop
vertex 134.85 -31 30.2
vertex 135.21 -30.72 13.73
vertex 134.84 -31 4
endloop
endfacet
facet normal -0.597 0.802 -0
outer loop
vertex 134.84 -31 4
vertex 135.21 -30.72 13.73
vertex 135.27 -30.68 4
endloop
endfacet
facet normal -0.527 0.85 0
outer loop
vertex 135.27 -30.68 4
vertex 135.21 -30.72 13.73
vertex 135.5 -30.54 13
endloop
endfacet
facet normal -0.52 0.854 0
outer loop
vertex 135.27 -30.68 4
vertex 135.5 -30.54 13
vertex 135.5 -30.54 4
endloop
endfacet
facet normal 0.523 -0.852 -0.003
outer loop
vertex 138.06 -38.05 4
vertex 140.93 -36.29 4
vertex 138.25 -38.05 33.2
endloop
endfacet
facet normal 0.957 0.29 0.005
outer loop
vertex 141.7 -34.82 33.2
vertex 141.53 -33.78 4
vertex 140.62 -31.26 33.2
endloop
endfacet
facet normal 0.89 0.455 -0.012
outer loop
vertex 141.53 -33.78 4
vertex 139.91 -30.61 4
vertex 140.62 -31.26 33.2
endloop
endfacet
facet normal 0.072 0.997 -0.001
outer loop
vertex 137.77 -30.01 23.47
vertex 138.06 -30.04 13.3
vertex 137.5 -30 13
endloop
endfacet
facet normal 0.022 1 0
outer loop
vertex 137.77 -30.01 23.47
vertex 137.5 -30 13
vertex 137.32 -30 23.47
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 137.32 -30 23.47
vertex 137.5 -30 13
vertex 137.32 -30 13.73
endloop
endfacet
facet normal -0.083 0.997 0
outer loop
vertex 137.32 -30 23.47
vertex 137.32 -30 13.73
vertex 137.08 -30.02 13
endloop
endfacet
facet normal -0.048 0.999 -0.012
outer loop
vertex 137.08 -30.02 13
vertex 137.32 -30 13.73
vertex 137.5 -30 13
endloop
endfacet
facet normal 0.245 0.969 -0.011
outer loop
vertex 139.91 -30.61 4
vertex 137.5 -30 4
vertex 138.06 -30.04 13.3
endloop
endfacet
facet normal 0.071 0.997 -0
outer loop
vertex 138.06 -30.04 13.3
vertex 137.5 -30 4
vertex 137.5 -30 13
endloop
endfacet
facet normal -0.168 0.986 -0.004
outer loop
vertex 136.67 -30.09 13
vertex 136.87 -30.05 14.31
vertex 137.08 -30.02 13
endloop
endfacet
facet normal -0.134 0.991 0.001
outer loop
vertex 137.08 -30.02 13
vertex 136.87 -30.05 14.31
vertex 137.32 -30 23.47
endloop
endfacet
facet normal -0.259 0.966 -0.006
outer loop
vertex 136.26 -30.2 13
vertex 136.43 -30.15 13.73
vertex 136.67 -30.09 13
endloop
endfacet
facet normal -0.243 0.97 0
outer loop
vertex 136.67 -30.09 13
vertex 136.43 -30.15 13.73
vertex 136.43 -30.15 23.47
endloop
endfacet
facet normal -0.202 0.979 0.001
outer loop
vertex 136.67 -30.09 13
vertex 136.43 -30.15 23.47
vertex 136.87 -30.05 14.31
endloop
endfacet
facet normal -0.359 0.933 -0.013
outer loop
vertex 135.87 -30.35 13
vertex 136 -30.29 13.73
vertex 136.26 -30.2 13
endloop
endfacet
facet normal -0.327 0.945 0
outer loop
vertex 136.26 -30.2 13
vertex 136 -30.29 13.73
vertex 136 -30.29 23.47
endloop
endfacet
facet normal -0.31 0.951 0
outer loop
vertex 136.26 -30.2 13
vertex 136 -30.29 23.47
vertex 136.43 -30.15 23.47
endloop
endfacet
facet normal -0.457 0.889 -0.017
outer loop
vertex 135.5 -30.54 13
vertex 135.59 -30.48 13.73
vertex 135.87 -30.35 13
endloop
endfacet
facet normal -0.421 0.907 0
outer loop
vertex 135.87 -30.35 13
vertex 135.59 -30.48 13.73
vertex 135.59 -30.48 23.47
endloop
endfacet
facet normal -0.42 0.907 0
outer loop
vertex 135.87 -30.35 13
vertex 135.59 -30.48 23.47
vertex 136 -30.29 23.47
endloop
endfacet
facet normal -0.233 -0.972 -0.002
outer loop
vertex 138.25 -38.05 33.2
vertex 132.16 -36.59 33.2
vertex 128.83 -35.73 4
endloop
endfacet
facet normal -0.282 0.959 0
outer loop
vertex 136.26 -30.2 13
vertex 136.43 -30.15 23.47
vertex 136.43 -30.15 13.73
endloop
endfacet
facet normal -0.419 0.908 0
outer loop
vertex 135.87 -30.35 13
vertex 136 -30.29 23.47
vertex 136 -30.29 13.73
endloop
endfacet
facet normal -0.534 0.845 -0
outer loop
vertex 135.21 -30.72 23.47
vertex 135.59 -30.48 23.47
vertex 135.5 -30.54 13
endloop
endfacet
facet normal -0.555 0.832 0
outer loop
vertex 135.5 -30.54 13
vertex 135.59 -30.48 23.47
vertex 135.59 -30.48 13.73
endloop
endfacet
facet normal -0.527 0.85 0
outer loop
vertex 135.21 -30.72 13.73
vertex 135.21 -30.72 23.47
vertex 135.5 -30.54 13
endloop
endfacet
facet normal 1 0 -0
outer loop
vertex 137.5 -30 4
vertex 137.5 30 4
vertex 137.5 -30 13
endloop
endfacet
facet normal 1 -0 0
outer loop
vertex 137.5 -30 13
vertex 137.5 30 4
vertex 137.5 30 13
endloop
endfacet
facet normal 0.068 -0.998 0
outer loop
vertex 137.5 30 13
vertex 137.5 30 4
vertex 138.23 30.05 18.22
endloop
endfacet
facet normal 0.211 -0.977 -0.007
outer loop
vertex 138.23 30.05 18.22
vertex 137.5 30 4
vertex 139.77 30.49 4
endloop
endfacet
facet normal 0.319 -0.948 0.005
outer loop
vertex 138.23 30.05 18.22
vertex 139.77 30.49 4
vertex 139.71 30.63 33.2
endloop
endfacet
facet normal 0.764 -0.646 0.005
outer loop
vertex 139.71 30.63 33.2
vertex 139.77 30.49 4
vertex 141.63 32.9 33.2
endloop
endfacet
facet normal 0.596 0.803 -0.006
outer loop
vertex 140.65 36.52 4
vertex 138.82 37.88 4
vertex 140.25 37.05 33.2
endloop
endfacet
facet normal -0.06 0.998 -0.008
outer loop
vertex 137.48 38.04 33.2
vertex 138.82 37.88 4
vertex 136.14 37.72 4
endloop
endfacet
facet normal -0.259 0.966 0.001
outer loop
vertex 137.48 38.04 33.2
vertex 136.14 37.72 4
vertex 131.86 36.53 33.2
endloop
endfacet
facet normal 0.337 0.942 0.01
outer loop
vertex 138.82 37.88 4
vertex 137.48 38.04 33.2
vertex 140.25 37.05 33.2
endloop
endfacet
facet normal 0.917 0.399 0.005
outer loop
vertex 140.65 36.52 4
vertex 140.25 37.05 33.2
vertex 141.55 34.45 4
endloop
endfacet
facet normal 0.949 0.316 0.014
outer loop
vertex 141.55 34.45 4
vertex 140.25 37.05 33.2
vertex 141.63 32.9 33.2
endloop
endfacet
facet normal 0.986 -0.168 -0.012
outer loop
vertex 141.55 34.45 4
vertex 141.63 32.9 33.2
vertex 141.21 32.46 4
endloop
endfacet
facet normal 0.32 -0.947 0.005
outer loop
vertex 139.71 30.63 33.2
vertex 137.61 29.92 33.2
vertex 138.23 30.05 18.22
endloop
endfacet
facet normal -0.225 -0.974 -0.018
outer loop
vertex 138.23 30.05 18.22
vertex 137.61 29.92 33.2
vertex 137.5 30 30.2
endloop
endfacet
facet normal 0.048 -0.999 -0.001
outer loop
vertex 138.23 30.05 18.22
vertex 137.5 30 30.2
vertex 137.32 30 23.47
endloop
endfacet
facet normal -0.064 -0.998 0.002
outer loop
vertex 137.32 30 23.47
vertex 137.5 30 30.2
vertex 136.88 30.04 30.2
endloop
endfacet
facet normal -0.099 -0.995 -0.001
outer loop
vertex 137.32 30 23.47
vertex 136.88 30.04 30.2
vertex 136.87 30.05 14.31
endloop
endfacet
facet normal -0.231 -0.973 -0
outer loop
vertex 136.87 30.05 14.31
vertex 136.88 30.04 30.2
vertex 136.43 30.15 23.47
endloop
endfacet
facet normal -0.282 -0.959 0.003
outer loop
vertex 136.43 30.15 23.47
vertex 136.88 30.04 30.2
vertex 135.86 30.34 30.2
endloop
endfacet
facet normal -0.31 -0.951 0.001
outer loop
vertex 136.43 30.15 23.47
vertex 135.86 30.34 30.2
vertex 136 30.29 23.47
endloop
endfacet
facet normal -0.42 -0.907 -0.002
outer loop
vertex 136 30.29 23.47
vertex 135.86 30.34 30.2
vertex 135.59 30.48 23.47
endloop
endfacet
facet normal -0.534 -0.845 0.004
outer loop
vertex 135.59 30.48 23.47
vertex 135.86 30.34 30.2
vertex 135.21 30.72 23.47
endloop
endfacet
facet normal -0.537 -0.843 0.004
outer loop
vertex 135.21 30.72 23.47
vertex 135.86 30.34 30.2
vertex 134.84 30.99 30.2
endloop
endfacet
facet normal -0.596 -0.803 -0.001
outer loop
vertex 135.21 30.72 23.47
vertex 134.84 30.99 30.2
vertex 134.85 31 4
endloop
endfacet
facet normal -0.614 -0.789 0
outer loop
vertex 135.21 30.72 23.47
vertex 134.85 31 4
vertex 135.21 30.72 13.73
endloop
endfacet
facet normal -0.629 -0.777 0.001
outer loop
vertex 135.21 30.72 13.73
vertex 134.85 31 4
vertex 135.06 30.83 4
endloop
endfacet
facet normal -0.581 -0.814 -0
outer loop
vertex 135.21 30.72 13.73
vertex 135.06 30.83 4
vertex 135.27 30.68 4
endloop
endfacet
facet normal -0.52 -0.854 0
outer loop
vertex 135.5 30.54 4
vertex 135.5 30.54 13
vertex 135.27 30.68 4
endloop
endfacet
facet normal -0.527 -0.85 0
outer loop
vertex 135.27 30.68 4
vertex 135.5 30.54 13
vertex 135.21 30.72 13.73
endloop
endfacet
facet normal -0.457 -0.889 -0.017
outer loop
vertex 135.87 30.35 13
vertex 135.59 30.48 13.73
vertex 135.5 30.54 13
endloop
endfacet
facet normal -0.555 -0.832 0
outer loop
vertex 135.5 30.54 13
vertex 135.59 30.48 13.73
vertex 135.59 30.48 23.47
endloop
endfacet
facet normal -0.534 -0.845 -0
outer loop
vertex 135.5 30.54 13
vertex 135.59 30.48 23.47
vertex 135.21 30.72 23.47
endloop
endfacet
facet normal -0.359 -0.933 -0.013
outer loop
vertex 136.26 30.2 13
vertex 136 30.29 13.73
vertex 135.87 30.35 13
endloop
endfacet
facet normal -0.419 -0.908 0
outer loop
vertex 135.87 30.35 13
vertex 136 30.29 13.73
vertex 136 30.29 23.47
endloop
endfacet
facet normal -0.42 -0.907 0
outer loop
vertex 135.87 30.35 13
vertex 136 30.29 23.47
vertex 135.59 30.48 23.47
endloop
endfacet
facet normal -0.259 -0.966 -0.006
outer loop
vertex 136.67 30.09 13
vertex 136.43 30.15 13.73
vertex 136.26 30.2 13
endloop
endfacet
facet normal -0.282 -0.959 0
outer loop
vertex 136.26 30.2 13
vertex 136.43 30.15 13.73
vertex 136.43 30.15 23.47
endloop
endfacet
facet normal -0.31 -0.951 0
outer loop
vertex 136.26 30.2 13
vertex 136.43 30.15 23.47
vertex 136 30.29 23.47
endloop
endfacet
facet normal -0.168 -0.986 -0.004
outer loop
vertex 137.08 30.02 13
vertex 136.87 30.05 14.31
vertex 136.67 30.09 13
endloop
endfacet
facet normal -0.202 -0.979 0.001
outer loop
vertex 136.67 30.09 13
vertex 136.87 30.05 14.31
vertex 136.43 30.15 23.47
endloop
endfacet
facet normal -0.048 -0.999 -0.012
outer loop
vertex 137.5 30 13
vertex 137.32 30 13.73
vertex 137.08 30.02 13
endloop
endfacet
facet normal -0.083 -0.997 0
outer loop
vertex 137.08 30.02 13
vertex 137.32 30 13.73
vertex 137.32 30 23.47
endloop
endfacet
facet normal -0.134 -0.991 0.001
outer loop
vertex 137.08 30.02 13
vertex 137.32 30 23.47
vertex 136.87 30.05 14.31
endloop
endfacet
facet normal 0.061 -0.998 0.001
outer loop
vertex 137.5 30 13
vertex 138.23 30.05 18.22
vertex 137.32 30 23.47
endloop
endfacet
facet normal -0 -1 -0
outer loop
vertex 137.5 30 13
vertex 137.32 30 23.47
vertex 137.32 30 13.73
endloop
endfacet
facet normal 0.807 -0.59 -0.003
outer loop
vertex 141.63 32.9 33.2
vertex 139.77 30.49 4
vertex 141.21 32.46 4
endloop
endfacet
facet normal -0.243 -0.97 -0
outer loop
vertex 136.43 30.15 23.47
vertex 136.43 30.15 13.73
vertex 136.67 30.09 13
endloop
endfacet
facet normal -0.327 -0.945 -0
outer loop
vertex 136 30.29 23.47
vertex 136 30.29 13.73
vertex 136.26 30.2 13
endloop
endfacet
facet normal -0.421 -0.907 -0
outer loop
vertex 135.59 30.48 23.47
vertex 135.59 30.48 13.73
vertex 135.87 30.35 13
endloop
endfacet
facet normal -0.527 -0.85 -0
outer loop
vertex 135.21 30.72 23.47
vertex 135.21 30.72 13.73
vertex 135.5 30.54 13
endloop
endfacet
facet normal -0.219 0.976 0.008
outer loop
vertex 131.86 36.53 33.2
vertex 136.14 37.72 4
vertex 121.42 34.41 4
endloop
endfacet
facet normal -0.183 0.983 -0.006
outer loop
vertex 131.86 36.53 33.2
vertex 121.42 34.41 4
vertex 119.43 34.21 33.2
endloop
endfacet
facet normal -0.008 1 0.006
outer loop
vertex 119.43 34.21 33.2
vertex 121.42 34.41 4
vertex 65.84 33.95 4
endloop
endfacet
facet normal -0.001 1 -0.007
outer loop
vertex 119.43 34.21 33.2
vertex 65.84 33.95 4
vertex 61.93 34.15 33.2
endloop
endfacet
facet normal 0.112 0.994 0.008
outer loop
vertex 61.93 34.15 33.2
vertex 65.84 33.95 4
vertex 52.05 35.51 4
endloop
endfacet
facet normal 0.156 0.988 -0.007
outer loop
vertex 61.93 34.15 33.2
vertex 52.05 35.51 4
vertex 49.75 36.07 33.2
endloop
endfacet
facet normal 1 0 -0
outer loop
vertex 45.5 -31 4
vertex 45.5 31 4
vertex 45.5 -31 30.2
endloop
endfacet
facet normal 1 -0 0
outer loop
vertex 45.5 -31 30.2
vertex 45.5 31 4
vertex 45.5 31 30.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 111.5 -34 11
vertex 111.5 -31 11
vertex 61.47 -34.17 11
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 61.47 -34.17 11
vertex 111.5 -31 11
vertex 53.5 -31 11
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 61.47 -34.17 11
vertex 53.5 -31 11
vertex 53.5 -35.35 11
endloop
endfacet
facet normal 1 0 -0
outer loop
vertex 53.5 -31 11
vertex 53.5 -31 20.2
vertex 53.5 -35.35 11
endloop
endfacet
facet normal 1 0 -0
outer loop
vertex 53.5 -35.35 11
vertex 53.5 -31 20.2
vertex 53.5 -35.35 20.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 53.5 -35.35 20.2
vertex 53.5 -31 20.2
vertex 61.47 -34.17 20.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 61.47 -34.17 20.2
vertex 53.5 -31 20.2
vertex 111.5 -31 20.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 61.47 -34.17 20.2
vertex 111.5 -31 20.2
vertex 111.5 -34 20.2
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 111.5 -34 11
vertex 111.5 -34 20.2
vertex 111.5 -31 11
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 111.5 -31 11
vertex 111.5 -34 20.2
vertex 111.5 -31 20.2
endloop
endfacet
facet normal 1 0 -0
outer loop
vertex 53.5 -8 30.2
vertex 53.5 31 30.2
vertex 53.5 -8 33.2
endloop
endfacet
facet normal 1 -0 0
outer loop
vertex 53.5 -8 33.2
vertex 53.5 31 30.2
vertex 53.5 31 33.2
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 106.95 31 30.2
vertex 106.95 -8 30.2
vertex 106.95 31 33.2
endloop
endfacet
facet normal -1 -0 0
outer loop
vertex 106.95 31 33.2
vertex 106.95 -8 30.2
vertex 106.95 -8 33.2
endloop
endfacet
facet normal 0 1 -0
outer loop
vertex 106.95 -8 30.2
vertex 53.5 -8 30.2
vertex 106.95 -8 33.2
endloop
endfacet
facet normal 0 1 -0
outer loop
vertex 106.95 -8 33.2
vertex 53.5 -8 30.2
vertex 53.5 -8 33.2
endloop
endfacet
facet normal -0 1 0
outer loop
vertex 45.5 -31 30.2
vertex 134.85 -31 30.2
vertex 111.5 -31 20.2
endloop
endfacet
facet normal -0 1 0
outer loop
vertex 111.5 -31 20.2
vertex 134.85 -31 30.2
vertex 134.84 -31 4
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 111.5 -31 20.2
vertex 134.84 -31 4
vertex 111.5 -31 11
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 111.5 -31 11
vertex 134.84 -31 4
vertex 45.5 -31 4
endloop
endfacet
facet normal 0 1 -0
outer loop
vertex 111.5 -31 11
vertex 45.5 -31 4
vertex 53.5 -31 11
endloop
endfacet
facet normal 0 1 -0
outer loop
vertex 53.5 -31 11
vertex 45.5 -31 4
vertex 53.5 -31 20.2
endloop
endfacet
facet normal 0 1 -0
outer loop
vertex 53.5 -31 20.2
vertex 45.5 -31 4
vertex 45.5 -31 30.2
endloop
endfacet
facet normal -0 1 -0
outer loop
vertex 53.5 -31 20.2
vertex 45.5 -31 30.2
vertex 111.5 -31 20.2
endloop
endfacet
facet normal -1 0 -0
outer loop
vertex 135.5 -30.54 13
vertex 135.5 30.54 13
vertex 135.5 -30.54 4
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 135.5 -30.54 4
vertex 135.5 30.54 13
vertex 135.5 30.54 4
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 135.5 30.54 13
vertex 135.5 -30.54 13
vertex 135.87 30.35 13
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 135.87 30.35 13
vertex 135.5 -30.54 13
vertex 135.87 -30.35 13
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 135.87 30.35 13
vertex 135.87 -30.35 13
vertex 136.26 30.2 13
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 136.26 30.2 13
vertex 135.87 -30.35 13
vertex 136.26 -30.2 13
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 136.26 30.2 13
vertex 136.26 -30.2 13
vertex 136.67 30.09 13
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 136.67 30.09 13
vertex 136.26 -30.2 13
vertex 136.67 -30.09 13
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 136.67 30.09 13
vertex 136.67 -30.09 13
vertex 137.08 30.02 13
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 137.08 30.02 13
vertex 136.67 -30.09 13
vertex 137.08 -30.02 13
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 137.08 30.02 13
vertex 137.08 -30.02 13
vertex 137.5 30 13
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 137.5 30 13
vertex 137.08 -30.02 13
vertex 137.5 -30 13
endloop
endfacet
facet normal -0 -0 -1
outer loop
vertex 137.5 30 30.2
vertex 137.5 -30 30.2
vertex 106.95 -8 30.2
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 106.95 -8 30.2
vertex 137.5 -30 30.2
vertex 136.88 -30.04 30.2
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 136.88 -30.04 30.2
vertex 135.71 -30.4 30.2
vertex 106.95 -8 30.2
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 106.95 -8 30.2
vertex 135.71 -30.4 30.2
vertex 134.85 -31 30.2
endloop
endfacet
facet normal -0 -0 -1
outer loop
vertex 106.95 -8 30.2
vertex 134.85 -31 30.2
vertex 45.5 -31 30.2
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 106.95 -8 30.2
vertex 45.5 -31 30.2
vertex 53.5 -8 30.2
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 53.5 -8 30.2
vertex 45.5 -31 30.2
vertex 45.5 31 30.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 53.5 -8 30.2
vertex 45.5 31 30.2
vertex 53.5 31 30.2
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 106.95 31 30.2
vertex 135.86 30.34 30.2
vertex 106.95 -8 30.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 106.95 -8 30.2
vertex 135.86 30.34 30.2
vertex 136.88 30.04 30.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 106.95 31 30.2
vertex 134.84 30.99 30.2
vertex 135.86 30.34 30.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 106.95 -8 30.2
vertex 136.88 30.04 30.2
vertex 137.5 30 30.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 43.93 33.79 33.2
vertex 49.75 36.07 33.2
vertex 43.2 35.14 33.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 43.2 35.14 33.2
vertex 49.75 36.07 33.2
vertex 42.25 38.05 33.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 43.93 33.79 33.2
vertex 43.34 32.88 33.2
vertex 49.75 36.07 33.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 49.75 36.07 33.2
vertex 43.34 32.88 33.2
vertex 53.5 31 33.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 49.75 36.07 33.2
vertex 53.5 31 33.2
vertex 61.93 34.15 33.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 61.93 34.15 33.2
vertex 53.5 31 33.2
vertex 106.95 31 33.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 61.93 34.15 33.2
vertex 106.95 31 33.2
vertex 119.43 34.21 33.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 119.43 34.21 33.2
vertex 106.95 31 33.2
vertex 137.61 29.92 33.2
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex 119.43 34.21 33.2
vertex 137.61 29.92 33.2
vertex 131.86 36.53 33.2
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex 131.86 36.53 33.2
vertex 137.61 29.92 33.2
vertex 136.47 33.09 33.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 53.5 31 33.2
vertex 43.34 32.88 33.2
vertex 40.77 25.33 33.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 40.77 25.33 33.2
vertex 43.34 32.88 33.2
vertex 41.46 33.09 33.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 40.77 25.33 33.2
vertex 41.46 33.09 33.2
vertex 38.46 34.25 33.2
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex 38.46 34.25 33.2
vertex 41.46 33.09 33.2
vertex 41.15 33.86 33.2
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex 38.46 34.25 33.2
vertex 41.15 33.86 33.2
vertex 39.84 37.16 33.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 39.84 37.16 33.2
vertex 41.15 33.86 33.2
vertex 41.91 35.19 33.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 39.84 37.16 33.2
vertex 41.91 35.19 33.2
vertex 42.25 38.05 33.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 42.25 38.05 33.2
vertex 41.91 35.19 33.2
vertex 43.2 35.14 33.2
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex 138.82 33.77 33.2
vertex 141.63 32.9 33.2
vertex 138.03 35.35 33.2
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex 138.03 35.35 33.2
vertex 141.63 32.9 33.2
vertex 140.25 37.05 33.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 141.63 32.9 33.2
vertex 138.82 33.77 33.2
vertex 137.7 32.65 33.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 141.63 32.9 33.2
vertex 137.7 32.65 33.2
vertex 139.71 30.63 33.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 139.71 30.63 33.2
vertex 137.7 32.65 33.2
vertex 137.61 29.92 33.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 137.61 29.92 33.2
vertex 137.7 32.65 33.2
vertex 136.47 33.09 33.2
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex 131.86 36.53 33.2
vertex 136.47 33.09 33.2
vertex 136.37 34.78 33.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 131.86 36.53 33.2
vertex 136.37 34.78 33.2
vertex 138.03 35.35 33.2
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex 131.86 36.53 33.2
vertex 138.03 35.35 33.2
vertex 137.48 38.04 33.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 137.48 38.04 33.2
vertex 138.03 35.35 33.2
vertex 140.25 37.05 33.2
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex 43.52 -33.1 33.2
vertex 52.98 -35.36 33.2
vertex 40.18 -27.67 33.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 43.52 -33.1 33.2
vertex 43.49 -34.9 33.2
vertex 52.98 -35.36 33.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 52.98 -35.36 33.2
vertex 43.49 -34.9 33.2
vertex 42.42 -38.09 33.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 43.49 -34.9 33.2
vertex 42.25 -35.33 33.2
vertex 42.42 -38.09 33.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 42.42 -38.09 33.2
vertex 42.25 -35.33 33.2
vertex 41.42 -34.81 33.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 42.42 -38.09 33.2
vertex 41.42 -34.81 33.2
vertex 39.73 -37.03 33.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 39.73 -37.03 33.2
vertex 41.42 -34.81 33.2
vertex 38.45 -34.03 33.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 38.45 -34.03 33.2
vertex 41.42 -34.81 33.2
vertex 41.53 -33.06 33.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 38.45 -34.03 33.2
vertex 41.53 -33.06 33.2
vertex 40.18 -27.67 33.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 40.18 -27.67 33.2
vertex 41.53 -33.06 33.2
vertex 43.52 -33.1 33.2
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex 138.73 -34.65 33.2
vertex 141.7 -34.82 33.2
vertex 138.37 -32.97 33.2
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex 138.37 -32.97 33.2
vertex 141.7 -34.82 33.2
vertex 140.62 -31.26 33.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 141.7 -34.82 33.2
vertex 138.73 -34.65 33.2
vertex 138.25 -38.05 33.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 138.25 -38.05 33.2
vertex 138.73 -34.65 33.2
vertex 137.42 -35.35 33.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 138.25 -38.05 33.2
vertex 137.42 -35.35 33.2
vertex 132.16 -36.59 33.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 132.16 -36.59 33.2
vertex 137.42 -35.35 33.2
vertex 136.19 -34.38 33.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 132.16 -36.59 33.2
vertex 136.19 -34.38 33.2
vertex 136.28 -33.51 33.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 132.16 -36.59 33.2
vertex 136.28 -33.51 33.2
vertex 137.5 -30 33.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 137.5 -30 33.2
vertex 136.28 -33.51 33.2
vertex 137.4 -32.64 33.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 137.4 -32.64 33.2
vertex 138.4 -30.09 33.2
vertex 137.5 -30 33.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 137.4 -32.64 33.2
vertex 140.62 -31.26 33.2
vertex 138.4 -30.09 33.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 140.62 -31.26 33.2
vertex 137.4 -32.64 33.2
vertex 138.37 -32.97 33.2
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex 64.03 -34.06 33.2
vertex 119.73 -34.23 33.2
vertex 106.95 -8 33.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 106.95 -8 33.2
vertex 119.73 -34.23 33.2
vertex 137.5 -30 33.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 137.5 -30 33.2
vertex 119.73 -34.23 33.2
vertex 132.16 -36.59 33.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 137.5 -30 33.2
vertex 137.61 29.92 33.2
vertex 106.95 -8 33.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 106.95 -8 33.2
vertex 137.61 29.92 33.2
vertex 106.95 31 33.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 40.77 25.33 33.2
vertex 42.42 13.16 33.2
vertex 53.5 31 33.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 53.5 31 33.2
vertex 42.42 13.16 33.2
vertex 53.5 -8 33.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 53.5 -8 33.2
vertex 42.42 13.16 33.2
vertex 42.3 -15.51 33.2
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex 42.3 -15.51 33.2
vertex 64.03 -34.06 33.2
vertex 53.5 -8 33.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 64.03 -34.06 33.2
vertex 42.3 -15.51 33.2
vertex 52.98 -35.36 33.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 52.98 -35.36 33.2
vertex 42.3 -15.51 33.2
vertex 40.18 -27.67 33.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 53.5 -8 33.2
vertex 64.03 -34.06 33.2
vertex 106.95 -8 33.2
endloop
endfacet
facet normal 0.003 -1 -0
outer loop
vertex 61.47 -34.17 11
vertex 61.29 -34.17 4
vertex 111.5 -34 11
endloop
endfacet
facet normal 0.002 -1 0.011
outer loop
vertex 111.5 -34 11
vertex 61.29 -34.17 4
vertex 116.52 -34.07 4
endloop
endfacet
facet normal -0.014 -1 0
outer loop
vertex 111.5 -34 11
vertex 116.52 -34.07 4
vertex 111.5 -34 20.2
endloop
endfacet
facet normal -0.023 -1 -0.003
outer loop
vertex 111.5 -34 20.2
vertex 116.52 -34.07 4
vertex 119.73 -34.23 33.2
endloop
endfacet
facet normal -0.003 -1 -0.016
outer loop
vertex 111.5 -34 20.2
vertex 119.73 -34.23 33.2
vertex 64.03 -34.06 33.2
endloop
endfacet
facet normal 0.003 -1 0.008
outer loop
vertex 64.03 -34.06 33.2
vertex 61.47 -34.17 20.2
vertex 111.5 -34 20.2
endloop
endfacet
facet normal -1 -0.012 0.011
outer loop
vertex 42.02 19.29 4
vertex 42.42 -13.16 4
vertex 42.42 13.16 33.2
endloop
endfacet
facet normal -1 0.004 -0.004
outer loop
vertex 42.42 13.16 33.2
vertex 42.42 -13.16 4
vertex 42.3 -15.51 33.2
endloop
endfacet
facet normal 0.25 -0.968 -0.004
outer loop
vertex 42.42 -38.09 33.2
vertex 49.14 -36.23 4
vertex 52.98 -35.36 33.2
endloop
endfacet
facet normal 0.175 -0.984 0.006
outer loop
vertex 52.98 -35.36 33.2
vertex 49.14 -36.23 4
vertex 53.5 -35.35 20.2
endloop
endfacet
facet normal 0.146 -0.989 0.005
outer loop
vertex 52.98 -35.36 33.2
vertex 53.5 -35.35 20.2
vertex 61.47 -34.17 20.2
endloop
endfacet
facet normal 0.117 -0.993 -0.015
outer loop
vertex 52.98 -35.36 33.2
vertex 61.47 -34.17 20.2
vertex 64.03 -34.06 33.2
endloop
endfacet
facet normal 0.198 -0.98 0
outer loop
vertex 53.5 -35.35 20.2
vertex 49.14 -36.23 4
vertex 53.5 -35.35 11
endloop
endfacet
facet normal 0.167 -0.986 0.02
outer loop
vertex 53.5 -35.35 11
vertex 49.14 -36.23 4
vertex 61.29 -34.17 4
endloop
endfacet
facet normal 0.146 -0.989 -0.004
outer loop
vertex 53.5 -35.35 11
vertex 61.29 -34.17 4
vertex 61.47 -34.17 11
endloop
endfacet
facet normal 0.245 0.97 -0.002
outer loop
vertex 52.05 35.51 4
vertex 41.92 38.07 4
vertex 42.25 38.05 33.2
endloop
endfacet
facet normal -0.904 0.428 0.008
outer loop
vertex 39.84 37.16 33.2
vertex 39.28 36.5 4
vertex 38.46 34.25 33.2
endloop
endfacet
facet normal -0.968 -0.251 0.004
outer loop
vertex 40.77 25.33 33.2
vertex 38.46 34.25 33.2
vertex 38.42 33.99 4
endloop
endfacet
facet normal -0.511 0.859 -0.01
outer loop
vertex 41.92 38.07 4
vertex 39.28 36.5 4
vertex 39.84 37.16 33.2
endloop
endfacet
facet normal -0.346 0.938 0.005
outer loop
vertex 41.92 38.07 4
vertex 39.84 37.16 33.2
vertex 42.25 38.05 33.2
endloop
endfacet
facet normal 0.255 0.967 0.002
outer loop
vertex 42.25 38.05 33.2
vertex 49.75 36.07 33.2
vertex 52.05 35.51 4
endloop
endfacet
facet normal -0.946 0.324 -0.002
outer loop
vertex 38.42 33.99 4
vertex 38.46 34.25 33.2
vertex 39.28 36.5 4
endloop
endfacet
facet normal -0.971 -0.238 0.008
outer loop
vertex 40.77 25.33 33.2
vertex 38.42 33.99 4
vertex 42.02 19.29 4
endloop
endfacet
facet normal -0.991 -0.134 -0.015
outer loop
vertex 40.77 25.33 33.2
vertex 42.02 19.29 4
vertex 42.42 13.16 33.2
endloop
endfacet
facet normal -0.971 0.241 -0.005
outer loop
vertex 40.77 -25.33 4
vertex 38.45 -34.69 4
vertex 38.45 -34.03 33.2
endloop
endfacet
facet normal -0.92 -0.392 0.009
outer loop
vertex 38.45 -34.03 33.2
vertex 38.45 -34.69 4
vertex 39.73 -37.03 33.2
endloop
endfacet
facet normal -0.282 -0.96 -0.003
outer loop
vertex 42.56 -38.03 4
vertex 42.42 -38.09 33.2
vertex 40.14 -37.32 4
endloop
endfacet
facet normal -0.367 -0.93 0.004
outer loop
vertex 40.14 -37.32 4
vertex 42.42 -38.09 33.2
vertex 39.73 -37.03 33.2
endloop
endfacet
facet normal -0.841 -0.541 -0.006
outer loop
vertex 40.14 -37.32 4
vertex 39.73 -37.03 33.2
vertex 38.45 -34.69 4
endloop
endfacet
facet normal 0.264 -0.965 -0.001
outer loop
vertex 42.56 -38.03 4
vertex 49.14 -36.23 4
vertex 42.42 -38.09 33.2
endloop
endfacet
facet normal -0.965 0.262 0.002
outer loop
vertex 38.45 -34.03 33.2
vertex 40.18 -27.67 33.2
vertex 40.77 -25.33 4
endloop
endfacet
facet normal -0.991 0.134 0.007
outer loop
vertex 42.3 -15.51 33.2
vertex 42.42 -13.16 4
vertex 40.77 -25.33 4
endloop
endfacet
facet normal -0.985 0.172 -0.006
outer loop
vertex 42.3 -15.51 33.2
vertex 40.77 -25.33 4
vertex 40.18 -27.67 33.2
endloop
endfacet
facet normal -0.993 0.114 0.014
outer loop
vertex 43.46 32.98 4
vertex 43.77 34.11 16.47
vertex 43.66 34.72 4
endloop
endfacet
facet normal -0.523 -0.852 -0.004
outer loop
vertex 42.65 35.34 4
vertex 43.66 34.72 4
vertex 42.65 35.27 20.73
endloop
endfacet
facet normal 0.447 -0.894 0.008
outer loop
vertex 42.65 35.34 4
vertex 41.93 35.16 25.29
vertex 41.25 34.64 4
endloop
endfacet
facet normal 0.902 -0.433 -0.008
outer loop
vertex 41.25 34.64 4
vertex 41.46 34.75 20.73
vertex 41.15 33.86 33.2
endloop
endfacet
facet normal 0.994 0.109 0.006
outer loop
vertex 41.25 34.64 4
vertex 41.15 33.86 33.2
vertex 41.4 33.27 4
endloop
endfacet
facet normal 0.803 0.597 -0.005
outer loop
vertex 41.4 33.27 4
vertex 41.15 33.86 33.2
vertex 41.69 33.02 20.12
endloop
endfacet
facet normal 0.557 0.831 0.003
outer loop
vertex 41.4 33.27 4
vertex 41.69 33.02 20.12
vertex 42.28 32.68 4
endloop
endfacet
facet normal 0.415 0.91 -0.004
outer loop
vertex 42.28 32.68 4
vertex 41.69 33.02 20.12
vertex 42.42 32.71 25.29
endloop
endfacet
facet normal -0.246 0.969 0.002
outer loop
vertex 43.46 32.98 4
vertex 42.28 32.68 4
vertex 43.1 32.85 22.25
endloop
endfacet
facet normal -0.697 0.717 -0.009
outer loop
vertex 43.46 32.98 4
vertex 43.1 32.85 22.25
vertex 43.93 33.79 33.2
endloop
endfacet
facet normal -0.99 0.138 0.012
outer loop
vertex 43.46 32.98 4
vertex 43.93 33.79 33.2
vertex 43.77 34.11 16.47
endloop
endfacet
facet normal -0.839 0.544 0.017
outer loop
vertex 43.34 32.88 33.2
vertex 43.93 33.79 33.2
vertex 43.1 32.85 22.25
endloop
endfacet
facet normal -0.195 0.981 0.002
outer loop
vertex 43.34 32.88 33.2
vertex 43.1 32.85 22.25
vertex 42.42 32.71 25.29
endloop
endfacet
facet normal 0.111 0.993 -0.034
outer loop
vertex 43.34 32.88 33.2
vertex 42.42 32.71 25.29
vertex 41.46 33.09 33.2
endloop
endfacet
facet normal 0.38 0.925 0.002
outer loop
vertex 41.46 33.09 33.2
vertex 42.42 32.71 25.29
vertex 41.69 33.02 20.12
endloop
endfacet
facet normal 0.868 -0.496 -0.014
outer loop
vertex 41.15 33.86 33.2
vertex 41.46 34.75 20.73
vertex 41.91 35.19 33.2
endloop
endfacet
facet normal 0.632 -0.775 0.005
outer loop
vertex 41.91 35.19 33.2
vertex 41.46 34.75 20.73
vertex 41.93 35.16 25.29
endloop
endfacet
facet normal 0.177 -0.984 0.004
outer loop
vertex 41.91 35.19 33.2
vertex 41.93 35.16 25.29
vertex 42.65 35.27 20.73
endloop
endfacet
facet normal -0.039 -0.999 -0.009
outer loop
vertex 41.91 35.19 33.2
vertex 42.65 35.27 20.73
vertex 43.2 35.14 33.2
endloop
endfacet
facet normal -0.383 -0.924 0.007
outer loop
vertex 43.66 34.72 4
vertex 43.2 35.14 33.2
vertex 42.65 35.27 20.73
endloop
endfacet
facet normal 0.125 -0.992 -0.004
outer loop
vertex 42.65 35.34 4
vertex 42.65 35.27 20.73
vertex 41.93 35.16 25.29
endloop
endfacet
facet normal 0.677 -0.736 -0.004
outer loop
vertex 41.25 34.64 4
vertex 41.93 35.16 25.29
vertex 41.46 34.75 20.73
endloop
endfacet
facet normal -0.202 0.979 -0
outer loop
vertex 42.28 32.68 4
vertex 42.42 32.71 25.29
vertex 43.1 32.85 22.25
endloop
endfacet
facet normal -0.88 -0.476 -0.001
outer loop
vertex 43.77 34.11 16.47
vertex 43.93 33.79 33.2
vertex 43.2 35.14 33.2
endloop
endfacet
facet normal -0.932 -0.362 -0.009
outer loop
vertex 43.77 34.11 16.47
vertex 43.2 35.14 33.2
vertex 43.66 34.72 4
endloop
endfacet
facet normal 0.928 0.373 0.014
outer loop
vertex 41.15 33.86 33.2
vertex 41.46 33.09 33.2
vertex 41.69 33.02 20.12
endloop
endfacet
facet normal -0.993 -0.116 0.034
outer loop
vertex 138.53 33 4
vertex 138.77 33.94 14.34
vertex 138.28 35.14 4
endloop
endfacet
facet normal 0.635 -0.772 0.02
outer loop
vertex 137.62 35.36 4
vertex 136.74 35.02 19.21
vertex 136.15 34.15 4
endloop
endfacet
facet normal 0.879 0.476 0.01
outer loop
vertex 136.15 34.15 4
vertex 136.3 33.55 19.51
vertex 136.87 32.82 4
endloop
endfacet
facet normal -0.108 0.994 0.014
outer loop
vertex 136.87 32.82 4
vertex 137.3 32.73 13.73
vertex 138.53 33 4
endloop
endfacet
facet normal -0.707 0.707 -0.01
outer loop
vertex 138.82 33.77 33.2
vertex 138.28 33.02 18.45
vertex 137.7 32.65 33.2
endloop
endfacet
facet normal 0.337 0.942 0
outer loop
vertex 136.47 33.09 33.2
vertex 137.7 32.65 33.2
vertex 136.62 33.04 22.25
endloop
endfacet
facet normal 0.825 0.565 0.009
outer loop
vertex 136.47 33.09 33.2
vertex 136.62 33.04 22.25
vertex 136.3 33.55 19.51
endloop
endfacet
facet normal 0.998 0.059 -0.01
outer loop
vertex 136.47 33.09 33.2
vertex 136.3 33.55 19.51
vertex 136.37 34.78 33.2
endloop
endfacet
facet normal -0.894 -0.447 -0.002
outer loop
vertex 138.82 33.77 33.2
vertex 138.03 35.35 33.2
vertex 138.77 33.94 14.34
endloop
endfacet
facet normal -0.911 -0.413 -0.005
outer loop
vertex 138.28 35.14 4
vertex 138.77 33.94 14.34
vertex 138.03 35.35 33.2
endloop
endfacet
facet normal -0.316 -0.948 -0.039
outer loop
vertex 137.62 35.36 4
vertex 138.28 35.14 4
vertex 136.74 35.02 19.21
endloop
endfacet
facet normal 0.161 -0.987 0.008
outer loop
vertex 136.74 35.02 19.21
vertex 138.28 35.14 4
vertex 138.03 35.35 33.2
endloop
endfacet
facet normal 0.752 -0.659 0.009
outer loop
vertex 136.15 34.15 4
vertex 136.74 35.02 19.21
vertex 136.37 34.78 33.2
endloop
endfacet
facet normal 0.835 0.55 0.005
outer loop
vertex 136.87 32.82 4
vertex 136.3 33.55 19.51
vertex 136.62 33.04 22.25
endloop
endfacet
facet normal 0.345 0.938 -0.007
outer loop
vertex 136.87 32.82 4
vertex 136.62 33.04 22.25
vertex 137.3 32.73 13.73
endloop
endfacet
facet normal -0.258 0.966 -0.006
outer loop
vertex 138.53 33 4
vertex 137.3 32.73 13.73
vertex 138.28 33.02 18.45
endloop
endfacet
facet normal -0.911 0.412 -0.016
outer loop
vertex 138.53 33 4
vertex 138.28 33.02 18.45
vertex 138.77 33.94 14.34
endloop
endfacet
facet normal -0.87 0.493 0.007
outer loop
vertex 138.77 33.94 14.34
vertex 138.28 33.02 18.45
vertex 138.82 33.77 33.2
endloop
endfacet
facet normal 0.325 -0.946 -0.008
outer loop
vertex 136.74 35.02 19.21
vertex 138.03 35.35 33.2
vertex 136.37 34.78 33.2
endloop
endfacet
facet normal 0.999 0.035 -0.008
outer loop
vertex 136.15 34.15 4
vertex 136.37 34.78 33.2
vertex 136.3 33.55 19.51
endloop
endfacet
facet normal 0.374 0.927 -0.004
outer loop
vertex 137.3 32.73 13.73
vertex 136.62 33.04 22.25
vertex 137.7 32.65 33.2
endloop
endfacet
facet normal -0.331 0.944 0.011
outer loop
vertex 137.3 32.73 13.73
vertex 137.7 32.65 33.2
vertex 138.28 33.02 18.45
endloop
endfacet
facet normal -0.685 -0.728 0.009
outer loop
vertex 43.84 -33.78 4
vertex 43.52 -33.1 33.2
vertex 42.65 -32.66 4
endloop
endfacet
facet normal -0.397 -0.918 -0.002
outer loop
vertex 42.65 -32.66 4
vertex 43.52 -33.1 33.2
vertex 42.74 -32.74 22.86
endloop
endfacet
facet normal 0.717 0.697 0.013
outer loop
vertex 41.15 -34 4
vertex 41.42 -34.81 33.2
vertex 42.49 -35.38 4
endloop
endfacet
facet normal -1 0.017 -0.011
outer loop
vertex 43.52 -33.1 33.2
vertex 43.84 -33.78 4
vertex 43.49 -34.9 33.2
endloop
endfacet
facet normal -0.951 0.309 0
outer loop
vertex 43.49 -34.9 33.2
vertex 43.84 -33.78 4
vertex 43.45 -34.98 4
endloop
endfacet
facet normal -0.328 0.945 -0.004
outer loop
vertex 42.25 -35.33 33.2
vertex 43.49 -34.9 33.2
vertex 42.49 -35.38 4
endloop
endfacet
facet normal 0.998 -0.063 -0.011
outer loop
vertex 41.42 -34.81 33.2
vertex 41.15 -34 4
vertex 41.53 -33.06 33.2
endloop
endfacet
facet normal -0.02 -0.999 -0.033
outer loop
vertex 41.53 -33.06 33.2
vertex 42.74 -32.74 22.86
vertex 43.52 -33.1 33.2
endloop
endfacet
facet normal 0.213 -0.977 -0.005
outer loop
vertex 42.65 -32.66 4
vertex 42.74 -32.74 22.86
vertex 41.78 -32.85 4
endloop
endfacet
facet normal 0.531 0.847 0.003
outer loop
vertex 41.42 -34.81 33.2
vertex 42.25 -35.33 33.2
vertex 42.49 -35.38 4
endloop
endfacet
facet normal 0.877 -0.48 0.004
outer loop
vertex 41.78 -32.85 4
vertex 41.53 -33.06 33.2
vertex 41.15 -34 4
endloop
endfacet
facet normal -0.385 0.923 -0.002
outer loop
vertex 43.45 -34.98 4
vertex 42.49 -35.38 4
vertex 43.49 -34.9 33.2
endloop
endfacet
facet normal 0.214 -0.977 -0.005
outer loop
vertex 41.78 -32.85 4
vertex 42.74 -32.74 22.86
vertex 41.53 -33.06 33.2
endloop
endfacet
facet normal -0.994 -0.105 -0
outer loop
vertex 138.8 -34.39 4
vertex 138.77 -34.13 22.55
vertex 138.69 -33.35 4
endloop
endfacet
facet normal -0.362 -0.932 0.007
outer loop
vertex 138.69 -33.35 4
vertex 137.4 -32.64 33.2
vertex 137.07 -32.72 4
endloop
endfacet
facet normal 0.985 0.172 0.014
outer loop
vertex 136.41 -33.22 4
vertex 136.19 -34.38 33.2
vertex 136.76 -35.23 4
endloop
endfacet
facet normal -0.071 0.997 0.008
outer loop
vertex 136.76 -35.23 4
vertex 137.58 -35.28 16.77
vertex 138.16 -35.13 4
endloop
endfacet
facet normal -0.756 0.654 0.002
outer loop
vertex 138.8 -34.39 4
vertex 138.16 -35.13 4
vertex 138.59 -34.7 22.25
endloop
endfacet
facet normal -0.953 0.304 -0.006
outer loop
vertex 138.8 -34.39 4
vertex 138.59 -34.7 22.25
vertex 138.77 -34.13 22.55
endloop
endfacet
facet normal -0.471 0.882 -0.001
outer loop
vertex 137.42 -35.35 33.2
vertex 138.73 -34.65 33.2
vertex 137.58 -35.28 16.77
endloop
endfacet
facet normal 0.234 0.972 0.006
outer loop
vertex 137.42 -35.35 33.2
vertex 137.58 -35.28 16.77
vertex 136.89 -35.14 20.73
endloop
endfacet
facet normal 0.619 0.785 -0.013
outer loop
vertex 137.42 -35.35 33.2
vertex 136.89 -35.14 20.73
vertex 136.19 -34.38 33.2
endloop
endfacet
facet normal 0.613 -0.79 -0.005
outer loop
vertex 136.28 -33.51 33.2
vertex 136.41 -33.22 4
vertex 137.4 -32.64 33.2
endloop
endfacet
facet normal -0.978 -0.21 -0.014
outer loop
vertex 138.73 -34.65 33.2
vertex 138.37 -32.97 33.2
vertex 138.77 -34.13 22.55
endloop
endfacet
facet normal -0.322 -0.947 0.009
outer loop
vertex 138.69 -33.35 4
vertex 138.37 -32.97 33.2
vertex 137.4 -32.64 33.2
endloop
endfacet
facet normal 0.604 -0.797 -0.005
outer loop
vertex 137.07 -32.72 4
vertex 137.4 -32.64 33.2
vertex 136.41 -33.22 4
endloop
endfacet
facet normal 0.656 0.755 -0.009
outer loop
vertex 136.76 -35.23 4
vertex 136.19 -34.38 33.2
vertex 136.89 -35.14 20.73
endloop
endfacet
facet normal 0.162 0.987 -0.007
outer loop
vertex 136.76 -35.23 4
vertex 136.89 -35.14 20.73
vertex 137.58 -35.28 16.77
endloop
endfacet
facet normal -0.456 0.89 -0.01
outer loop
vertex 138.16 -35.13 4
vertex 137.58 -35.28 16.77
vertex 138.59 -34.7 22.25
endloop
endfacet
facet normal 0.995 -0.103 0.003
outer loop
vertex 136.19 -34.38 33.2
vertex 136.41 -33.22 4
vertex 136.28 -33.51 33.2
endloop
endfacet
facet normal -0.964 -0.267 -0.007
outer loop
vertex 138.69 -33.35 4
vertex 138.77 -34.13 22.55
vertex 138.37 -32.97 33.2
endloop
endfacet
facet normal -0.508 0.861 0.003
outer loop
vertex 137.58 -35.28 16.77
vertex 138.73 -34.65 33.2
vertex 138.59 -34.7 22.25
endloop
endfacet
facet normal -0.955 0.296 0.011
outer loop
vertex 138.59 -34.7 22.25
vertex 138.73 -34.65 33.2
vertex 138.77 -34.13 22.55
endloop
endfacet
facet normal -0 -1 -0
outer loop
vertex 106.95 31 33.2
vertex 53.5 31 33.2
vertex 106.95 31 30.2
endloop
endfacet
facet normal -0 -1 -0
outer loop
vertex 106.95 31 30.2
vertex 53.5 31 33.2
vertex 53.5 31 30.2
endloop
endfacet
facet normal -0 -1 0
outer loop
vertex 106.95 31 30.2
vertex 53.5 31 30.2
vertex 45.5 31 4
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 45.5 31 4
vertex 53.5 31 30.2
vertex 45.5 31 30.2
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 45.5 31 4
vertex 134.85 31 4
vertex 106.95 31 30.2
endloop
endfacet
facet normal -0 -1 -0
outer loop
vertex 106.95 31 30.2
vertex 134.85 31 4
vertex 134.84 30.99 30.2
endloop
endfacet
facet normal 0.999 -0.002 -0.037
outer loop
vertex 137.61 29.92 33.2
vertex 137.5 -30 33.2
vertex 137.5 30 30.2
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 137.5 30 30.2
vertex 137.5 -30 33.2
vertex 137.5 -30 30.2
endloop
endfacet
facet normal -0.219 0.911 0.35
outer loop
vertex 135.5 14.27 39.48
vertex 137.5 14.14 41.07
vertex 137.5 15.35 37.92
endloop
endfacet
facet normal 0.254 0.612 0.749
outer loop
vertex 135.5 14.27 39.48
vertex 137.5 15.35 37.92
vertex 135.5 17.21 37.08
endloop
endfacet
facet normal -0.256 0.156 0.954
outer loop
vertex 135.5 17.21 37.08
vertex 137.5 15.35 37.92
vertex 137.5 19.09 37.31
endloop
endfacet
facet normal 0.255 -0.38 0.889
outer loop
vertex 135.5 17.21 37.08
vertex 137.5 19.09 37.31
vertex 135.5 20.7 38.57
endloop
endfacet
facet normal -0.256 -0.772 0.581
outer loop
vertex 135.5 20.7 38.57
vertex 137.5 19.09 37.31
vertex 137.5 21.37 40.34
endloop
endfacet
facet normal 0.255 -0.964 0.076
outer loop
vertex 135.5 20.7 38.57
vertex 137.5 21.37 40.34
vertex 135.5 21 42.35
endloop
endfacet
facet normal -0.253 -0.875 -0.413
outer loop
vertex 135.5 21 42.35
vertex 137.5 21.37 40.34
vertex 137.5 19.75 43.77
endloop
endfacet
facet normal 0.204 -0.574 -0.793
outer loop
vertex 135.5 21 42.35
vertex 137.5 19.75 43.77
vertex 135.5 18.43 44.21
endloop
endfacet
facet normal -0.19 -0.039 -0.981
outer loop
vertex 135.5 18.43 44.21
vertex 137.5 19.75 43.77
vertex 137.5 15.96 43.92
endloop
endfacet
facet normal 0.161 0.243 -0.957
outer loop
vertex 135.5 18.43 44.21
vertex 137.5 15.96 43.92
vertex 135.5 15.16 43.38
endloop
endfacet
facet normal -0.188 0.828 -0.529
outer loop
vertex 135.5 15.16 43.38
vertex 137.5 15.96 43.92
vertex 137.5 14.14 41.07
endloop
endfacet
facet normal 0.234 0.948 -0.216
outer loop
vertex 135.5 15.16 43.38
vertex 137.5 14.14 41.07
vertex 135.5 14.27 39.48
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 43.81 34.41 48.2
vertex 52.29 35.46 48.2
vertex 42.67 35.31 48.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 42.67 35.31 48.2
vertex 52.29 35.46 48.2
vertex 42.44 38.08 48.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 52.29 35.46 48.2
vertex 43.81 34.41 48.2
vertex 44.82 30.78 48.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 43.81 34.41 48.2
vertex 43.28 32.87 48.2
vertex 44.82 30.78 48.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 43.28 32.87 48.2
vertex 41.62 32.94 48.2
vertex 44.82 30.78 48.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 44.82 30.78 48.2
vertex 41.62 32.94 48.2
vertex 38.42 33.98 48.2
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex 38.42 33.98 48.2
vertex 41.62 32.94 48.2
vertex 41.3 34.65 48.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 38.42 33.98 48.2
vertex 41.3 34.65 48.2
vertex 39.54 36.86 48.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 39.54 36.86 48.2
vertex 41.3 34.65 48.2
vertex 42.67 35.31 48.2
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex 39.54 36.86 48.2
vertex 42.67 35.31 48.2
vertex 42.44 38.08 48.2
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex 138.98 34.29 48.2
vertex 141.58 33.68 48.2
vertex 140.67 36.6 48.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 141.58 33.68 48.2
vertex 138.98 34.29 48.2
vertex 139.58 30.41 48.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 139.58 30.41 48.2
vertex 138.98 34.29 48.2
vertex 137.28 32.59 48.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 139.58 30.41 48.2
vertex 137.28 32.59 48.2
vertex 137.5 30 48.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 137.5 30 48.2
vertex 137.28 32.59 48.2
vertex 135.48 30.59 48.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 137.28 32.59 48.2
vertex 136.07 33.97 48.2
vertex 135.48 30.59 48.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 135.48 30.59 48.2
vertex 136.07 33.97 48.2
vertex 132.19 36.61 48.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 132.19 36.61 48.2
vertex 136.07 33.97 48.2
vertex 137.03 35.29 48.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 132.19 36.61 48.2
vertex 137.03 35.29 48.2
vertex 138 38.03 48.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 138 38.03 48.2
vertex 137.03 35.29 48.2
vertex 140.67 36.6 48.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 140.67 36.6 48.2
vertex 137.03 35.29 48.2
vertex 138.98 34.29 48.2
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex 43.61 -33.1 48.2
vertex 51.69 -35.58 48.2
vertex 44.63 -30.64 48.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 43.61 -33.1 48.2
vertex 43.31 -35.13 48.2
vertex 51.69 -35.58 48.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 51.69 -35.58 48.2
vertex 43.31 -35.13 48.2
vertex 42.2 -38.07 48.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 42.2 -38.07 48.2
vertex 43.31 -35.13 48.2
vertex 41.64 -35.08 48.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 42.2 -38.07 48.2
vertex 41.64 -35.08 48.2
vertex 39.93 -37.11 48.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 39.93 -37.11 48.2
vertex 41.64 -35.08 48.2
vertex 38.4 -34.63 48.2
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex 38.4 -34.63 48.2
vertex 41.64 -35.08 48.2
vertex 41.18 -33.77 48.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 38.4 -34.63 48.2
vertex 41.18 -33.77 48.2
vertex 41.82 -32.85 48.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 38.4 -34.63 48.2
vertex 41.82 -32.85 48.2
vertex 41.04 -24.21 48.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 41.04 -24.21 48.2
vertex 41.82 -32.85 48.2
vertex 44.63 -30.64 48.2
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex 41.04 -24.21 48.2
vertex 44.63 -30.64 48.2
vertex 42.43 -12.44 48.2
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex 42.43 -12.44 48.2
vertex 44.63 -30.64 48.2
vertex 42.46 11.61 48.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 42.46 11.61 48.2
vertex 44.63 -30.64 48.2
vertex 44.82 30.78 48.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 42.46 11.61 48.2
vertex 44.82 30.78 48.2
vertex 41.43 21.99 48.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 41.43 21.99 48.2
vertex 44.82 30.78 48.2
vertex 38.42 33.98 48.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 44.63 -30.64 48.2
vertex 41.82 -32.85 48.2
vertex 43.61 -33.1 48.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 141.52 -32.9 48.2
vertex 138.55 -33.06 48.2
vertex 141.05 -35.94 48.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 141.05 -35.94 48.2
vertex 138.55 -33.06 48.2
vertex 138.42 -34.97 48.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 141.05 -35.94 48.2
vertex 138.42 -34.97 48.2
vertex 138.29 -38.09 48.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 138.29 -38.09 48.2
vertex 138.42 -34.97 48.2
vertex 136.96 -35.23 48.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 138.29 -38.09 48.2
vertex 136.96 -35.23 48.2
vertex 127.71 -35.46 48.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 127.71 -35.46 48.2
vertex 136.96 -35.23 48.2
vertex 136.12 -33.8 48.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 127.71 -35.46 48.2
vertex 136.12 -33.8 48.2
vertex 134.84 -30.99 48.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 134.84 -30.99 48.2
vertex 136.12 -33.8 48.2
vertex 137.15 -32.72 48.2
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex 134.84 -30.99 48.2
vertex 137.15 -32.72 48.2
vertex 135.5 -30.54 48.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 135.5 -30.54 48.2
vertex 137.15 -32.72 48.2
vertex 137.5 -30 48.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 137.5 -30 48.2
vertex 137.15 -32.72 48.2
vertex 139.2 -30.31 48.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 139.2 -30.31 48.2
vertex 137.15 -32.72 48.2
vertex 138.55 -33.06 48.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 139.2 -30.31 48.2
vertex 138.55 -33.06 48.2
vertex 141.52 -32.9 48.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 44.63 -30.64 48.2
vertex 115.94 -34.07 48.2
vertex 134.84 -30.99 48.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 135.48 30.59 48.2
vertex 64.06 34.07 48.2
vertex 44.82 30.78 48.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 135.48 30.59 48.2
vertex 135.5 -30.54 48.2
vertex 137.5 30 48.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 137.5 30 48.2
vertex 135.5 -30.54 48.2
vertex 137.5 -30 48.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 132.19 36.61 48.2
vertex 119.73 34.23 48.2
vertex 135.48 30.59 48.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 119.73 34.23 48.2
vertex 64.06 34.07 48.2
vertex 135.48 30.59 48.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 44.82 30.78 48.2
vertex 64.06 34.07 48.2
vertex 52.29 35.46 48.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 44.63 -30.64 48.2
vertex 51.69 -35.58 48.2
vertex 63.98 -34.06 48.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 44.63 -30.64 48.2
vertex 63.98 -34.06 48.2
vertex 115.94 -34.07 48.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 134.84 -30.99 48.2
vertex 115.94 -34.07 48.2
vertex 127.71 -35.46 48.2
endloop
endfacet
facet normal -0.39 -0.921 0.006
outer loop
vertex 39.99 -37.23 33.2
vertex 42.2 -38.07 48.2
vertex 39.93 -37.11 48.2
endloop
endfacet
facet normal -0.851 -0.525 0.001
outer loop
vertex 39.99 -37.23 33.2
vertex 39.93 -37.11 48.2
vertex 38.4 -34.63 48.2
endloop
endfacet
facet normal -0.862 -0.507 -0.004
outer loop
vertex 38.4 -34.63 48.2
vertex 38.42 -34.56 33.2
vertex 39.99 -37.23 33.2
endloop
endfacet
facet normal -0.289 -0.957 -0.011
outer loop
vertex 42.2 -38.07 48.2
vertex 39.99 -37.23 33.2
vertex 42.67 -38.04 33.2
endloop
endfacet
facet normal -0.969 0.248 -0
outer loop
vertex 38.42 -34.56 33.2
vertex 38.4 -34.63 48.2
vertex 40.92 -24.81 33.2
endloop
endfacet
facet normal -0.969 0.246 -0.002
outer loop
vertex 40.92 -24.81 33.2
vertex 38.4 -34.63 48.2
vertex 41.04 -24.21 48.2
endloop
endfacet
facet normal -0.992 0.123 0.003
outer loop
vertex 40.92 -24.81 33.2
vertex 41.04 -24.21 48.2
vertex 42.44 -12.52 33.2
endloop
endfacet
facet normal -0.993 0.117 -0.001
outer loop
vertex 42.44 -12.52 33.2
vertex 41.04 -24.21 48.2
vertex 42.43 -12.44 48.2
endloop
endfacet
facet normal -1 0.001 -0.001
outer loop
vertex 42.43 -12.44 48.2
vertex 42.46 11.61 48.2
vertex 42.44 -12.52 33.2
endloop
endfacet
facet normal -1 -0.005 0.009
outer loop
vertex 42.44 -12.52 33.2
vertex 42.46 11.61 48.2
vertex 42.31 15.21 33.2
endloop
endfacet
facet normal -0.995 -0.099 -0.014
outer loop
vertex 42.31 15.21 33.2
vertex 42.46 11.61 48.2
vertex 41.43 21.99 48.2
endloop
endfacet
facet normal -0.98 -0.197 0.032
outer loop
vertex 42.31 15.21 33.2
vertex 41.43 21.99 48.2
vertex 38.53 33.99 33.2
endloop
endfacet
facet normal -0.97 -0.243 -0.007
outer loop
vertex 38.53 33.99 33.2
vertex 41.43 21.99 48.2
vertex 38.42 33.98 48.2
endloop
endfacet
facet normal -0.932 0.362 0.014
outer loop
vertex 39.09 36.3 33.2
vertex 38.42 33.98 48.2
vertex 39.54 36.86 48.2
endloop
endfacet
facet normal -0.388 0.922 0.01
outer loop
vertex 42.04 38.07 33.2
vertex 39.54 36.86 48.2
vertex 42.44 38.08 48.2
endloop
endfacet
facet normal -0.514 0.857 -0.017
outer loop
vertex 39.54 36.86 48.2
vertex 42.04 38.07 33.2
vertex 39.09 36.3 33.2
endloop
endfacet
facet normal -0.972 0.236 -0.007
outer loop
vertex 38.42 33.98 48.2
vertex 39.09 36.3 33.2
vertex 38.53 33.99 33.2
endloop
endfacet
facet normal 0.25 0.968 -0.007
outer loop
vertex 42.04 38.07 33.2
vertex 42.44 38.08 48.2
vertex 51.69 35.58 33.2
endloop
endfacet
facet normal 0.257 0.966 -0.003
outer loop
vertex 51.69 35.58 33.2
vertex 42.44 38.08 48.2
vertex 52.29 35.46 48.2
endloop
endfacet
facet normal 0.123 0.992 0.003
outer loop
vertex 51.69 35.58 33.2
vertex 52.29 35.46 48.2
vertex 63.98 34.06 33.2
endloop
endfacet
facet normal 0.117 0.993 -0.001
outer loop
vertex 63.98 34.06 33.2
vertex 52.29 35.46 48.2
vertex 64.06 34.07 48.2
endloop
endfacet
facet normal -0.003 1 -0.001
outer loop
vertex 64.06 34.07 48.2
vertex 119.73 34.23 48.2
vertex 63.98 34.06 33.2
endloop
endfacet
facet normal -0 1 -0.011
outer loop
vertex 63.98 34.06 33.2
vertex 119.73 34.23 48.2
vertex 115.94 34.07 33.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 44.62 30.66 33.2
vertex 115.94 34.07 33.2
vertex 135.46 30.61 33.2
endloop
endfacet
facet normal -0 -0 -1
outer loop
vertex 42.61 32.62 33.2
vertex 44.62 30.66 33.2
vertex 38.53 33.99 33.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 42.61 32.62 33.2
vertex 38.53 33.99 33.2
vertex 41.17 33.81 33.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 41.17 33.81 33.2
vertex 38.53 33.99 33.2
vertex 39.09 36.3 33.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 41.17 33.81 33.2
vertex 39.09 36.3 33.2
vertex 41.71 35.07 33.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 44.8 -30.79 33.2
vertex 42.31 15.21 33.2
vertex 44.62 30.66 33.2
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 42.17 -32.68 33.2
vertex 44.8 -30.79 33.2
vertex 43.9 -33.64 33.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 43.9 -33.64 33.2
vertex 44.8 -30.79 33.2
vertex 56.04 -34.64 33.2
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 43.9 -33.64 33.2
vertex 56.04 -34.64 33.2
vertex 43.24 -35.13 33.2
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 43.24 -35.13 33.2
vertex 56.04 -34.64 33.2
vertex 42.67 -38.04 33.2
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 134.84 -30.99 33.2
vertex 117.92 -34.07 33.2
vertex 44.8 -30.79 33.2
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 44.8 -30.79 33.2
vertex 117.92 -34.07 33.2
vertex 56.04 -34.64 33.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 137.01 -32.67 33.2
vertex 134.84 -30.99 33.2
vertex 135.5 -30.54 33.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 137.01 -32.67 33.2
vertex 135.5 -30.54 33.2
vertex 137.5 -30 33.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 137.01 -32.67 33.2
vertex 137.5 -30 33.2
vertex 138.69 -30.14 33.2
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 137.5 -30 33.2
vertex 135.5 -30.54 33.2
vertex 137.5 30 33.2
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 137.5 30 33.2
vertex 135.5 -30.54 33.2
vertex 135.46 30.61 33.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 137.5 30 33.2
vertex 135.46 30.61 33.2
vertex 136.52 33.06 33.2
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 136.52 33.06 33.2
vertex 135.46 30.61 33.2
vertex 127.71 35.46 33.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 136.52 33.06 33.2
vertex 127.71 35.46 33.2
vertex 136.15 34.25 33.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 136.15 34.25 33.2
vertex 127.71 35.46 33.2
vertex 137.77 35.35 33.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 137.77 35.35 33.2
vertex 127.71 35.46 33.2
vertex 137.98 38.1 33.2
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 43.85 33.86 33.2
vertex 51.69 35.58 33.2
vertex 44.62 30.66 33.2
endloop
endfacet
facet normal -0 -0 -1
outer loop
vertex 43.85 33.86 33.2
vertex 44.62 30.66 33.2
vertex 42.61 32.62 33.2
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 51.69 35.58 33.2
vertex 43.85 33.86 33.2
vertex 42.87 35.34 33.2
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 51.69 35.58 33.2
vertex 42.87 35.34 33.2
vertex 42.04 38.07 33.2
endloop
endfacet
facet normal -0 -0 -1
outer loop
vertex 42.04 38.07 33.2
vertex 42.87 35.34 33.2
vertex 39.09 36.3 33.2
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 39.09 36.3 33.2
vertex 42.87 35.34 33.2
vertex 41.71 35.07 33.2
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 138.82 34.21 33.2
vertex 141.42 32.69 33.2
vertex 138 32.67 33.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 141.42 32.69 33.2
vertex 138.82 34.21 33.2
vertex 140.86 36.39 33.2
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 140.86 36.39 33.2
vertex 138.82 34.21 33.2
vertex 137.77 35.35 33.2
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 140.86 36.39 33.2
vertex 137.77 35.35 33.2
vertex 137.98 38.1 33.2
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 136.52 33.06 33.2
vertex 138 32.67 33.2
vertex 137.5 30 33.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 137.5 30 33.2
vertex 138 32.67 33.2
vertex 139.1 30.26 33.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 139.1 30.26 33.2
vertex 138 32.67 33.2
vertex 141.42 32.69 33.2
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 44.8 -30.79 33.2
vertex 42.17 -32.68 33.2
vertex 40.92 -24.81 33.2
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 40.92 -24.81 33.2
vertex 42.17 -32.68 33.2
vertex 38.42 -34.56 33.2
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 38.42 -34.56 33.2
vertex 42.17 -32.68 33.2
vertex 41.15 -33.84 33.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 38.42 -34.56 33.2
vertex 41.15 -33.84 33.2
vertex 41.7 -35.14 33.2
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 38.42 -34.56 33.2
vertex 41.7 -35.14 33.2
vertex 39.99 -37.23 33.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 39.99 -37.23 33.2
vertex 41.7 -35.14 33.2
vertex 42.67 -38.04 33.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 42.67 -38.04 33.2
vertex 41.7 -35.14 33.2
vertex 43.24 -35.13 33.2
endloop
endfacet
facet normal -0 -0 -1
outer loop
vertex 138.85 -33.62 33.2
vertex 141.16 -36.12 33.2
vertex 138.07 -35.25 33.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 141.16 -36.12 33.2
vertex 138.85 -33.62 33.2
vertex 141.05 -31.89 33.2
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 141.05 -31.89 33.2
vertex 138.85 -33.62 33.2
vertex 138.69 -30.14 33.2
endloop
endfacet
facet normal -0 -0 -1
outer loop
vertex 138.69 -30.14 33.2
vertex 138.85 -33.62 33.2
vertex 137.01 -32.67 33.2
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 134.84 -30.99 33.2
vertex 137.01 -32.67 33.2
vertex 136.21 -33.71 33.2
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 134.84 -30.99 33.2
vertex 136.21 -33.71 33.2
vertex 131.12 -36.32 33.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 131.12 -36.32 33.2
vertex 136.21 -33.71 33.2
vertex 136.52 -34.94 33.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 131.12 -36.32 33.2
vertex 136.52 -34.94 33.2
vertex 137.89 -38.05 33.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 137.89 -38.05 33.2
vertex 136.52 -34.94 33.2
vertex 138.07 -35.25 33.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 137.89 -38.05 33.2
vertex 138.07 -35.25 33.2
vertex 141.16 -36.12 33.2
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 134.84 -30.99 33.2
vertex 131.12 -36.32 33.2
vertex 117.92 -34.07 33.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 40.92 -24.81 33.2
vertex 42.44 -12.52 33.2
vertex 44.8 -30.79 33.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 44.8 -30.79 33.2
vertex 42.44 -12.52 33.2
vertex 42.31 15.21 33.2
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 44.62 30.66 33.2
vertex 42.31 15.21 33.2
vertex 38.53 33.99 33.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 44.62 30.66 33.2
vertex 51.69 35.58 33.2
vertex 63.98 34.06 33.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 44.62 30.66 33.2
vertex 63.98 34.06 33.2
vertex 115.94 34.07 33.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 135.46 30.61 33.2
vertex 115.94 34.07 33.2
vertex 127.71 35.46 33.2
endloop
endfacet
facet normal 0.009 -0.999 0.034
outer loop
vertex 117.92 -34.07 33.2
vertex 63.98 -34.06 48.2
vertex 56.04 -34.64 33.2
endloop
endfacet
facet normal 0.123 -0.992 -0.027
outer loop
vertex 56.04 -34.64 33.2
vertex 63.98 -34.06 48.2
vertex 51.69 -35.58 48.2
endloop
endfacet
facet normal 0.246 -0.969 0.011
outer loop
vertex 56.04 -34.64 33.2
vertex 51.69 -35.58 48.2
vertex 42.67 -38.04 33.2
endloop
endfacet
facet normal 0.254 -0.967 0.006
outer loop
vertex 42.67 -38.04 33.2
vertex 51.69 -35.58 48.2
vertex 42.2 -38.07 48.2
endloop
endfacet
facet normal -0 -1 -0
outer loop
vertex 115.94 -34.07 48.2
vertex 63.98 -34.06 48.2
vertex 117.92 -34.07 33.2
endloop
endfacet
facet normal -0.117 0.993 0.019
outer loop
vertex 115.94 34.07 33.2
vertex 119.73 34.23 48.2
vertex 127.71 35.46 33.2
endloop
endfacet
facet normal -0.188 0.982 -0.019
outer loop
vertex 127.71 35.46 33.2
vertex 119.73 34.23 48.2
vertex 132.19 36.61 48.2
endloop
endfacet
facet normal -0.249 0.969 0
outer loop
vertex 127.71 35.46 33.2
vertex 132.19 36.61 48.2
vertex 137.98 38.1 33.2
endloop
endfacet
facet normal -0.237 0.971 0.005
outer loop
vertex 137.98 38.1 33.2
vertex 132.19 36.61 48.2
vertex 138 38.03 48.2
endloop
endfacet
facet normal 0.472 0.882 0.003
outer loop
vertex 137.98 38.1 33.2
vertex 138 38.03 48.2
vertex 140.67 36.6 48.2
endloop
endfacet
facet normal 0.853 -0.522 0.025
outer loop
vertex 141.42 32.69 33.2
vertex 141.58 33.68 48.2
vertex 139.58 30.41 48.2
endloop
endfacet
facet normal 0.193 -0.981 0
outer loop
vertex 137.5 30 48.2
vertex 137.5 30 33.2
vertex 139.58 30.41 48.2
endloop
endfacet
facet normal 0.16 -0.987 0.005
outer loop
vertex 139.58 30.41 48.2
vertex 137.5 30 33.2
vertex 139.1 30.26 33.2
endloop
endfacet
facet normal 0.723 -0.69 -0.016
outer loop
vertex 139.58 30.41 48.2
vertex 139.1 30.26 33.2
vertex 141.42 32.69 33.2
endloop
endfacet
facet normal 0.989 0.15 -0.02
outer loop
vertex 141.58 33.68 48.2
vertex 141.42 32.69 33.2
vertex 140.86 36.39 33.2
endloop
endfacet
facet normal 0.955 0.298 0.008
outer loop
vertex 141.58 33.68 48.2
vertex 140.86 36.39 33.2
vertex 140.67 36.6 48.2
endloop
endfacet
facet normal 0.511 0.86 -0.006
outer loop
vertex 140.67 36.6 48.2
vertex 140.86 36.39 33.2
vertex 137.98 38.1 33.2
endloop
endfacet
facet normal -0.241 -0.97 0.001
outer loop
vertex 131.12 -36.32 33.2
vertex 138.29 -38.09 48.2
vertex 127.71 -35.46 48.2
endloop
endfacet
facet normal -0.168 -0.986 0.018
outer loop
vertex 131.12 -36.32 33.2
vertex 127.71 -35.46 48.2
vertex 117.92 -34.07 33.2
endloop
endfacet
facet normal -0.117 -0.993 -0.015
outer loop
vertex 117.92 -34.07 33.2
vertex 127.71 -35.46 48.2
vertex 115.94 -34.07 48.2
endloop
endfacet
facet normal 0.117 0.993 -0
outer loop
vertex 137.5 -30 33.2
vertex 137.5 -30 48.2
vertex 138.69 -30.14 33.2
endloop
endfacet
facet normal 0.179 0.984 0.005
outer loop
vertex 138.69 -30.14 33.2
vertex 137.5 -30 48.2
vertex 139.2 -30.31 48.2
endloop
endfacet
facet normal 0.745 0.667 0.022
outer loop
vertex 141.05 -31.89 33.2
vertex 139.2 -30.31 48.2
vertex 141.52 -32.9 48.2
endloop
endfacet
facet normal 0.614 -0.789 0.014
outer loop
vertex 141.16 -36.12 33.2
vertex 141.05 -35.94 48.2
vertex 138.29 -38.09 48.2
endloop
endfacet
facet normal -0.248 -0.969 0.004
outer loop
vertex 138.29 -38.09 48.2
vertex 131.12 -36.32 33.2
vertex 137.89 -38.05 33.2
endloop
endfacet
facet normal 0.508 -0.861 -0.016
outer loop
vertex 138.29 -38.09 48.2
vertex 137.89 -38.05 33.2
vertex 141.16 -36.12 33.2
endloop
endfacet
facet normal 0.988 -0.153 0.009
outer loop
vertex 141.05 -35.94 48.2
vertex 141.16 -36.12 33.2
vertex 141.52 -32.9 48.2
endloop
endfacet
facet normal 0.999 0.026 -0.03
outer loop
vertex 141.52 -32.9 48.2
vertex 141.16 -36.12 33.2
vertex 141.05 -31.89 33.2
endloop
endfacet
facet normal 0.596 0.803 -0.011
outer loop
vertex 139.2 -30.31 48.2
vertex 141.05 -31.89 33.2
vertex 138.69 -30.14 33.2
endloop
endfacet
facet normal 0.002 1 0
outer loop
vertex 134.84 -30.99 33.2
vertex 44.8 -30.79 33.2
vertex 134.84 -30.99 48.2
endloop
endfacet
facet normal 0.004 1 -0.01
outer loop
vertex 134.84 -30.99 48.2
vertex 44.8 -30.79 33.2
vertex 44.63 -30.64 48.2
endloop
endfacet
facet normal -0.563 0.826 0
outer loop
vertex 134.84 -30.99 33.2
vertex 134.84 -30.99 48.2
vertex 135.5 -30.54 33.2
endloop
endfacet
facet normal -0.563 0.826 0
outer loop
vertex 135.5 -30.54 33.2
vertex 134.84 -30.99 48.2
vertex 135.5 -30.54 48.2
endloop
endfacet
facet normal -1 -0 0
outer loop
vertex 135.5 14.27 39.48
vertex 135.5 -30.54 33.2
vertex 135.5 -30.54 48.2
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 135.5 14.27 39.48
vertex 135.5 -30.54 48.2
vertex 135.5 15.16 43.38
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 135.5 15.16 43.38
vertex 135.5 -30.54 48.2
vertex 135.5 18.43 44.21
endloop
endfacet
facet normal -1 -0 -0.004
outer loop
vertex 135.5 18.43 44.21
vertex 135.5 -30.54 48.2
vertex 135.48 30.59 48.2
endloop
endfacet
facet normal -1 -0.001 -0.002
outer loop
vertex 135.5 18.43 44.21
vertex 135.48 30.59 48.2
vertex 135.5 21 42.35
endloop
endfacet
facet normal -1 -0.003 0.001
outer loop
vertex 135.5 21 42.35
vertex 135.48 30.59 48.2
vertex 135.46 30.61 33.2
endloop
endfacet
facet normal -1 -0.004 0
outer loop
vertex 135.5 21 42.35
vertex 135.46 30.61 33.2
vertex 135.5 20.7 38.57
endloop
endfacet
facet normal -1 -0.002 0.004
outer loop
vertex 135.5 20.7 38.57
vertex 135.46 30.61 33.2
vertex 135.5 17.21 37.08
endloop
endfacet
facet normal -1 -0.001 0.008
outer loop
vertex 135.5 17.21 37.08
vertex 135.46 30.61 33.2
vertex 135.5 -30.54 33.2
endloop
endfacet
facet normal -1 -0 0
outer loop
vertex 135.5 17.21 37.08
vertex 135.5 -30.54 33.2
vertex 135.5 14.27 39.48
endloop
endfacet
facet normal 1 0.003 0.011
outer loop
vertex 44.8 -30.79 33.2
vertex 44.62 30.66 33.2
vertex 44.63 -30.64 48.2
endloop
endfacet
facet normal 1 -0.003 -0.013
outer loop
vertex 44.63 -30.64 48.2
vertex 44.62 30.66 33.2
vertex 44.82 30.78 48.2
endloop
endfacet
facet normal -0.997 0.068 -0.022
outer loop
vertex 138.55 -33.06 48.2
vertex 138.85 -33.62 33.2
vertex 138.42 -34.97 48.2
endloop
endfacet
facet normal -0.175 0.984 -0.014
outer loop
vertex 136.96 -35.23 48.2
vertex 138.42 -34.97 48.2
vertex 138.07 -35.25 33.2
endloop
endfacet
facet normal 0.862 0.506 -0.015
outer loop
vertex 136.96 -35.23 48.2
vertex 136.52 -34.94 33.2
vertex 136.12 -33.8 48.2
endloop
endfacet
facet normal 0.724 -0.69 -0.009
outer loop
vertex 136.12 -33.8 48.2
vertex 137.01 -32.67 33.2
vertex 137.15 -32.72 48.2
endloop
endfacet
facet normal -0.459 -0.888 0.024
outer loop
vertex 138.85 -33.62 33.2
vertex 138.55 -33.06 48.2
vertex 137.01 -32.67 33.2
endloop
endfacet
facet normal 0.793 -0.61 0.001
outer loop
vertex 136.21 -33.71 33.2
vertex 137.01 -32.67 33.2
vertex 136.12 -33.8 48.2
endloop
endfacet
facet normal 0.97 0.244 0.007
outer loop
vertex 136.52 -34.94 33.2
vertex 136.21 -33.71 33.2
vertex 136.12 -33.8 48.2
endloop
endfacet
facet normal 0.196 0.98 0.013
outer loop
vertex 136.52 -34.94 33.2
vertex 136.96 -35.23 48.2
vertex 138.07 -35.25 33.2
endloop
endfacet
facet normal -0.902 0.432 0.013
outer loop
vertex 138.07 -35.25 33.2
vertex 138.42 -34.97 48.2
vertex 138.85 -33.62 33.2
endloop
endfacet
facet normal -0.236 -0.972 -0.001
outer loop
vertex 138.55 -33.06 48.2
vertex 137.15 -32.72 48.2
vertex 137.01 -32.67 33.2
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 137.5 14.14 41.07
vertex 137.5 -30 48.2
vertex 137.5 -30 33.2
endloop
endfacet
facet normal 1 -0 0
outer loop
vertex 137.5 14.14 41.07
vertex 137.5 -30 33.2
vertex 137.5 15.35 37.92
endloop
endfacet
facet normal 1 -0 0
outer loop
vertex 137.5 15.35 37.92
vertex 137.5 -30 33.2
vertex 137.5 19.09 37.31
endloop
endfacet
facet normal 1 -0 0
outer loop
vertex 137.5 19.09 37.31
vertex 137.5 -30 33.2
vertex 137.5 30 33.2
endloop
endfacet
facet normal 1 -0 -0
outer loop
vertex 137.5 19.09 37.31
vertex 137.5 30 33.2
vertex 137.5 21.37 40.34
endloop
endfacet
facet normal 1 -0 0
outer loop
vertex 137.5 21.37 40.34
vertex 137.5 30 33.2
vertex 137.5 30 48.2
endloop
endfacet
facet normal 1 0 -0
outer loop
vertex 137.5 21.37 40.34
vertex 137.5 30 48.2
vertex 137.5 19.75 43.77
endloop
endfacet
facet normal 1 0 -0
outer loop
vertex 137.5 19.75 43.77
vertex 137.5 30 48.2
vertex 137.5 15.96 43.92
endloop
endfacet
facet normal 1 0 -0
outer loop
vertex 137.5 15.96 43.92
vertex 137.5 30 48.2
vertex 137.5 -30 48.2
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 137.5 15.96 43.92
vertex 137.5 -30 48.2
vertex 137.5 14.14 41.07
endloop
endfacet
facet normal -0.989 0.146 -0.024
outer loop
vertex 43.61 -33.1 48.2
vertex 43.9 -33.64 33.2
vertex 43.31 -35.13 48.2
endloop
endfacet
facet normal 0.03 1 -0.004
outer loop
vertex 43.31 -35.13 48.2
vertex 41.7 -35.14 33.2
vertex 41.64 -35.08 48.2
endloop
endfacet
facet normal 0.944 0.331 0.002
outer loop
vertex 41.64 -35.08 48.2
vertex 41.7 -35.14 33.2
vertex 41.18 -33.77 48.2
endloop
endfacet
facet normal -0.138 -0.99 -0.014
outer loop
vertex 41.82 -32.85 48.2
vertex 42.17 -32.68 33.2
vertex 43.61 -33.1 48.2
endloop
endfacet
facet normal -0.485 -0.874 0.022
outer loop
vertex 43.9 -33.64 33.2
vertex 43.61 -33.1 48.2
vertex 42.17 -32.68 33.2
endloop
endfacet
facet normal 0.751 -0.66 0.01
outer loop
vertex 42.17 -32.68 33.2
vertex 41.82 -32.85 48.2
vertex 41.15 -33.84 33.2
endloop
endfacet
facet normal 0.821 -0.571 0.001
outer loop
vertex 41.15 -33.84 33.2
vertex 41.82 -32.85 48.2
vertex 41.18 -33.77 48.2
endloop
endfacet
facet normal 0.921 0.39 -0.004
outer loop
vertex 41.15 -33.84 33.2
vertex 41.18 -33.77 48.2
vertex 41.7 -35.14 33.2
endloop
endfacet
facet normal -0.006 1 0
outer loop
vertex 43.24 -35.13 33.2
vertex 41.7 -35.14 33.2
vertex 43.31 -35.13 48.2
endloop
endfacet
facet normal -0.914 0.405 0.004
outer loop
vertex 43.24 -35.13 33.2
vertex 43.31 -35.13 48.2
vertex 43.9 -33.64 33.2
endloop
endfacet
facet normal -0.707 0.707 -0.03
outer loop
vertex 138.98 34.29 48.2
vertex 138 32.67 33.2
vertex 137.28 32.59 48.2
endloop
endfacet
facet normal 0.752 0.659 -0.017
outer loop
vertex 136.07 33.97 48.2
vertex 137.28 32.59 48.2
vertex 136.52 33.06 33.2
endloop
endfacet
facet normal 0.955 0.297 0.011
outer loop
vertex 136.07 33.97 48.2
vertex 136.52 33.06 33.2
vertex 136.15 34.25 33.2
endloop
endfacet
facet normal -0.456 -0.89 -0.026
outer loop
vertex 137.03 35.29 48.2
vertex 137.77 35.35 33.2
vertex 138.98 34.29 48.2
endloop
endfacet
facet normal -0.735 -0.677 0.011
outer loop
vertex 137.77 35.35 33.2
vertex 138.82 34.21 33.2
vertex 138.98 34.29 48.2
endloop
endfacet
facet normal 0.562 -0.827 0.024
outer loop
vertex 137.77 35.35 33.2
vertex 137.03 35.29 48.2
vertex 136.15 34.25 33.2
endloop
endfacet
facet normal 0.809 -0.588 -0.007
outer loop
vertex 136.15 34.25 33.2
vertex 137.03 35.29 48.2
vertex 136.07 33.97 48.2
endloop
endfacet
facet normal 0.255 0.967 0.017
outer loop
vertex 136.52 33.06 33.2
vertex 137.28 32.59 48.2
vertex 138 32.67 33.2
endloop
endfacet
facet normal -0.883 0.47 0.007
outer loop
vertex 138.82 34.21 33.2
vertex 138 32.67 33.2
vertex 138.98 34.29 48.2
endloop
endfacet
facet normal -0.945 0.325 -0.014
outer loop
vertex 43.81 34.41 48.2
vertex 43.85 33.86 33.2
vertex 43.28 32.87 48.2
endloop
endfacet
facet normal 0.042 0.999 -0.019
outer loop
vertex 43.28 32.87 48.2
vertex 42.61 32.62 33.2
vertex 41.62 32.94 48.2
endloop
endfacet
facet normal 0.983 0.184 -0.019
outer loop
vertex 41.62 32.94 48.2
vertex 41.17 33.81 33.2
vertex 41.3 34.65 48.2
endloop
endfacet
facet normal 0.434 -0.901 -0.013
outer loop
vertex 41.3 34.65 48.2
vertex 41.71 35.07 33.2
vertex 42.67 35.31 48.2
endloop
endfacet
facet normal 0.227 -0.974 0.001
outer loop
vertex 42.67 35.31 48.2
vertex 41.71 35.07 33.2
vertex 42.87 35.34 33.2
endloop
endfacet
facet normal -0.62 -0.785 -0.01
outer loop
vertex 43.81 34.41 48.2
vertex 42.67 35.31 48.2
vertex 42.87 35.34 33.2
endloop
endfacet
facet normal -0.834 -0.552 0.018
outer loop
vertex 43.85 33.86 33.2
vertex 43.81 34.41 48.2
vertex 42.87 35.34 33.2
endloop
endfacet
facet normal 0.919 -0.394 0.014
outer loop
vertex 41.71 35.07 33.2
vertex 41.3 34.65 48.2
vertex 41.17 33.81 33.2
endloop
endfacet
facet normal 0.637 0.771 0.026
outer loop
vertex 41.17 33.81 33.2
vertex 41.62 32.94 48.2
vertex 42.61 32.62 33.2
endloop
endfacet
facet normal -0.707 0.707 0.02
outer loop
vertex 43.85 33.86 33.2
vertex 42.61 32.62 33.2
vertex 43.28 32.87 48.2
endloop
endfacet
facet normal -0.001 -1 0.008
outer loop
vertex 44.62 30.66 33.2
vertex 135.46 30.61 33.2
vertex 44.82 30.78 48.2
endloop
endfacet
facet normal -0.002 -1 -0.001
outer loop
vertex 44.82 30.78 48.2
vertex 135.46 30.61 33.2
vertex 135.48 30.59 48.2
endloop
endfacet
facet normal 1 0 -0
outer loop
vertex 56.5 -29 48.2
vertex 56.5 3 48.2
vertex 56.5 -29 53.2
endloop
endfacet
facet normal 1 -0 0
outer loop
vertex 56.5 -29 53.2
vertex 56.5 3 48.2
vertex 56.5 3 53.2
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 56.5 3 48.2
vertex 123.5 3 48.2
vertex 56.5 3 53.2
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 56.5 3 53.2
vertex 123.5 3 48.2
vertex 123.5 3 53.2
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 123.5 3 48.2
vertex 123.5 -29 48.2
vertex 123.5 3 53.2
endloop
endfacet
facet normal -1 -0 0
outer loop
vertex 123.5 3 53.2
vertex 123.5 -29 48.2
vertex 123.5 -29 53.2
endloop
endfacet
facet normal 0 1 -0
outer loop
vertex 123.5 -29 48.2
vertex 56.5 -29 48.2
vertex 123.5 -29 53.2
endloop
endfacet
facet normal 0 1 -0
outer loop
vertex 123.5 -29 53.2
vertex 56.5 -29 48.2
vertex 56.5 -29 53.2
endloop
endfacet
facet normal 0.001 1 -0.004
outer loop
vertex 115.03 34.04 48.2
vertex 63.06 34.09 48.2
vertex 116.02 34.06 53.2
endloop
endfacet
facet normal -0.001 1 0.019
outer loop
vertex 116.02 34.06 53.2
vertex 63.06 34.09 48.2
vertex 68.11 34 53.2
endloop
endfacet
facet normal 0.037 0.999 -0.02
outer loop
vertex 68.11 34 53.2
vertex 63.06 34.09 48.2
vertex 59.84 34.31 53.2
endloop
endfacet
facet normal 0.138 0.989 0.046
outer loop
vertex 59.84 34.31 53.2
vertex 63.06 34.09 48.2
vertex 50.77 35.81 48.2
endloop
endfacet
facet normal 0.182 0.983 -0.035
outer loop
vertex 59.84 34.31 53.2
vertex 50.77 35.81 48.2
vertex 48.55 36.4 53.2
endloop
endfacet
facet normal 0.237 0.972 -0.01
outer loop
vertex 48.55 36.4 53.2
vertex 50.77 35.81 48.2
vertex 41.53 38.11 53.2
endloop
endfacet
facet normal 0.263 0.964 0.043
outer loop
vertex 41.53 38.11 53.2
vertex 50.77 35.81 48.2
vertex 42.53 38.06 48.2
endloop
endfacet
facet normal -0.949 -0.306 -0.073
outer loop
vertex 38.35 -34.89 53.2
vertex 38.44 -33.97 48.2
vertex 39.23 -36.42 48.2
endloop
endfacet
facet normal -0.688 -0.719 0.099
outer loop
vertex 38.35 -34.89 53.2
vertex 39.23 -36.42 48.2
vertex 41.76 -38.15 53.2
endloop
endfacet
facet normal -0.526 -0.85 -0.028
outer loop
vertex 41.76 -38.15 53.2
vertex 39.23 -36.42 48.2
vertex 41.98 -38.12 48.2
endloop
endfacet
facet normal -0.993 0.113 -0.019
outer loop
vertex 42.43 -12.44 53.2
vertex 42.41 -13.44 48.2
vertex 41.2 -23.27 53.2
endloop
endfacet
facet normal -0.99 0.139 0.033
outer loop
vertex 41.2 -23.27 53.2
vertex 42.41 -13.44 48.2
vertex 40.69 -25.73 48.2
endloop
endfacet
facet normal -0.971 0.238 -0.018
outer loop
vertex 41.2 -23.27 53.2
vertex 40.69 -25.73 48.2
vertex 38.35 -34.89 53.2
endloop
endfacet
facet normal -0.964 0.263 0.031
outer loop
vertex 38.35 -34.89 53.2
vertex 40.69 -25.73 48.2
vertex 38.44 -33.97 48.2
endloop
endfacet
facet normal -1 -0.002 0.015
outer loop
vertex 42.36 14.28 48.2
vertex 42.41 -13.44 48.2
vertex 42.44 12.52 53.2
endloop
endfacet
facet normal -1 0 0.004
outer loop
vertex 42.44 12.52 53.2
vertex 42.41 -13.44 48.2
vertex 42.43 -12.44 53.2
endloop
endfacet
facet normal -0.97 -0.243 0.021
outer loop
vertex 38.4 34.87 53.2
vertex 38.38 34.52 48.2
vertex 40.92 24.81 53.2
endloop
endfacet
facet normal -0.967 -0.253 0
outer loop
vertex 40.92 24.81 53.2
vertex 38.38 34.52 48.2
vertex 40.59 26.07 48.2
endloop
endfacet
facet normal -0.989 -0.148 0.028
outer loop
vertex 40.92 24.81 53.2
vertex 40.59 26.07 48.2
vertex 42.36 14.28 48.2
endloop
endfacet
facet normal -0.992 -0.123 -0.027
outer loop
vertex 40.92 24.81 53.2
vertex 42.36 14.28 48.2
vertex 42.44 12.52 53.2
endloop
endfacet
facet normal -0.306 0.949 -0.071
outer loop
vertex 41.53 38.11 53.2
vertex 42.53 38.06 48.2
vertex 40.08 37.27 48.2
endloop
endfacet
facet normal -0.716 0.692 0.091
outer loop
vertex 41.53 38.11 53.2
vertex 40.08 37.27 48.2
vertex 38.4 34.87 53.2
endloop
endfacet
facet normal -0.85 0.526 -0.033
outer loop
vertex 38.4 34.87 53.2
vertex 40.08 37.27 48.2
vertex 38.38 34.52 48.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 56.5 3 53.2
vertex 42.43 -12.44 53.2
vertex 56.5 -29 53.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 123.5 3 53.2
vertex 90.92 14.86 53.2
vertex 56.5 3 53.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 56.5 3 53.2
vertex 90.92 14.86 53.2
vertex 87.37 15 53.2
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex 123.5 -29 53.2
vertex 137.65 -29.87 53.2
vertex 123.5 3 53.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 123.5 3 53.2
vertex 137.65 -29.87 53.2
vertex 137.91 29.89 53.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 123.5 3 53.2
vertex 137.91 29.89 53.2
vertex 103.17 22.07 53.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 103.17 22.07 53.2
vertex 137.91 29.89 53.2
vertex 116.02 34.06 53.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 103.17 22.07 53.2
vertex 116.02 34.06 53.2
vertex 101.72 23.15 53.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 101.72 23.15 53.2
vertex 116.02 34.06 53.2
vertex 95.29 24.82 53.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 101.72 23.15 53.2
vertex 95.29 24.82 53.2
vertex 99.48 23.19 53.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 99.48 23.19 53.2
vertex 95.29 24.82 53.2
vertex 96.77 23.67 53.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 99.48 23.19 53.2
vertex 96.77 23.67 53.2
vertex 97.95 22.2 53.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 97.95 22.2 53.2
vertex 96.77 23.67 53.2
vertex 96.63 20.62 53.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 97.95 22.2 53.2
vertex 96.63 20.62 53.2
vertex 97.63 19.95 53.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 56.5 -29 53.2
vertex 121.53 -34.37 53.2
vertex 123.5 -29 53.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 141.5 -33.12 53.2
vertex 138.8 -33.61 53.2
vertex 140.86 -36.39 53.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 140.86 -36.39 53.2
vertex 138.8 -33.61 53.2
vertex 138.48 -34.93 53.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 140.86 -36.39 53.2
vertex 138.48 -34.93 53.2
vertex 137.78 -38.12 53.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 137.78 -38.12 53.2
vertex 138.48 -34.93 53.2
vertex 137.07 -35.31 53.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 137.78 -38.12 53.2
vertex 137.07 -35.31 53.2
vertex 136.1 -33.92 53.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 137.78 -38.12 53.2
vertex 136.1 -33.92 53.2
vertex 121.53 -34.37 53.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 137.46 -32.57 53.2
vertex 137.65 -29.87 53.2
vertex 136.1 -33.92 53.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 136.1 -33.92 53.2
vertex 137.65 -29.87 53.2
vertex 123.5 -29 53.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 136.1 -33.92 53.2
vertex 123.5 -29 53.2
vertex 121.53 -34.37 53.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 137.65 -29.87 53.2
vertex 137.46 -32.57 53.2
vertex 140.22 -31.02 53.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 140.22 -31.02 53.2
vertex 137.46 -32.57 53.2
vertex 141.5 -33.12 53.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 141.5 -33.12 53.2
vertex 137.46 -32.57 53.2
vertex 138.8 -33.61 53.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 43.75 34.63 53.2
vertex 48.55 36.4 53.2
vertex 42.58 35.32 53.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 42.58 35.32 53.2
vertex 48.55 36.4 53.2
vertex 41.53 38.11 53.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 43.75 34.63 53.2
vertex 43.34 32.88 53.2
vertex 48.55 36.4 53.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 48.55 36.4 53.2
vertex 43.34 32.88 53.2
vertex 59.84 34.31 53.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 59.84 34.31 53.2
vertex 43.34 32.88 53.2
vertex 40.92 24.81 53.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 40.92 24.81 53.2
vertex 43.34 32.88 53.2
vertex 41.43 33.05 53.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 40.92 24.81 53.2
vertex 41.43 33.05 53.2
vertex 38.4 34.87 53.2
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex 38.4 34.87 53.2
vertex 41.43 33.05 53.2
vertex 41.42 34.86 53.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 38.4 34.87 53.2
vertex 41.42 34.86 53.2
vertex 41.53 38.11 53.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 41.53 38.11 53.2
vertex 41.42 34.86 53.2
vertex 42.58 35.32 53.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 138.85 33.92 53.2
vertex 141.45 35 53.2
vertex 138.25 35.13 53.2
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex 138.25 35.13 53.2
vertex 141.45 35 53.2
vertex 139.81 37.39 53.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 141.45 35 53.2
vertex 138.85 33.92 53.2
vertex 141.06 31.91 53.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 141.06 31.91 53.2
vertex 138.85 33.92 53.2
vertex 137.9 32.66 53.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 141.06 31.91 53.2
vertex 137.9 32.66 53.2
vertex 137.91 29.89 53.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 137.9 32.66 53.2
vertex 136.25 33.37 53.2
vertex 137.91 29.89 53.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 137.91 29.89 53.2
vertex 136.25 33.37 53.2
vertex 128.31 35.58 53.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 128.31 35.58 53.2
vertex 136.25 33.37 53.2
vertex 136.66 35.12 53.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 128.31 35.58 53.2
vertex 136.66 35.12 53.2
vertex 137.28 38.04 53.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 137.28 38.04 53.2
vertex 136.66 35.12 53.2
vertex 139.81 37.39 53.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 139.81 37.39 53.2
vertex 136.66 35.12 53.2
vertex 138.25 35.13 53.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 43.86 -34.32 53.2
vertex 41.76 -38.15 53.2
vertex 59.33 -34.29 53.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 43.86 -34.32 53.2
vertex 59.33 -34.29 53.2
vertex 43.25 -32.87 53.2
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex 43.25 -32.87 53.2
vertex 59.33 -34.29 53.2
vertex 56.5 -29 53.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 43.25 -32.87 53.2
vertex 56.5 -29 53.2
vertex 41.2 -23.27 53.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 43.25 -32.87 53.2
vertex 41.2 -23.27 53.2
vertex 41.66 -32.88 53.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 41.66 -32.88 53.2
vertex 41.2 -23.27 53.2
vertex 38.35 -34.89 53.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 41.66 -32.88 53.2
vertex 38.35 -34.89 53.2
vertex 41.29 -34.75 53.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 43.86 -34.32 53.2
vertex 42.77 -35.31 53.2
vertex 41.76 -38.15 53.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 41.76 -38.15 53.2
vertex 42.77 -35.31 53.2
vertex 41.29 -34.75 53.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 41.76 -38.15 53.2
vertex 41.29 -34.75 53.2
vertex 38.35 -34.89 53.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 56.5 -29 53.2
vertex 59.33 -34.29 53.2
vertex 121.53 -34.37 53.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 137.91 29.89 53.2
vertex 128.31 35.58 53.2
vertex 116.02 34.06 53.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 68.11 34 53.2
vertex 90.66 24.93 53.2
vertex 116.02 34.06 53.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 116.02 34.06 53.2
vertex 90.66 24.93 53.2
vertex 95.29 24.82 53.2
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex 59.84 34.31 53.2
vertex 74.06 24.84 53.2
vertex 68.11 34 53.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 68.11 34 53.2
vertex 74.06 24.84 53.2
vertex 76.66 24.85 53.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 68.11 34 53.2
vertex 76.66 24.85 53.2
vertex 80.72 25.16 53.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 80.72 25.16 53.2
vertex 76.66 24.85 53.2
vertex 77.66 24.02 53.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 77.66 24.02 53.2
vertex 76.66 24.85 53.2
vertex 77.86 20.4 53.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 77.86 20.4 53.2
vertex 76.66 24.85 53.2
vertex 76.69 14.85 53.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 77.86 20.4 53.2
vertex 76.69 14.85 53.2
vertex 77.58 18.43 53.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 77.58 18.43 53.2
vertex 76.69 14.85 53.2
vertex 77.8 15.74 53.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 77.8 15.74 53.2
vertex 76.69 14.85 53.2
vertex 80.59 14.54 53.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 80.59 14.54 53.2
vertex 76.69 14.85 53.2
vertex 56.5 3 53.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 80.59 14.54 53.2
vertex 56.5 3 53.2
vertex 84.27 14.87 53.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 80.59 14.54 53.2
vertex 84.27 14.87 53.2
vertex 83.19 15.62 53.2
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex 83.19 15.62 53.2
vertex 84.27 14.87 53.2
vertex 83.3 19.3 53.2
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex 83.3 19.3 53.2
vertex 84.27 14.87 53.2
vertex 84.24 24.87 53.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 83.3 19.3 53.2
vertex 84.24 24.87 53.2
vertex 83.23 21.84 53.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 83.3 19.3 53.2
vertex 83.23 21.84 53.2
vertex 80.2 21.64 53.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 80.2 21.64 53.2
vertex 80.71 23.28 53.2
vertex 80.01 23.21 53.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 80.01 23.21 53.2
vertex 80.71 23.28 53.2
vertex 80.29 23.36 53.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 74.06 24.84 53.2
vertex 59.84 34.31 53.2
vertex 40.92 24.81 53.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 74.06 24.84 53.2
vertex 40.92 24.81 53.2
vertex 74.09 14.84 53.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 74.09 14.84 53.2
vertex 40.92 24.81 53.2
vertex 42.44 12.52 53.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 74.09 14.84 53.2
vertex 42.44 12.52 53.2
vertex 56.5 3 53.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 56.5 3 53.2
vertex 42.44 12.52 53.2
vertex 42.43 -12.44 53.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 42.43 -12.44 53.2
vertex 41.2 -23.27 53.2
vertex 56.5 -29 53.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 76.69 14.85 53.2
vertex 74.09 14.84 53.2
vertex 56.5 3 53.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 100.03 21.56 53.2
vertex 100.74 21.59 53.2
vertex 100.58 21.75 53.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 100.03 21.56 53.2
vertex 100.58 21.75 53.2
vertex 100.53 21.78 53.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 100.74 21.59 53.2
vertex 100.03 21.56 53.2
vertex 100.79 20.32 53.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 100.79 20.32 53.2
vertex 100.03 21.56 53.2
vertex 100.11 19.78 53.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 100.79 20.32 53.2
vertex 100.11 19.78 53.2
vertex 100.68 20.05 53.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 100.79 20.32 53.2
vertex 100.68 20.05 53.2
vertex 100.72 20.09 53.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 97.63 19.95 53.2
vertex 96.63 20.62 53.2
vertex 95.88 20.1 53.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 103.17 22.07 53.2
vertex 103.31 14.92 53.2
vertex 123.5 3 53.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 123.5 3 53.2
vertex 103.31 14.92 53.2
vertex 100.45 14.89 53.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 123.5 3 53.2
vertex 100.45 14.89 53.2
vertex 97.85 15.32 53.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 123.5 3 53.2
vertex 97.85 15.32 53.2
vertex 94.19 14.89 53.2
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex 96.82 18.96 53.2
vertex 97.85 15.32 53.2
vertex 97.78 18.47 53.2
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex 96.82 18.96 53.2
vertex 97.78 18.47 53.2
vertex 97.63 19.95 53.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 96.82 18.96 53.2
vertex 97.63 19.95 53.2
vertex 95.88 20.1 53.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 97.78 18.47 53.2
vertex 100.11 19.78 53.2
vertex 97.63 19.95 53.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 100.53 21.78 53.2
vertex 100.49 21.79 53.2
vertex 100.03 21.56 53.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 100.03 21.56 53.2
vertex 100.49 21.79 53.2
vertex 100.38 21.81 53.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 100.03 21.56 53.2
vertex 100.38 21.81 53.2
vertex 100.27 21.79 53.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 100.03 21.56 53.2
vertex 100.27 21.79 53.2
vertex 100.1 21.69 53.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 100.1 21.69 53.2
vertex 100.27 21.79 53.2
vertex 100.11 21.71 53.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 100.13 21.72 53.2
vertex 100.27 21.79 53.2
vertex 100.14 21.74 53.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 100.14 21.74 53.2
vertex 100.27 21.79 53.2
vertex 100.16 21.75 53.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 100.16 21.75 53.2
vertex 100.27 21.79 53.2
vertex 100.18 21.76 53.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 100.18 21.76 53.2
vertex 100.27 21.79 53.2
vertex 100.22 21.78 53.2
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex 90.92 14.86 53.2
vertex 123.5 3 53.2
vertex 94.19 14.89 53.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 90.66 24.93 53.2
vertex 88.96 20.36 53.2
vertex 90.92 14.86 53.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 94.19 14.89 53.2
vertex 94.41 19 53.2
vertex 93.92 19.42 53.2
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex 93.92 19.42 53.2
vertex 94.41 19 53.2
vertex 94.31 19.21 53.2
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex 93.92 19.42 53.2
vertex 94.31 19.21 53.2
vertex 94.27 19.26 53.2
endloop
endfacet
facet normal -0 -0 -1
outer loop
vertex 94.27 19.26 53.2
vertex 94.31 19.21 53.2
vertex 94.29 19.23 53.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 87.2 24.8 53.2
vertex 68.11 34 53.2
vertex 84.24 24.87 53.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 84.24 24.87 53.2
vertex 68.11 34 53.2
vertex 80.72 25.16 53.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 87.2 24.8 53.2
vertex 90.66 24.93 53.2
vertex 68.11 34 53.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 87.37 15 53.2
vertex 84.27 14.87 53.2
vertex 56.5 3 53.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 84.24 24.87 53.2
vertex 83 24.07 53.2
vertex 83.23 21.84 53.2
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex 80.29 23.36 53.2
vertex 80.71 23.28 53.2
vertex 80.5 23.37 53.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 80.29 23.36 53.2
vertex 80.5 23.37 53.2
vertex 80.45 23.37 53.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 80.45 23.37 53.2
vertex 80.4 23.37 53.2
vertex 80.29 23.36 53.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 80.29 23.36 53.2
vertex 80.4 23.37 53.2
vertex 80.34 23.37 53.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 80.77 18.33 53.2
vertex 77.86 20.4 53.2
vertex 77.58 18.43 53.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 80.77 18.33 53.2
vertex 80.07 16.48 53.2
vertex 80.85 16.49 53.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 80.07 16.48 53.2
vertex 80.29 16.36 53.2
vertex 80.85 16.49 53.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 80.85 16.49 53.2
vertex 80.29 16.36 53.2
vertex 80.35 16.35 53.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 80.85 16.49 53.2
vertex 80.35 16.35 53.2
vertex 80.41 16.34 53.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 80.41 16.34 53.2
vertex 80.47 16.34 53.2
vertex 80.85 16.49 53.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 80.85 16.49 53.2
vertex 80.47 16.34 53.2
vertex 80.53 16.34 53.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 84.24 24.87 53.2
vertex 80.72 25.16 53.2
vertex 83 24.07 53.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 94.32 23.02 53.2
vertex 93.86 20.92 53.2
vertex 94.41 21.44 53.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 94.41 21.44 53.2
vertex 93.86 20.92 53.2
vertex 94.28 21.09 53.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 94.41 21.44 53.2
vertex 94.28 21.09 53.2
vertex 94.3 21.12 53.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 94.3 21.12 53.2
vertex 94.31 21.14 53.2
vertex 94.41 21.44 53.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 94.41 21.44 53.2
vertex 94.31 21.14 53.2
vertex 94.33 21.17 53.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 94.41 21.44 53.2
vertex 94.33 21.17 53.2
vertex 94.39 21.33 53.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 100.76 16.4 53.2
vertex 100.77 16.46 53.2
vertex 100.74 16.36 53.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 100.74 16.36 53.2
vertex 100.77 16.46 53.2
vertex 100.78 16.53 53.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 100.74 16.36 53.2
vertex 100.78 16.53 53.2
vertex 100.72 16.32 53.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 100.72 16.32 53.2
vertex 100.78 16.53 53.2
vertex 100.71 16.31 53.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 100.71 16.31 53.2
vertex 100.78 16.53 53.2
vertex 100.81 16.8 53.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 100.71 16.31 53.2
vertex 100.81 16.8 53.2
vertex 100.41 16.16 53.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 100.41 16.16 53.2
vertex 100.81 16.8 53.2
vertex 100.02 18.08 53.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 100.41 16.16 53.2
vertex 100.02 18.08 53.2
vertex 100.07 16.52 53.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 100.41 16.16 53.2
vertex 100.07 16.52 53.2
vertex 100.08 16.45 53.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 100.08 16.45 53.2
vertex 100.1 16.4 53.2
vertex 100.41 16.16 53.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 74.06 24.84 50.2
vertex 74.09 14.84 50.2
vertex 76.66 24.85 50.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 76.66 24.85 50.2
vertex 74.09 14.84 50.2
vertex 76.69 14.85 50.2
endloop
endfacet
facet normal 0.004 -1 0
outer loop
vertex 76.66 24.85 53.2
vertex 74.06 24.84 53.2
vertex 76.66 24.85 50.2
endloop
endfacet
facet normal 0.004 -1 0
outer loop
vertex 76.66 24.85 50.2
vertex 74.06 24.84 53.2
vertex 74.06 24.84 50.2
endloop
endfacet
facet normal -1 -0.003 0
outer loop
vertex 76.69 14.85 53.2
vertex 76.66 24.85 53.2
vertex 76.69 14.85 50.2
endloop
endfacet
facet normal -1 -0.003 -0
outer loop
vertex 76.69 14.85 50.2
vertex 76.66 24.85 53.2
vertex 76.66 24.85 50.2
endloop
endfacet
facet normal -0.004 1 0
outer loop
vertex 74.09 14.84 53.2
vertex 76.69 14.85 53.2
vertex 74.09 14.84 50.2
endloop
endfacet
facet normal -0.004 1 0
outer loop
vertex 74.09 14.84 50.2
vertex 76.69 14.85 53.2
vertex 76.69 14.85 50.2
endloop
endfacet
facet normal 1 0.003 0
outer loop
vertex 74.06 24.84 53.2
vertex 74.09 14.84 53.2
vertex 74.06 24.84 50.2
endloop
endfacet
facet normal 1 0.003 0
outer loop
vertex 74.06 24.84 50.2
vertex 74.09 14.84 53.2
vertex 74.09 14.84 50.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 97.57 20.02 50.2
vertex 99.9 20.73 50.2
vertex 97.83 21.8 50.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 97.83 21.8 50.2
vertex 99.9 20.73 50.2
vertex 100.08 21.66 50.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 100.08 21.66 50.2
vertex 100.09 21.67 50.2
vertex 97.83 21.8 50.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 97.83 21.8 50.2
vertex 100.09 21.67 50.2
vertex 100.1 21.69 50.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 97.83 21.8 50.2
vertex 100.1 21.69 50.2
vertex 100.11 21.71 50.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 100.11 21.71 50.2
vertex 100.13 21.72 50.2
vertex 97.83 21.8 50.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 97.83 21.8 50.2
vertex 100.13 21.72 50.2
vertex 100.14 21.74 50.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 97.83 21.8 50.2
vertex 100.14 21.74 50.2
vertex 100.21 21.78 50.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 100.21 21.78 50.2
vertex 100.35 21.8 50.2
vertex 97.83 21.8 50.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 97.83 21.8 50.2
vertex 100.35 21.8 50.2
vertex 98.56 22.9 50.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 98.56 22.9 50.2
vertex 100.35 21.8 50.2
vertex 100.48 23.26 50.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 100.48 23.26 50.2
vertex 100.35 21.8 50.2
vertex 100.44 21.8 50.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 100.48 23.26 50.2
vertex 100.44 21.8 50.2
vertex 100.49 21.79 50.2
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex 100.49 21.79 50.2
vertex 100.53 21.78 50.2
vertex 100.48 23.26 50.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 100.48 23.26 50.2
vertex 100.53 21.78 50.2
vertex 101.98 23.1 50.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 101.98 23.1 50.2
vertex 100.53 21.78 50.2
vertex 100.87 21.34 50.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 101.98 23.1 50.2
vertex 100.87 21.34 50.2
vertex 103.2 21.86 50.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 103.2 21.86 50.2
vertex 100.87 21.34 50.2
vertex 100.81 18.81 50.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 103.2 21.86 50.2
vertex 100.81 18.81 50.2
vertex 100.81 16.77 50.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 100.81 18.81 50.2
vertex 100.87 21.34 50.2
vertex 100.72 20.09 50.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 100.81 18.81 50.2
vertex 100.72 20.09 50.2
vertex 100.71 20.08 50.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 100.71 20.08 50.2
vertex 100.7 20.07 50.2
vertex 100.81 18.81 50.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 100.81 18.81 50.2
vertex 100.7 20.07 50.2
vertex 100.47 19.89 50.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 100.81 18.81 50.2
vertex 100.47 19.89 50.2
vertex 100.01 18.05 50.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 100.47 19.89 50.2
vertex 97.82 18.64 50.2
vertex 100.01 18.05 50.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 100.01 18.05 50.2
vertex 97.82 18.64 50.2
vertex 97.89 15.32 50.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 100.01 18.05 50.2
vertex 97.89 15.32 50.2
vertex 99.11 14.78 50.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 100.01 18.05 50.2
vertex 99.11 14.78 50.2
vertex 100.07 16.52 50.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 100.07 16.52 50.2
vertex 99.11 14.78 50.2
vertex 100.08 16.45 50.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 100.08 16.45 50.2
vertex 99.11 14.78 50.2
vertex 99.43 14.76 50.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 100.08 16.45 50.2
vertex 99.43 14.76 50.2
vertex 100.1 16.4 50.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 100.1 16.4 50.2
vertex 99.43 14.76 50.2
vertex 99.68 14.77 50.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 100.1 16.4 50.2
vertex 99.68 14.77 50.2
vertex 100.14 16.34 50.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 100.14 16.34 50.2
vertex 99.68 14.77 50.2
vertex 100.42 15.01 50.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 100.14 16.34 50.2
vertex 100.42 15.01 50.2
vertex 100.55 16.18 50.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 100.55 16.18 50.2
vertex 100.42 15.01 50.2
vertex 100.88 15.64 50.2
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex 100.55 16.18 50.2
vertex 100.88 15.64 50.2
vertex 100.74 16.36 50.2
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex 100.74 16.36 50.2
vertex 100.88 15.64 50.2
vertex 100.76 16.4 50.2
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex 100.76 16.4 50.2
vertex 100.88 15.64 50.2
vertex 100.77 16.46 50.2
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex 100.77 16.46 50.2
vertex 100.88 15.64 50.2
vertex 100.78 16.53 50.2
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex 100.78 16.53 50.2
vertex 100.88 15.64 50.2
vertex 100.81 16.77 50.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 100.81 16.77 50.2
vertex 100.88 15.64 50.2
vertex 103.31 14.92 50.2
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex 100.81 16.77 50.2
vertex 103.31 14.92 50.2
vertex 103.2 21.86 50.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 100.88 15.64 50.2
vertex 100.89 14.91 50.2
vertex 103.31 14.92 50.2
endloop
endfacet
facet normal -0.997 -0.045 0.056
outer loop
vertex 100.11 19.78 53.2
vertex 100.03 21.56 53.2
vertex 99.9 20.73 50.2
endloop
endfacet
facet normal 0.068 0.997 0.022
outer loop
vertex 97.63 19.95 53.2
vertex 100.11 19.78 53.2
vertex 97.57 20.02 50.2
endloop
endfacet
facet normal -0.277 0.91 0.308
outer loop
vertex 97.57 20.02 50.2
vertex 100.11 19.78 53.2
vertex 99.9 20.73 50.2
endloop
endfacet
facet normal 0.833 -0.553 0.04
outer loop
vertex 98.56 22.9 50.2
vertex 97.95 22.2 53.2
vertex 97.83 21.8 50.2
endloop
endfacet
facet normal 0.989 -0.145 -0.02
outer loop
vertex 97.83 21.8 50.2
vertex 97.95 22.2 53.2
vertex 97.57 20.02 50.2
endloop
endfacet
facet normal 0.99 -0.141 -0.023
outer loop
vertex 97.57 20.02 50.2
vertex 97.95 22.2 53.2
vertex 97.63 19.95 53.2
endloop
endfacet
facet normal 0.541 -0.837 -0.085
outer loop
vertex 99.48 23.19 53.2
vertex 97.95 22.2 53.2
vertex 98.56 22.9 50.2
endloop
endfacet
facet normal 0.184 -0.982 0.038
outer loop
vertex 100.48 23.26 50.2
vertex 99.48 23.19 53.2
vertex 98.56 22.9 50.2
endloop
endfacet
facet normal -0.597 -0.801 -0.038
outer loop
vertex 103.17 22.07 53.2
vertex 101.72 23.15 53.2
vertex 101.98 23.1 50.2
endloop
endfacet
facet normal -0.018 -1 0.015
outer loop
vertex 101.98 23.1 50.2
vertex 101.72 23.15 53.2
vertex 99.48 23.19 53.2
endloop
endfacet
facet normal -0.106 -0.993 -0.058
outer loop
vertex 101.98 23.1 50.2
vertex 99.48 23.19 53.2
vertex 100.48 23.26 50.2
endloop
endfacet
facet normal -0.712 -0.701 0.042
outer loop
vertex 103.2 21.86 50.2
vertex 103.17 22.07 53.2
vertex 101.98 23.1 50.2
endloop
endfacet
facet normal -1 -0.02 0
outer loop
vertex 103.31 14.92 53.2
vertex 103.17 22.07 53.2
vertex 103.31 14.92 50.2
endloop
endfacet
facet normal -1 -0.016 -0.009
outer loop
vertex 103.31 14.92 50.2
vertex 103.17 22.07 53.2
vertex 103.2 21.86 50.2
endloop
endfacet
facet normal -0.01 1 0.005
outer loop
vertex 100.45 14.89 53.2
vertex 103.31 14.92 53.2
vertex 100.89 14.91 50.2
endloop
endfacet
facet normal -0.004 1 0
outer loop
vertex 100.89 14.91 50.2
vertex 103.31 14.92 53.2
vertex 103.31 14.92 50.2
endloop
endfacet
facet normal 0.989 0.014 0.145
outer loop
vertex 100.88 15.64 50.2
vertex 100.45 14.89 53.2
vertex 100.89 14.91 50.2
endloop
endfacet
facet normal -0.807 0.589 0.032
outer loop
vertex 100.42 15.01 50.2
vertex 100.45 14.89 53.2
vertex 100.88 15.64 50.2
endloop
endfacet
facet normal -0.04 0.999 -0.03
outer loop
vertex 99.43 14.76 50.2
vertex 100.45 14.89 53.2
vertex 99.68 14.77 50.2
endloop
endfacet
facet normal -0.308 0.95 0.041
outer loop
vertex 99.68 14.77 50.2
vertex 100.45 14.89 53.2
vertex 100.42 15.01 50.2
endloop
endfacet
facet normal 0.163 0.987 0.002
outer loop
vertex 97.89 15.32 50.2
vertex 97.85 15.32 53.2
vertex 100.45 14.89 53.2
endloop
endfacet
facet normal 0.396 0.894 -0.21
outer loop
vertex 97.89 15.32 50.2
vertex 100.45 14.89 53.2
vertex 99.11 14.78 50.2
endloop
endfacet
facet normal 0.062 0.996 -0.064
outer loop
vertex 99.11 14.78 50.2
vertex 100.45 14.89 53.2
vertex 99.43 14.76 50.2
endloop
endfacet
facet normal 1 0.022 0.015
outer loop
vertex 97.78 18.47 53.2
vertex 97.85 15.32 53.2
vertex 97.82 18.64 50.2
endloop
endfacet
facet normal 1 0.021 0.013
outer loop
vertex 97.82 18.64 50.2
vertex 97.85 15.32 53.2
vertex 97.89 15.32 50.2
endloop
endfacet
facet normal 0.427 -0.904 0.018
outer loop
vertex 100.47 19.89 50.2
vertex 100.11 19.78 53.2
vertex 97.82 18.64 50.2
endloop
endfacet
facet normal 0.49 -0.871 -0.043
outer loop
vertex 97.82 18.64 50.2
vertex 100.11 19.78 53.2
vertex 97.78 18.47 53.2
endloop
endfacet
facet normal 0.707 -0.707 0
outer loop
vertex 100.72 20.09 53.2
vertex 100.71 20.08 53.2
vertex 100.72 20.09 50.2
endloop
endfacet
facet normal 0.707 -0.707 0
outer loop
vertex 100.72 20.09 50.2
vertex 100.71 20.08 53.2
vertex 100.71 20.08 50.2
endloop
endfacet
facet normal 0.707 -0.707 0
outer loop
vertex 100.71 20.08 50.2
vertex 100.71 20.08 53.2
vertex 100.7 20.07 53.2
endloop
endfacet
facet normal 0.707 -0.707 0
outer loop
vertex 100.71 20.08 50.2
vertex 100.7 20.07 53.2
vertex 100.7 20.07 50.2
endloop
endfacet
facet normal 0.707 -0.707 0
outer loop
vertex 100.7 20.07 50.2
vertex 100.7 20.07 53.2
vertex 100.68 20.05 53.2
endloop
endfacet
facet normal 0.616 -0.788 -0.001
outer loop
vertex 100.7 20.07 50.2
vertex 100.68 20.05 53.2
vertex 100.47 19.89 50.2
endloop
endfacet
facet normal 0.428 -0.904 0.018
outer loop
vertex 100.47 19.89 50.2
vertex 100.68 20.05 53.2
vertex 100.11 19.78 53.2
endloop
endfacet
facet normal 0.954 -0.29 -0.073
outer loop
vertex 100.87 21.34 50.2
vertex 100.79 20.32 53.2
vertex 100.72 20.09 53.2
endloop
endfacet
facet normal 0.993 -0.119 0
outer loop
vertex 100.87 21.34 50.2
vertex 100.72 20.09 53.2
vertex 100.72 20.09 50.2
endloop
endfacet
facet normal 0.998 0.039 0.04
outer loop
vertex 100.87 21.34 50.2
vertex 100.74 21.59 53.2
vertex 100.79 20.32 53.2
endloop
endfacet
facet normal 0.067 0.998 -0.004
outer loop
vertex 100.35 21.8 50.2
vertex 100.38 21.81 53.2
vertex 100.44 21.8 51.7
endloop
endfacet
facet normal 0.179 0.984 0.001
outer loop
vertex 100.44 21.8 51.7
vertex 100.38 21.81 53.2
vertex 100.49 21.79 53.2
endloop
endfacet
facet normal 0.196 0.981 0
outer loop
vertex 100.44 21.8 51.7
vertex 100.49 21.79 53.2
vertex 100.49 21.79 51.7
endloop
endfacet
facet normal 0.243 0.97 -0
outer loop
vertex 100.49 21.79 51.7
vertex 100.49 21.79 53.2
vertex 100.53 21.78 53.2
endloop
endfacet
facet normal 0.243 0.97 0
outer loop
vertex 100.49 21.79 51.7
vertex 100.53 21.78 53.2
vertex 100.53 21.78 51.7
endloop
endfacet
facet normal 0.514 0.857 -0
outer loop
vertex 100.53 21.78 51.7
vertex 100.53 21.78 53.2
vertex 100.58 21.75 53.2
endloop
endfacet
facet normal 0.514 0.857 0
outer loop
vertex 100.53 21.78 51.7
vertex 100.58 21.75 53.2
vertex 100.58 21.75 51.7
endloop
endfacet
facet normal 0.707 0.707 -0
outer loop
vertex 100.58 21.75 51.7
vertex 100.58 21.75 53.2
vertex 100.74 21.59 53.2
endloop
endfacet
facet normal 0.785 0.62 -0.018
outer loop
vertex 100.74 21.59 53.2
vertex 100.87 21.34 50.2
vertex 100.58 21.75 51.7
endloop
endfacet
facet normal 0.791 0.611 -0.014
outer loop
vertex 100.58 21.75 51.7
vertex 100.87 21.34 50.2
vertex 100.53 21.78 50.2
endloop
endfacet
facet normal 0.514 0.857 -0
outer loop
vertex 100.58 21.75 51.7
vertex 100.53 21.78 50.2
vertex 100.53 21.78 51.7
endloop
endfacet
facet normal 0.243 0.97 0
outer loop
vertex 100.53 21.78 51.7
vertex 100.53 21.78 50.2
vertex 100.49 21.79 50.2
endloop
endfacet
facet normal 0.243 0.97 -0
outer loop
vertex 100.53 21.78 51.7
vertex 100.49 21.79 50.2
vertex 100.49 21.79 51.7
endloop
endfacet
facet normal 0.196 0.981 0
outer loop
vertex 100.49 21.79 51.7
vertex 100.49 21.79 50.2
vertex 100.44 21.8 50.2
endloop
endfacet
facet normal 0.196 0.981 -0
outer loop
vertex 100.49 21.79 51.7
vertex 100.44 21.8 50.2
vertex 100.44 21.8 51.7
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 100.44 21.8 51.7
vertex 100.44 21.8 50.2
vertex 100.35 21.8 50.2
endloop
endfacet
facet normal -0.982 0.19 0
outer loop
vertex 99.9 20.73 50.2
vertex 100.08 21.66 50.95
vertex 100.08 21.66 50.2
endloop
endfacet
facet normal -0.707 0.707 0
outer loop
vertex 100.08 21.66 50.2
vertex 100.08 21.66 50.95
vertex 100.09 21.67 50.95
endloop
endfacet
facet normal -0.707 0.707 0
outer loop
vertex 100.08 21.66 50.2
vertex 100.09 21.67 50.95
vertex 100.09 21.67 50.2
endloop
endfacet
facet normal -0.894 0.447 0
outer loop
vertex 100.09 21.67 50.2
vertex 100.09 21.67 50.95
vertex 100.1 21.69 50.95
endloop
endfacet
facet normal -0.894 0.447 0
outer loop
vertex 100.09 21.67 50.2
vertex 100.1 21.69 50.95
vertex 100.1 21.69 50.2
endloop
endfacet
facet normal -0.894 0.447 0
outer loop
vertex 100.1 21.69 50.2
vertex 100.1 21.69 50.95
vertex 100.11 21.71 50.95
endloop
endfacet
facet normal -0.894 0.447 0
outer loop
vertex 100.1 21.69 50.2
vertex 100.11 21.71 50.95
vertex 100.11 21.71 50.2
endloop
endfacet
facet normal -0.447 0.894 0
outer loop
vertex 100.11 21.71 50.2
vertex 100.11 21.71 50.95
vertex 100.13 21.72 50.95
endloop
endfacet
facet normal -0.447 0.894 0
outer loop
vertex 100.11 21.71 50.2
vertex 100.13 21.72 50.95
vertex 100.13 21.72 50.2
endloop
endfacet
facet normal -0.894 0.447 0
outer loop
vertex 100.13 21.72 50.2
vertex 100.13 21.72 50.95
vertex 100.14 21.74 50.95
endloop
endfacet
facet normal -0.894 0.447 0
outer loop
vertex 100.13 21.72 50.2
vertex 100.14 21.74 50.95
vertex 100.14 21.74 50.2
endloop
endfacet
facet normal -0.447 0.894 0
outer loop
vertex 100.14 21.74 50.2
vertex 100.14 21.74 50.95
vertex 100.16 21.75 50.95
endloop
endfacet
facet normal -0.496 0.868 0.002
outer loop
vertex 100.14 21.74 50.2
vertex 100.16 21.75 50.95
vertex 100.21 21.78 50.2
endloop
endfacet
facet normal -0.464 0.886 0.004
outer loop
vertex 100.21 21.78 50.2
vertex 100.16 21.75 50.95
vertex 100.2 21.77 51.14
endloop
endfacet
facet normal -0.337 0.942 0.006
outer loop
vertex 100.21 21.78 50.2
vertex 100.2 21.77 51.14
vertex 100.3 21.8 51.98
endloop
endfacet
facet normal -0.141 0.99 -0.004
outer loop
vertex 100.21 21.78 50.2
vertex 100.3 21.8 51.98
vertex 100.35 21.8 50.2
endloop
endfacet
facet normal -0.087 0.996 -0.002
outer loop
vertex 100.35 21.8 50.2
vertex 100.3 21.8 51.98
vertex 100.38 21.81 53.2
endloop
endfacet
facet normal -0.179 0.984 0.004
outer loop
vertex 100.38 21.81 53.2
vertex 100.3 21.8 51.98
vertex 100.27 21.79 53.2
endloop
endfacet
facet normal -0.23 0.973 0.002
outer loop
vertex 100.27 21.79 53.2
vertex 100.3 21.8 51.98
vertex 100.22 21.78 52.45
endloop
endfacet
facet normal -0.196 0.981 0
outer loop
vertex 100.27 21.79 53.2
vertex 100.22 21.78 52.45
vertex 100.22 21.78 53.2
endloop
endfacet
facet normal -0.447 0.894 0
outer loop
vertex 100.22 21.78 53.2
vertex 100.22 21.78 52.45
vertex 100.18 21.76 52.45
endloop
endfacet
facet normal -0.447 0.894 0
outer loop
vertex 100.22 21.78 53.2
vertex 100.18 21.76 52.45
vertex 100.18 21.76 53.2
endloop
endfacet
facet normal -0.447 0.894 0
outer loop
vertex 100.18 21.76 53.2
vertex 100.18 21.76 52.45
vertex 100.16 21.75 52.45
endloop
endfacet
facet normal -0.447 0.894 0
outer loop
vertex 100.18 21.76 53.2
vertex 100.16 21.75 52.45
vertex 100.16 21.75 53.2
endloop
endfacet
facet normal -0.447 0.894 0
outer loop
vertex 100.16 21.75 53.2
vertex 100.16 21.75 52.45
vertex 100.14 21.74 52.45
endloop
endfacet
facet normal -0.447 0.894 0
outer loop
vertex 100.16 21.75 53.2
vertex 100.14 21.74 52.45
vertex 100.14 21.74 53.2
endloop
endfacet
facet normal -0.894 0.447 0
outer loop
vertex 100.14 21.74 53.2
vertex 100.14 21.74 52.45
vertex 100.13 21.72 52.45
endloop
endfacet
facet normal -0.894 0.447 0
outer loop
vertex 100.14 21.74 53.2
vertex 100.13 21.72 52.45
vertex 100.13 21.72 53.2
endloop
endfacet
facet normal -0.447 0.894 0
outer loop
vertex 100.13 21.72 53.2
vertex 100.13 21.72 52.45
vertex 100.11 21.71 52.45
endloop
endfacet
facet normal -0.447 0.894 0
outer loop
vertex 100.13 21.72 53.2
vertex 100.11 21.71 52.45
vertex 100.11 21.71 53.2
endloop
endfacet
facet normal -0.894 0.447 0
outer loop
vertex 100.11 21.71 53.2
vertex 100.11 21.71 52.45
vertex 100.1 21.69 52.45
endloop
endfacet
facet normal -0.894 0.447 0
outer loop
vertex 100.11 21.71 53.2
vertex 100.1 21.69 52.45
vertex 100.1 21.69 53.2
endloop
endfacet
facet normal -0.88 0.474 0
outer loop
vertex 100.1 21.69 53.2
vertex 100.1 21.69 52.45
vertex 100.03 21.56 53.2
endloop
endfacet
facet normal -0.261 0.965 -0.003
outer loop
vertex 100.22 21.78 52.45
vertex 100.3 21.8 51.98
vertex 100.2 21.77 51.14
endloop
endfacet
facet normal -0.447 0.894 0
outer loop
vertex 100.18 21.76 52.45
vertex 100.22 21.78 52.45
vertex 100.18 21.76 51.7
endloop
endfacet
facet normal -0.447 0.894 -0
outer loop
vertex 100.18 21.76 51.7
vertex 100.22 21.78 52.45
vertex 100.2 21.77 51.14
endloop
endfacet
facet normal -0.447 0.894 0
outer loop
vertex 100.16 21.75 52.45
vertex 100.18 21.76 52.45
vertex 100.16 21.75 51.7
endloop
endfacet
facet normal -0.447 0.894 0
outer loop
vertex 100.16 21.75 51.7
vertex 100.18 21.76 52.45
vertex 100.18 21.76 51.7
endloop
endfacet
facet normal -0.447 0.894 0
outer loop
vertex 100.16 21.75 51.7
vertex 100.18 21.76 51.7
vertex 100.16 21.75 50.95
endloop
endfacet
facet normal -0.447 0.894 0
outer loop
vertex 100.16 21.75 50.95
vertex 100.18 21.76 51.7
vertex 100.2 21.77 51.14
endloop
endfacet
facet normal -0.447 0.894 0
outer loop
vertex 100.14 21.74 52.45
vertex 100.16 21.75 52.45
vertex 100.14 21.74 51.7
endloop
endfacet
facet normal -0.447 0.894 0
outer loop
vertex 100.14 21.74 51.7
vertex 100.16 21.75 52.45
vertex 100.16 21.75 51.7
endloop
endfacet
facet normal -0.447 0.894 0
outer loop
vertex 100.14 21.74 51.7
vertex 100.16 21.75 51.7
vertex 100.14 21.74 50.95
endloop
endfacet
facet normal -0.447 0.894 0
outer loop
vertex 100.14 21.74 50.95
vertex 100.16 21.75 51.7
vertex 100.16 21.75 50.95
endloop
endfacet
facet normal -0.894 0.447 0
outer loop
vertex 100.13 21.72 52.45
vertex 100.14 21.74 52.45
vertex 100.13 21.72 51.7
endloop
endfacet
facet normal -0.894 0.447 0
outer loop
vertex 100.13 21.72 51.7
vertex 100.14 21.74 52.45
vertex 100.14 21.74 51.7
endloop
endfacet
facet normal -0.894 0.447 0
outer loop
vertex 100.13 21.72 51.7
vertex 100.14 21.74 51.7
vertex 100.13 21.72 50.95
endloop
endfacet
facet normal -0.894 0.447 0
outer loop
vertex 100.13 21.72 50.95
vertex 100.14 21.74 51.7
vertex 100.14 21.74 50.95
endloop
endfacet
facet normal -0.447 0.894 0
outer loop
vertex 100.11 21.71 52.45
vertex 100.13 21.72 52.45
vertex 100.11 21.71 51.7
endloop
endfacet
facet normal -0.447 0.894 0
outer loop
vertex 100.11 21.71 51.7
vertex 100.13 21.72 52.45
vertex 100.13 21.72 51.7
endloop
endfacet
facet normal -0.447 0.894 0
outer loop
vertex 100.11 21.71 51.7
vertex 100.13 21.72 51.7
vertex 100.11 21.71 50.95
endloop
endfacet
facet normal -0.447 0.894 0
outer loop
vertex 100.11 21.71 50.95
vertex 100.13 21.72 51.7
vertex 100.13 21.72 50.95
endloop
endfacet
facet normal -0.894 0.447 0
outer loop
vertex 100.1 21.69 52.45
vertex 100.11 21.71 52.45
vertex 100.1 21.69 51.7
endloop
endfacet
facet normal -0.894 0.447 0
outer loop
vertex 100.1 21.69 51.7
vertex 100.11 21.71 52.45
vertex 100.11 21.71 51.7
endloop
endfacet
facet normal -0.894 0.447 0
outer loop
vertex 100.1 21.69 51.7
vertex 100.11 21.71 51.7
vertex 100.1 21.69 50.95
endloop
endfacet
facet normal -0.894 0.447 0
outer loop
vertex 100.1 21.69 50.95
vertex 100.11 21.71 51.7
vertex 100.11 21.71 50.95
endloop
endfacet
facet normal -0.882 0.471 -0.001
outer loop
vertex 100.03 21.56 53.2
vertex 100.1 21.69 52.45
vertex 100.09 21.67 51.7
endloop
endfacet
facet normal -0.894 0.447 0
outer loop
vertex 100.09 21.67 51.7
vertex 100.1 21.69 52.45
vertex 100.1 21.69 51.7
endloop
endfacet
facet normal -0.894 0.447 0
outer loop
vertex 100.09 21.67 51.7
vertex 100.1 21.69 51.7
vertex 100.09 21.67 50.95
endloop
endfacet
facet normal -0.894 0.447 0
outer loop
vertex 100.09 21.67 50.95
vertex 100.1 21.69 51.7
vertex 100.1 21.69 50.95
endloop
endfacet
facet normal -0.707 0.707 0
outer loop
vertex 100.09 21.67 51.7
vertex 100.09 21.67 50.95
vertex 100.08 21.66 50.95
endloop
endfacet
facet normal -0.983 0.182 0.011
outer loop
vertex 100.08 21.66 50.95
vertex 99.9 20.73 50.2
vertex 100.09 21.67 51.7
endloop
endfacet
facet normal -0.973 0.232 -0.022
outer loop
vertex 100.09 21.67 51.7
vertex 99.9 20.73 50.2
vertex 100.03 21.56 53.2
endloop
endfacet
facet normal 0.803 0.495 0.332
outer loop
vertex 100.02 18.08 53.2
vertex 100.81 16.8 53.2
vertex 100.81 18.81 50.2
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 100.81 18.81 50.2
vertex 100.81 16.8 53.2
vertex 100.81 16.77 50.2
endloop
endfacet
facet normal -0.689 0.725 -0.005
outer loop
vertex 100.01 18.05 50.2
vertex 100.02 18.08 53.2
vertex 100.81 18.81 50.2
endloop
endfacet
facet normal -0.928 -0.371 0
outer loop
vertex 100.1 16.4 53.2
vertex 100.08 16.45 53.2
vertex 100.1 16.4 50.2
endloop
endfacet
facet normal -0.928 -0.371 -0
outer loop
vertex 100.1 16.4 50.2
vertex 100.08 16.45 53.2
vertex 100.08 16.45 50.2
endloop
endfacet
facet normal -0.99 -0.141 0
outer loop
vertex 100.08 16.45 50.2
vertex 100.08 16.45 53.2
vertex 100.07 16.52 53.2
endloop
endfacet
facet normal -0.99 -0.141 -0
outer loop
vertex 100.08 16.45 50.2
vertex 100.07 16.52 53.2
vertex 100.07 16.52 50.2
endloop
endfacet
facet normal -0.999 -0.032 0
outer loop
vertex 100.07 16.52 50.2
vertex 100.07 16.52 53.2
vertex 100.02 18.08 53.2
endloop
endfacet
facet normal -0.999 -0.039 0.004
outer loop
vertex 100.07 16.52 50.2
vertex 100.02 18.08 53.2
vertex 100.01 18.05 50.2
endloop
endfacet
facet normal -0.612 -0.791 0.008
outer loop
vertex 100.14 16.34 50.2
vertex 100.41 16.16 53.2
vertex 100.1 16.4 53.2
endloop
endfacet
facet normal -0.832 -0.555 -0
outer loop
vertex 100.14 16.34 50.2
vertex 100.1 16.4 53.2
vertex 100.1 16.4 50.2
endloop
endfacet
facet normal -0.363 -0.931 -0.023
outer loop
vertex 100.41 16.16 53.2
vertex 100.14 16.34 50.2
vertex 100.55 16.18 50.2
endloop
endfacet
facet normal 0.894 -0.447 0
outer loop
vertex 100.72 16.32 53.2
vertex 100.72 16.32 52.45
vertex 100.74 16.36 53.2
endloop
endfacet
facet normal 0.894 -0.447 0
outer loop
vertex 100.74 16.36 53.2
vertex 100.72 16.32 52.45
vertex 100.72 16.32 51.7
endloop
endfacet
facet normal 0.894 -0.447 0
outer loop
vertex 100.74 16.36 53.2
vertex 100.72 16.32 51.7
vertex 100.74 16.36 50.2
endloop
endfacet
facet normal 0.688 -0.726 -0.01
outer loop
vertex 100.74 16.36 50.2
vertex 100.72 16.32 51.7
vertex 100.55 16.18 50.2
endloop
endfacet
facet normal 0.447 -0.894 0
outer loop
vertex 100.41 16.16 53.2
vertex 100.71 16.31 52.45
vertex 100.71 16.31 53.2
endloop
endfacet
facet normal 0.707 -0.707 0
outer loop
vertex 100.71 16.31 53.2
vertex 100.71 16.31 52.45
vertex 100.72 16.32 52.45
endloop
endfacet
facet normal 0.707 -0.707 0
outer loop
vertex 100.71 16.31 53.2
vertex 100.72 16.32 52.45
vertex 100.72 16.32 53.2
endloop
endfacet
facet normal 0.707 -0.707 0
outer loop
vertex 100.72 16.32 51.7
vertex 100.72 16.32 52.45
vertex 100.71 16.31 52.45
endloop
endfacet
facet normal 0.48 -0.877 0.017
outer loop
vertex 100.71 16.31 52.45
vertex 100.41 16.16 53.2
vertex 100.55 16.18 50.2
endloop
endfacet
facet normal 0.644 -0.765 -0.002
outer loop
vertex 100.55 16.18 50.2
vertex 100.72 16.32 51.7
vertex 100.71 16.31 52.45
endloop
endfacet
facet normal 0.994 -0.11 0.001
outer loop
vertex 100.81 16.77 50.2
vertex 100.81 16.8 53.2
vertex 100.78 16.53 53.2
endloop
endfacet
facet normal 0.992 -0.124 0
outer loop
vertex 100.81 16.77 50.2
vertex 100.78 16.53 53.2
vertex 100.78 16.53 50.2
endloop
endfacet
facet normal 0.99 -0.141 0
outer loop
vertex 100.78 16.53 50.2
vertex 100.78 16.53 53.2
vertex 100.77 16.46 53.2
endloop
endfacet
facet normal 0.99 -0.141 0
outer loop
vertex 100.78 16.53 50.2
vertex 100.77 16.46 53.2
vertex 100.77 16.46 50.2
endloop
endfacet
facet normal 0.986 -0.164 0
outer loop
vertex 100.77 16.46 50.2
vertex 100.77 16.46 53.2
vertex 100.76 16.4 53.2
endloop
endfacet
facet normal 0.986 -0.164 0
outer loop
vertex 100.77 16.46 50.2
vertex 100.76 16.4 53.2
vertex 100.76 16.4 50.2
endloop
endfacet
facet normal 0.894 -0.447 0
outer loop
vertex 100.76 16.4 50.2
vertex 100.76 16.4 53.2
vertex 100.74 16.36 53.2
endloop
endfacet
facet normal 0.894 -0.447 0
outer loop
vertex 100.76 16.4 50.2
vertex 100.74 16.36 53.2
vertex 100.74 16.36 50.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 91.06 14.89 50.2
vertex 93.92 19.42 50.2
vertex 91.04 24.94 50.2
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex 91.04 24.94 50.2
vertex 93.92 19.42 50.2
vertex 93.76 20.89 50.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 91.04 24.94 50.2
vertex 93.76 20.89 50.2
vertex 94.35 23.01 50.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 91.06 14.89 50.2
vertex 93.66 14.89 50.2
vertex 93.92 19.42 50.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 93.76 20.89 50.2
vertex 93.92 19.42 50.2
vertex 94.28 21.09 50.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 94.28 21.09 50.2
vertex 93.92 19.42 50.2
vertex 94.27 19.26 50.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 94.28 21.09 50.2
vertex 94.27 19.26 50.2
vertex 94.29 19.23 50.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 94.4 19.03 50.2
vertex 95.42 20.12 50.2
vertex 94.29 19.23 50.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 94.29 19.23 50.2
vertex 95.42 20.12 50.2
vertex 94.3 21.12 50.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 94.29 19.23 50.2
vertex 94.3 21.12 50.2
vertex 94.28 21.09 50.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 95.42 20.12 50.2
vertex 94.4 19.03 50.2
vertex 96.72 19.53 50.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 94.45 14.89 50.2
vertex 96.72 19.53 50.2
vertex 94.4 19.03 50.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 94.45 14.89 50.2
vertex 96.86 14.9 50.2
vertex 96.72 19.53 50.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 96.67 20.52 50.2
vertex 94.35 23.01 50.2
vertex 95.42 20.12 50.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 96.67 20.52 50.2
vertex 96.65 23.8 50.2
vertex 94.35 23.01 50.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 94.35 23.01 50.2
vertex 96.65 23.8 50.2
vertex 95.53 24.74 50.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 94.35 23.01 50.2
vertex 95.53 24.74 50.2
vertex 91.04 24.94 50.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 94.35 23.01 50.2
vertex 94.41 21.44 50.2
vertex 95.42 20.12 50.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 95.42 20.12 50.2
vertex 94.41 21.44 50.2
vertex 94.39 21.33 50.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 95.42 20.12 50.2
vertex 94.39 21.33 50.2
vertex 94.36 21.25 50.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 94.36 21.25 50.2
vertex 94.33 21.17 50.2
vertex 95.42 20.12 50.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 95.42 20.12 50.2
vertex 94.33 21.17 50.2
vertex 94.31 21.14 50.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 95.42 20.12 50.2
vertex 94.31 21.14 50.2
vertex 94.3 21.12 50.2
endloop
endfacet
facet normal 0.992 0.026 0.126
outer loop
vertex 90.66 24.93 53.2
vertex 90.92 14.86 53.2
vertex 91.04 24.94 50.2
endloop
endfacet
facet normal 0.999 0.002 0.047
outer loop
vertex 91.04 24.94 50.2
vertex 90.92 14.86 53.2
vertex 91.06 14.89 50.2
endloop
endfacet
facet normal -0.024 -1 -0.006
outer loop
vertex 95.29 24.82 53.2
vertex 90.66 24.93 53.2
vertex 91.04 24.94 50.2
endloop
endfacet
facet normal -0.044 -0.999 0.023
outer loop
vertex 95.53 24.74 50.2
vertex 95.29 24.82 53.2
vertex 91.04 24.94 50.2
endloop
endfacet
facet normal -0.643 -0.766 -0.007
outer loop
vertex 96.65 23.8 50.2
vertex 96.77 23.67 53.2
vertex 95.53 24.74 50.2
endloop
endfacet
facet normal -0.613 -0.789 -0.028
outer loop
vertex 95.53 24.74 50.2
vertex 96.77 23.67 53.2
vertex 95.29 24.82 53.2
endloop
endfacet
facet normal -0.999 -0.006 0.04
outer loop
vertex 96.67 20.52 50.2
vertex 96.77 23.67 53.2
vertex 96.65 23.8 50.2
endloop
endfacet
facet normal -0.999 0.046 -0.015
outer loop
vertex 96.67 20.52 50.2
vertex 96.63 20.62 53.2
vertex 96.77 23.67 53.2
endloop
endfacet
facet normal -0.304 0.951 0.053
outer loop
vertex 95.42 20.12 50.2
vertex 95.88 20.1 53.2
vertex 96.67 20.52 50.2
endloop
endfacet
facet normal -0.569 0.821 -0.035
outer loop
vertex 96.67 20.52 50.2
vertex 95.88 20.1 53.2
vertex 96.63 20.62 53.2
endloop
endfacet
facet normal -0.413 -0.909 0.057
outer loop
vertex 96.72 19.53 50.2
vertex 95.88 20.1 53.2
vertex 95.42 20.12 50.2
endloop
endfacet
facet normal -0.768 -0.633 -0.095
outer loop
vertex 96.72 19.53 50.2
vertex 96.82 18.96 53.2
vertex 95.88 20.1 53.2
endloop
endfacet
facet normal -0.907 -0.257 0.335
outer loop
vertex 97.85 15.32 53.2
vertex 96.82 18.96 53.2
vertex 96.86 14.9 50.2
endloop
endfacet
facet normal -0.999 -0.03 0.028
outer loop
vertex 96.86 14.9 50.2
vertex 96.82 18.96 53.2
vertex 96.72 19.53 50.2
endloop
endfacet
facet normal -0.117 0.993 -0.01
outer loop
vertex 94.19 14.89 53.2
vertex 97.85 15.32 53.2
vertex 94.45 14.89 50.2
endloop
endfacet
facet normal -0.004 0.991 -0.137
outer loop
vertex 94.45 14.89 50.2
vertex 97.85 15.32 53.2
vertex 96.86 14.9 50.2
endloop
endfacet
facet normal 0.999 -0.053 -0.004
outer loop
vertex 94.41 19 53.2
vertex 94.19 14.89 53.2
vertex 94.4 19.03 50.2
endloop
endfacet
facet normal 0.996 0.012 0.086
outer loop
vertex 94.4 19.03 50.2
vertex 94.19 14.89 53.2
vertex 94.45 14.89 50.2
endloop
endfacet
facet normal 0.903 0.43 0.001
outer loop
vertex 94.31 19.21 53.2
vertex 94.41 19 53.2
vertex 94.4 19.03 50.2
endloop
endfacet
facet normal 0.416 0.909 0
outer loop
vertex 93.92 19.42 53.2
vertex 94.27 19.26 53.2
vertex 94.27 19.26 51.7
endloop
endfacet
facet normal 0.832 0.555 -0
outer loop
vertex 94.27 19.26 51.7
vertex 94.27 19.26 53.2
vertex 94.29 19.23 53.2
endloop
endfacet
facet normal 0.832 0.555 0
outer loop
vertex 94.27 19.26 51.7
vertex 94.29 19.23 53.2
vertex 94.29 19.23 51.7
endloop
endfacet
facet normal 0.707 0.707 -0
outer loop
vertex 94.29 19.23 51.7
vertex 94.29 19.23 53.2
vertex 94.31 19.21 53.2
endloop
endfacet
facet normal 0.861 0.509 -0.005
outer loop
vertex 94.29 19.23 51.7
vertex 94.31 19.21 53.2
vertex 94.4 19.03 50.2
endloop
endfacet
facet normal 0.876 0.482 -0
outer loop
vertex 94.4 19.03 50.2
vertex 94.29 19.23 50.2
vertex 94.29 19.23 51.7
endloop
endfacet
facet normal 0.832 0.555 0
outer loop
vertex 94.29 19.23 51.7
vertex 94.29 19.23 50.2
vertex 94.27 19.26 50.2
endloop
endfacet
facet normal 0.832 0.555 -0
outer loop
vertex 94.29 19.23 51.7
vertex 94.27 19.26 50.2
vertex 94.27 19.26 51.7
endloop
endfacet
facet normal 0.416 0.909 0
outer loop
vertex 94.27 19.26 51.7
vertex 94.27 19.26 50.2
vertex 93.92 19.42 50.2
endloop
endfacet
facet normal 0.416 0.909 -0
outer loop
vertex 94.27 19.26 51.7
vertex 93.92 19.42 50.2
vertex 93.92 19.42 53.2
endloop
endfacet
facet normal -0.983 -0.059 0.174
outer loop
vertex 94.19 14.89 53.2
vertex 93.92 19.42 53.2
vertex 93.66 14.89 50.2
endloop
endfacet
facet normal -0.998 0.057 0
outer loop
vertex 93.66 14.89 50.2
vertex 93.92 19.42 53.2
vertex 93.92 19.42 50.2
endloop
endfacet
facet normal -0.009 1 0.01
outer loop
vertex 90.92 14.86 53.2
vertex 94.19 14.89 53.2
vertex 91.06 14.89 50.2
endloop
endfacet
facet normal -0 1 0
outer loop
vertex 91.06 14.89 50.2
vertex 94.19 14.89 53.2
vertex 93.66 14.89 50.2
endloop
endfacet
facet normal -0.976 0.214 0.03
outer loop
vertex 93.86 20.92 53.2
vertex 94.32 23.02 53.2
vertex 93.76 20.89 50.2
endloop
endfacet
facet normal -0.963 0.268 -0.011
outer loop
vertex 93.76 20.89 50.2
vertex 94.32 23.02 53.2
vertex 94.35 23.01 50.2
endloop
endfacet
facet normal 0.998 0.057 0.01
outer loop
vertex 94.35 23.01 50.2
vertex 94.32 23.02 53.2
vertex 94.41 21.44 53.2
endloop
endfacet
facet normal 0.999 0.038 0
outer loop
vertex 94.35 23.01 50.2
vertex 94.41 21.44 53.2
vertex 94.41 21.44 50.2
endloop
endfacet
facet normal 0.984 -0.179 0
outer loop
vertex 94.41 21.44 50.2
vertex 94.41 21.44 53.2
vertex 94.39 21.33 53.2
endloop
endfacet
facet normal 0.984 -0.179 0
outer loop
vertex 94.41 21.44 50.2
vertex 94.39 21.33 53.2
vertex 94.39 21.33 50.2
endloop
endfacet
facet normal 0.936 -0.351 0
outer loop
vertex 94.39 21.33 50.2
vertex 94.39 21.33 53.2
vertex 94.36 21.25 53.2
endloop
endfacet
facet normal 0.936 -0.351 0
outer loop
vertex 94.39 21.33 50.2
vertex 94.36 21.25 53.2
vertex 94.36 21.25 50.2
endloop
endfacet
facet normal 0.936 -0.351 0
outer loop
vertex 94.36 21.25 50.2
vertex 94.36 21.25 53.2
vertex 94.33 21.17 53.2
endloop
endfacet
facet normal 0.936 -0.351 0
outer loop
vertex 94.36 21.25 50.2
vertex 94.33 21.17 53.2
vertex 94.33 21.17 50.2
endloop
endfacet
facet normal 0.832 -0.555 0
outer loop
vertex 94.33 21.17 50.2
vertex 94.33 21.17 53.2
vertex 94.31 21.14 53.2
endloop
endfacet
facet normal 0.832 -0.555 0
outer loop
vertex 94.33 21.17 50.2
vertex 94.31 21.14 53.2
vertex 94.31 21.14 50.2
endloop
endfacet
facet normal 0.894 -0.447 0
outer loop
vertex 94.31 21.14 50.2
vertex 94.31 21.14 53.2
vertex 94.3 21.12 53.2
endloop
endfacet
facet normal 0.894 -0.447 0
outer loop
vertex 94.31 21.14 50.2
vertex 94.3 21.12 53.2
vertex 94.3 21.12 50.2
endloop
endfacet
facet normal 0.832 -0.555 0
outer loop
vertex 94.3 21.12 50.2
vertex 94.3 21.12 53.2
vertex 94.28 21.09 53.2
endloop
endfacet
facet normal 0.832 -0.555 0
outer loop
vertex 94.3 21.12 50.2
vertex 94.28 21.09 53.2
vertex 94.28 21.09 50.2
endloop
endfacet
facet normal 0.375 -0.927 0
outer loop
vertex 94.28 21.09 50.2
vertex 94.28 21.09 53.2
vertex 93.86 20.92 53.2
endloop
endfacet
facet normal 0.359 -0.933 -0.003
outer loop
vertex 94.28 21.09 50.2
vertex 93.86 20.92 53.2
vertex 93.76 20.89 50.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 90.44 24.88 50.2
vertex 88 24.88 50.2
vertex 88.96 20.36 50.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 88.96 20.36 50.2
vertex 88 24.88 50.2
vertex 86.74 20.04 50.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 86.74 20.04 50.2
vertex 84.24 24.87 50.2
vertex 84.27 14.87 50.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 86.74 20.04 50.2
vertex 86.84 24.87 50.2
vertex 84.24 24.87 50.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 84.27 14.87 50.2
vertex 86.87 14.87 50.2
vertex 86.74 20.04 50.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 86.74 20.04 50.2
vertex 87.92 14.88 50.2
vertex 88.96 20.36 50.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 88.96 20.36 50.2
vertex 87.92 14.88 50.2
vertex 90.61 14.88 50.2
endloop
endfacet
facet normal 0.038 -0.999 0.014
outer loop
vertex 90.66 24.93 53.2
vertex 87.2 24.8 53.2
vertex 90.44 24.88 50.2
endloop
endfacet
facet normal 0 -1 -0.027
outer loop
vertex 90.44 24.88 50.2
vertex 87.2 24.8 53.2
vertex 88 24.88 50.2
endloop
endfacet
facet normal -0.937 0.349 0
outer loop
vertex 88.96 20.36 53.2
vertex 90.66 24.93 53.2
vertex 88.96 20.36 50.2
endloop
endfacet
facet normal -0.948 0.311 0.064
outer loop
vertex 88.96 20.36 50.2
vertex 90.66 24.93 53.2
vertex 90.44 24.88 50.2
endloop
endfacet
facet normal -0.938 -0.334 0.095
outer loop
vertex 90.92 14.86 53.2
vertex 88.96 20.36 53.2
vertex 90.61 14.88 50.2
endloop
endfacet
facet normal -0.958 -0.288 -0
outer loop
vertex 90.61 14.88 50.2
vertex 88.96 20.36 53.2
vertex 88.96 20.36 50.2
endloop
endfacet
facet normal 0.039 0.999 -0.033
outer loop
vertex 87.37 15 53.2
vertex 90.92 14.86 53.2
vertex 87.92 14.88 50.2
endloop
endfacet
facet normal 0 1 0.007
outer loop
vertex 87.92 14.88 50.2
vertex 90.92 14.86 53.2
vertex 90.61 14.88 50.2
endloop
endfacet
facet normal 0.961 0.22 0.167
outer loop
vertex 86.74 20.04 50.2
vertex 87.37 15 53.2
vertex 87.92 14.88 50.2
endloop
endfacet
facet normal -0.986 -0.025 0.165
outer loop
vertex 86.87 14.87 50.2
vertex 87.37 15 53.2
vertex 86.74 20.04 50.2
endloop
endfacet
facet normal -0.042 0.999 0
outer loop
vertex 84.27 14.87 53.2
vertex 87.37 15 53.2
vertex 84.27 14.87 50.2
endloop
endfacet
facet normal 0 0.999 -0.043
outer loop
vertex 84.27 14.87 50.2
vertex 87.37 15 53.2
vertex 86.87 14.87 50.2
endloop
endfacet
facet normal 1 0.003 0
outer loop
vertex 84.24 24.87 53.2
vertex 84.27 14.87 53.2
vertex 84.24 24.87 50.2
endloop
endfacet
facet normal 1 0.003 0
outer loop
vertex 84.24 24.87 50.2
vertex 84.27 14.87 53.2
vertex 84.27 14.87 50.2
endloop
endfacet
facet normal -0.024 -1 -0.02
outer loop
vertex 87.2 24.8 53.2
vertex 84.24 24.87 53.2
vertex 86.84 24.87 50.2
endloop
endfacet
facet normal -0 -1 -0
outer loop
vertex 86.84 24.87 50.2
vertex 84.24 24.87 53.2
vertex 84.24 24.87 50.2
endloop
endfacet
facet normal -0.996 0.091 0.008
outer loop
vertex 86.85 20.99 53.2
vertex 87.2 24.8 53.2
vertex 86.74 20.04 50.2
endloop
endfacet
facet normal -0.993 0.021 0.12
outer loop
vertex 86.74 20.04 50.2
vertex 87.2 24.8 53.2
vertex 86.84 24.87 50.2
endloop
endfacet
facet normal 0.963 -0.088 0.254
outer loop
vertex 87.2 24.8 53.2
vertex 86.85 20.99 53.2
vertex 88 24.88 50.2
endloop
endfacet
facet normal 0.967 -0.252 0.044
outer loop
vertex 88 24.88 50.2
vertex 86.85 20.99 53.2
vertex 86.74 20.04 50.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 80.81 21.83 50.2
vertex 83.27 21.89 50.2
vertex 80.72 23.27 50.2
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex 80.72 23.27 50.2
vertex 83.27 21.89 50.2
vertex 83.12 23.45 50.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 80.72 23.27 50.2
vertex 83.12 23.45 50.2
vertex 80.45 23.37 50.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 80.45 23.37 50.2
vertex 83.12 23.45 50.2
vertex 80.4 23.37 50.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 80.4 23.37 50.2
vertex 83.12 23.45 50.2
vertex 77.6 23.44 50.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 80.4 23.37 50.2
vertex 77.6 23.44 50.2
vertex 80.34 23.37 50.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 80.34 23.37 50.2
vertex 77.6 23.44 50.2
vertex 80.29 23.36 50.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 80.29 23.36 50.2
vertex 77.6 23.44 50.2
vertex 80.01 23.19 50.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 80.01 23.19 50.2
vertex 77.6 23.44 50.2
vertex 77.48 22.53 50.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 80.01 23.19 50.2
vertex 77.48 22.53 50.2
vertex 80.06 21.76 50.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 80.06 21.76 50.2
vertex 77.48 22.53 50.2
vertex 77.9 20.36 50.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 77.6 23.44 50.2
vertex 83.12 23.45 50.2
vertex 77.65 23.63 50.2
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex 77.65 23.63 50.2
vertex 83.12 23.45 50.2
vertex 83.08 23.63 50.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 77.65 23.63 50.2
vertex 83.08 23.63 50.2
vertex 77.71 23.79 50.2
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex 77.71 23.79 50.2
vertex 83.08 23.63 50.2
vertex 83.04 23.78 50.2
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex 77.71 23.79 50.2
vertex 83.04 23.78 50.2
vertex 82.98 23.92 50.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 77.71 23.79 50.2
vertex 82.98 23.92 50.2
vertex 77.78 23.93 50.2
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex 77.78 23.93 50.2
vertex 82.98 23.92 50.2
vertex 82.91 24.04 50.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 77.78 23.93 50.2
vertex 82.91 24.04 50.2
vertex 77.86 24.06 50.2
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex 77.86 24.06 50.2
vertex 82.91 24.04 50.2
vertex 82.35 24.64 50.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 77.86 24.06 50.2
vertex 82.35 24.64 50.2
vertex 79.03 25.09 50.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 80.06 21.76 50.2
vertex 77.9 20.36 50.2
vertex 80.9 18.14 50.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 80.06 21.76 50.2
vertex 80.9 18.14 50.2
vertex 82.69 19.98 50.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 82.69 19.98 50.2
vertex 80.9 18.14 50.2
vertex 83.5 18.12 50.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 83.5 18.12 50.2
vertex 80.9 18.14 50.2
vertex 83.35 16.31 50.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 83.35 16.31 50.2
vertex 80.9 18.14 50.2
vertex 80.81 16.44 50.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 80.81 16.44 50.2
vertex 80.53 16.34 50.2
vertex 83.35 16.31 50.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 83.35 16.31 50.2
vertex 80.53 16.34 50.2
vertex 80.47 16.34 50.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 83.35 16.31 50.2
vertex 80.47 16.34 50.2
vertex 81.66 14.73 50.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 81.66 14.73 50.2
vertex 80.47 16.34 50.2
vertex 80.31 14.65 50.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 80.31 14.65 50.2
vertex 80.47 16.34 50.2
vertex 80.41 16.34 50.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 80.31 14.65 50.2
vertex 80.41 16.34 50.2
vertex 80.35 16.35 50.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 80.35 16.35 50.2
vertex 80.06 16.5 50.2
vertex 80.31 14.65 50.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 80.31 14.65 50.2
vertex 80.06 16.5 50.2
vertex 78.69 14.97 50.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 78.69 14.97 50.2
vertex 80.06 16.5 50.2
vertex 77.45 17.59 50.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 80 18.44 50.2
vertex 77.45 17.59 50.2
vertex 80.06 16.5 50.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 81.66 14.73 50.2
vertex 83.1 15.6 50.2
vertex 83.35 16.31 50.2
endloop
endfacet
facet normal -0.066 0.997 0.05
outer loop
vertex 80.2 21.64 53.2
vertex 83.23 21.84 53.2
vertex 80.81 21.83 50.2
endloop
endfacet
facet normal -0.024 1 0.016
outer loop
vertex 80.81 21.83 50.2
vertex 83.23 21.84 53.2
vertex 83.27 21.89 50.2
endloop
endfacet
facet normal 0.941 -0.292 0.173
outer loop
vertex 80.71 23.28 53.2
vertex 80.2 21.64 53.2
vertex 80.81 21.83 50.2
endloop
endfacet
facet normal 0.998 0.062 0.003
outer loop
vertex 80.72 23.27 50.2
vertex 80.71 23.28 53.2
vertex 80.81 21.83 50.2
endloop
endfacet
facet normal -0 1 0
outer loop
vertex 80.4 23.37 50.2
vertex 80.4 23.37 53.2
vertex 80.45 23.37 51.7
endloop
endfacet
facet normal 0 1 -0
outer loop
vertex 80.45 23.37 51.7
vertex 80.4 23.37 53.2
vertex 80.45 23.37 53.2
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 80.45 23.37 51.7
vertex 80.45 23.37 53.2
vertex 80.5 23.37 53.2
endloop
endfacet
facet normal 0.394 0.919 -0.013
outer loop
vertex 80.45 23.37 51.7
vertex 80.5 23.37 53.2
vertex 80.71 23.28 53.2
endloop
endfacet
facet normal 0.347 0.938 -0.002
outer loop
vertex 80.71 23.28 53.2
vertex 80.72 23.27 50.2
vertex 80.45 23.37 50.2
endloop
endfacet
facet normal 0.327 0.945 -0
outer loop
vertex 80.71 23.28 53.2
vertex 80.45 23.37 50.2
vertex 80.45 23.37 51.7
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 80.45 23.37 51.7
vertex 80.45 23.37 50.2
vertex 80.4 23.37 50.2
endloop
endfacet
facet normal -0.472 0.881 0
outer loop
vertex 80.01 23.21 53.2
vertex 80.29 23.36 53.2
vertex 80.29 23.36 51.7
endloop
endfacet
facet normal -0.196 0.981 0
outer loop
vertex 80.29 23.36 51.7
vertex 80.29 23.36 53.2
vertex 80.34 23.37 53.2
endloop
endfacet
facet normal -0.196 0.981 0
outer loop
vertex 80.29 23.36 51.7
vertex 80.34 23.37 53.2
vertex 80.34 23.37 51.7
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 80.34 23.37 51.7
vertex 80.34 23.37 53.2
vertex 80.4 23.37 53.2
endloop
endfacet
facet normal -0 1 0
outer loop
vertex 80.34 23.37 51.7
vertex 80.4 23.37 53.2
vertex 80.4 23.37 50.2
endloop
endfacet
facet normal 0 1 -0
outer loop
vertex 80.4 23.37 50.2
vertex 80.34 23.37 50.2
vertex 80.34 23.37 51.7
endloop
endfacet
facet normal -0.196 0.981 0
outer loop
vertex 80.34 23.37 51.7
vertex 80.34 23.37 50.2
vertex 80.29 23.36 50.2
endloop
endfacet
facet normal -0.196 0.981 0
outer loop
vertex 80.34 23.37 51.7
vertex 80.29 23.36 50.2
vertex 80.29 23.36 51.7
endloop
endfacet
facet normal -0.519 0.855 0
outer loop
vertex 80.29 23.36 51.7
vertex 80.29 23.36 50.2
vertex 80.01 23.19 50.2
endloop
endfacet
facet normal -0.496 0.868 -0.006
outer loop
vertex 80.29 23.36 51.7
vertex 80.01 23.19 50.2
vertex 80.01 23.21 53.2
endloop
endfacet
facet normal -0.992 -0.12 0.041
outer loop
vertex 80.06 21.76 50.2
vertex 80.2 21.64 53.2
vertex 80.01 23.21 53.2
endloop
endfacet
facet normal -0.999 -0.035 0
outer loop
vertex 80.06 21.76 50.2
vertex 80.01 23.21 53.2
vertex 80.01 23.19 50.2
endloop
endfacet
facet normal -0.601 -0.797 -0.058
outer loop
vertex 82.69 19.98 50.2
vertex 83.3 19.3 53.2
vertex 80.2 21.64 53.2
endloop
endfacet
facet normal -0.56 -0.828 -0.007
outer loop
vertex 82.69 19.98 50.2
vertex 80.2 21.64 53.2
vertex 80.06 21.76 50.2
endloop
endfacet
facet normal -0.913 -0.397 0.095
outer loop
vertex 83.5 18.12 50.2
vertex 83.3 19.3 53.2
vertex 82.69 19.98 50.2
endloop
endfacet
facet normal -0.943 0.332 0.026
outer loop
vertex 83.1 15.6 50.2
vertex 83.19 15.62 53.2
vertex 83.35 16.31 50.2
endloop
endfacet
facet normal -0.996 0.083 -0.034
outer loop
vertex 83.35 16.31 50.2
vertex 83.19 15.62 53.2
vertex 83.5 18.12 50.2
endloop
endfacet
facet normal -0.996 0.03 -0.078
outer loop
vertex 83.5 18.12 50.2
vertex 83.19 15.62 53.2
vertex 83.3 19.3 53.2
endloop
endfacet
facet normal -0.517 0.856 0.01
outer loop
vertex 81.66 14.73 50.2
vertex 83.19 15.62 53.2
vertex 83.1 15.6 50.2
endloop
endfacet
facet normal -0.382 0.921 -0.078
outer loop
vertex 81.66 14.73 50.2
vertex 80.59 14.54 53.2
vertex 83.19 15.62 53.2
endloop
endfacet
facet normal 0.392 0.912 -0.118
outer loop
vertex 78.69 14.97 50.2
vertex 77.8 15.74 53.2
vertex 80.59 14.54 53.2
endloop
endfacet
facet normal 0.194 0.981 0.018
outer loop
vertex 78.69 14.97 50.2
vertex 80.59 14.54 53.2
vertex 80.31 14.65 50.2
endloop
endfacet
facet normal -0.059 0.997 0.042
outer loop
vertex 80.31 14.65 50.2
vertex 80.59 14.54 53.2
vertex 81.66 14.73 50.2
endloop
endfacet
facet normal 0.893 0.423 0.156
outer loop
vertex 77.45 17.59 50.2
vertex 77.8 15.74 53.2
vertex 78.69 14.97 50.2
endloop
endfacet
facet normal 0.995 0.081 -0.066
outer loop
vertex 77.58 18.43 53.2
vertex 77.8 15.74 53.2
vertex 77.45 17.59 50.2
endloop
endfacet
facet normal -0.031 -0.999 -0.029
outer loop
vertex 80.77 18.33 53.2
vertex 77.58 18.43 53.2
vertex 80 18.44 50.2
endloop
endfacet
facet normal 0.307 -0.92 0.244
outer loop
vertex 80 18.44 50.2
vertex 77.58 18.43 53.2
vertex 77.45 17.59 50.2
endloop
endfacet
facet normal -0.935 0.354 0.005
outer loop
vertex 80.07 16.48 53.2
vertex 80.77 18.33 53.2
vertex 80.06 16.5 50.2
endloop
endfacet
facet normal -0.968 -0.03 0.247
outer loop
vertex 80.06 16.5 50.2
vertex 80.77 18.33 53.2
vertex 80 18.44 50.2
endloop
endfacet
facet normal -0 -1 0
outer loop
vertex 80.47 16.34 50.2
vertex 80.47 16.34 53.2
vertex 80.41 16.34 51.7
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 80.41 16.34 51.7
vertex 80.47 16.34 53.2
vertex 80.41 16.34 53.2
endloop
endfacet
facet normal -0.164 -0.986 0
outer loop
vertex 80.41 16.34 51.7
vertex 80.41 16.34 53.2
vertex 80.35 16.35 53.2
endloop
endfacet
facet normal -0.164 -0.986 -0
outer loop
vertex 80.41 16.34 51.7
vertex 80.35 16.35 53.2
vertex 80.35 16.35 51.7
endloop
endfacet
facet normal -0.164 -0.986 0
outer loop
vertex 80.35 16.35 51.7
vertex 80.35 16.35 53.2
vertex 80.29 16.36 53.2
endloop
endfacet
facet normal -0.479 -0.878 -0.013
outer loop
vertex 80.35 16.35 51.7
vertex 80.29 16.36 53.2
vertex 80.07 16.48 53.2
endloop
endfacet
facet normal -0.459 -0.888 -0.004
outer loop
vertex 80.07 16.48 53.2
vertex 80.06 16.5 50.2
vertex 80.35 16.35 50.2
endloop
endfacet
facet normal -0.421 -0.907 0
outer loop
vertex 80.07 16.48 53.2
vertex 80.35 16.35 50.2
vertex 80.35 16.35 51.7
endloop
endfacet
facet normal -0.164 -0.986 -0
outer loop
vertex 80.35 16.35 51.7
vertex 80.35 16.35 50.2
vertex 80.41 16.34 50.2
endloop
endfacet
facet normal -0.164 -0.986 0
outer loop
vertex 80.35 16.35 51.7
vertex 80.41 16.34 50.2
vertex 80.41 16.34 51.7
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 80.41 16.34 51.7
vertex 80.41 16.34 50.2
vertex 80.47 16.34 50.2
endloop
endfacet
facet normal 0.424 -0.905 0.009
outer loop
vertex 80.81 16.44 50.2
vertex 80.85 16.49 53.2
vertex 80.53 16.34 53.2
endloop
endfacet
facet normal 0.336 -0.942 0
outer loop
vertex 80.81 16.44 50.2
vertex 80.53 16.34 53.2
vertex 80.53 16.34 51.7
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 80.53 16.34 51.7
vertex 80.53 16.34 53.2
vertex 80.47 16.34 53.2
endloop
endfacet
facet normal -0 -1 -0
outer loop
vertex 80.53 16.34 51.7
vertex 80.47 16.34 53.2
vertex 80.47 16.34 50.2
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 80.47 16.34 50.2
vertex 80.53 16.34 50.2
vertex 80.53 16.34 51.7
endloop
endfacet
facet normal 0.336 -0.942 0
outer loop
vertex 80.53 16.34 51.7
vertex 80.53 16.34 50.2
vertex 80.81 16.44 50.2
endloop
endfacet
facet normal 0.998 0.043 0.041
outer loop
vertex 80.77 18.33 53.2
vertex 80.85 16.49 53.2
vertex 80.9 18.14 50.2
endloop
endfacet
facet normal 0.999 -0.053 -0.012
outer loop
vertex 80.9 18.14 50.2
vertex 80.85 16.49 53.2
vertex 80.81 16.44 50.2
endloop
endfacet
facet normal 0.58 0.815 -0.003
outer loop
vertex 77.86 20.4 53.2
vertex 80.77 18.33 53.2
vertex 77.9 20.36 50.2
endloop
endfacet
facet normal 0.595 0.804 -0.025
outer loop
vertex 77.9 20.36 50.2
vertex 80.77 18.33 53.2
vertex 80.9 18.14 50.2
endloop
endfacet
facet normal 0.995 0.055 -0.087
outer loop
vertex 77.48 22.53 50.2
vertex 77.66 24.02 53.2
vertex 77.86 20.4 53.2
endloop
endfacet
facet normal 0.982 0.19 0.011
outer loop
vertex 77.48 22.53 50.2
vertex 77.86 20.4 53.2
vertex 77.9 20.36 50.2
endloop
endfacet
facet normal 0.893 -0.447 0.049
outer loop
vertex 77.78 23.93 50.2
vertex 77.66 24.02 53.2
vertex 77.71 23.79 50.2
endloop
endfacet
facet normal 0.935 -0.351 0.042
outer loop
vertex 77.71 23.79 50.2
vertex 77.66 24.02 53.2
vertex 77.65 23.63 50.2
endloop
endfacet
facet normal 0.967 -0.254 0.03
outer loop
vertex 77.65 23.63 50.2
vertex 77.66 24.02 53.2
vertex 77.6 23.44 50.2
endloop
endfacet
facet normal 0.991 -0.131 0.005
outer loop
vertex 77.6 23.44 50.2
vertex 77.66 24.02 53.2
vertex 77.48 22.53 50.2
endloop
endfacet
facet normal 0.66 -0.75 0.034
outer loop
vertex 79.03 25.09 50.2
vertex 77.66 24.02 53.2
vertex 77.86 24.06 50.2
endloop
endfacet
facet normal 0.851 -0.523 0.05
outer loop
vertex 77.86 24.06 50.2
vertex 77.66 24.02 53.2
vertex 77.78 23.93 50.2
endloop
endfacet
facet normal 0.344 -0.923 -0.172
outer loop
vertex 79.03 25.09 50.2
vertex 80.72 25.16 53.2
vertex 77.66 24.02 53.2
endloop
endfacet
facet normal -0.134 -0.986 0.098
outer loop
vertex 82.35 24.64 50.2
vertex 80.72 25.16 53.2
vertex 79.03 25.09 50.2
endloop
endfacet
facet normal -0.863 -0.504 0.031
outer loop
vertex 82.98 23.92 50.2
vertex 83 24.07 53.2
vertex 82.91 24.04 50.2
endloop
endfacet
facet normal -0.731 -0.682 0.029
outer loop
vertex 82.91 24.04 50.2
vertex 83 24.07 53.2
vertex 82.35 24.64 50.2
endloop
endfacet
facet normal -0.43 -0.899 -0.078
outer loop
vertex 82.35 24.64 50.2
vertex 83 24.07 53.2
vertex 80.72 25.16 53.2
endloop
endfacet
facet normal -0.995 -0.103 -0.015
outer loop
vertex 83.27 21.89 50.2
vertex 83.23 21.84 53.2
vertex 83 24.07 53.2
endloop
endfacet
facet normal -0.995 -0.096 -0.02
outer loop
vertex 83.27 21.89 50.2
vertex 83 24.07 53.2
vertex 83.12 23.45 50.2
endloop
endfacet
facet normal -0.976 -0.217 0.006
outer loop
vertex 83.12 23.45 50.2
vertex 83 24.07 53.2
vertex 83.08 23.63 50.2
endloop
endfacet
facet normal -0.966 -0.258 0.012
outer loop
vertex 83.08 23.63 50.2
vertex 83 24.07 53.2
vertex 83.04 23.78 50.2
endloop
endfacet
facet normal -0.919 -0.394 0.026
outer loop
vertex 83.04 23.78 50.2
vertex 83 24.07 53.2
vertex 82.98 23.92 50.2
endloop
endfacet
facet normal -0.972 0.228 -0.05
outer loop
vertex 43.75 34.63 53.2
vertex 43.91 34.21 48.2
vertex 43.34 32.88 53.2
endloop
endfacet
facet normal -0.82 0.569 0.058
outer loop
vertex 43.34 32.88 53.2
vertex 43.91 34.21 48.2
vertex 42.82 32.64 48.2
endloop
endfacet
facet normal 0.089 0.994 -0.057
outer loop
vertex 43.34 32.88 53.2
vertex 42.82 32.64 48.2
vertex 41.43 33.05 53.2
endloop
endfacet
facet normal 0.361 0.932 0.024
outer loop
vertex 41.43 33.05 53.2
vertex 42.82 32.64 48.2
vertex 41.45 33.17 48.2
endloop
endfacet
facet normal 0.98 0.201 0.009
outer loop
vertex 41.43 33.05 53.2
vertex 41.45 33.17 48.2
vertex 41.2 34.39 48.2
endloop
endfacet
facet normal 0.999 0.006 -0.044
outer loop
vertex 41.43 33.05 53.2
vertex 41.2 34.39 48.2
vertex 41.42 34.86 53.2
endloop
endfacet
facet normal 0.637 -0.77 0.044
outer loop
vertex 41.42 34.86 53.2
vertex 41.2 34.39 48.2
vertex 42.42 35.4 48.2
endloop
endfacet
facet normal 0.368 -0.929 -0.027
outer loop
vertex 41.42 34.86 53.2
vertex 42.42 35.4 48.2
vertex 42.58 35.32 53.2
endloop
endfacet
facet normal -0.508 -0.861 0.002
outer loop
vertex 42.58 35.32 53.2
vertex 42.42 35.4 48.2
vertex 43.75 34.63 53.2
endloop
endfacet
facet normal -0.623 -0.781 0.046
outer loop
vertex 43.75 34.63 53.2
vertex 42.42 35.4 48.2
vertex 43.91 34.21 48.2
endloop
endfacet
facet normal -0.798 0.602 -0.029
outer loop
vertex 138.85 33.92 53.2
vertex 138.8 33.61 48.2
vertex 137.9 32.66 53.2
endloop
endfacet
facet normal -0.637 0.77 0.032
outer loop
vertex 137.9 32.66 53.2
vertex 138.8 33.61 48.2
vertex 137.58 32.6 48.2
endloop
endfacet
facet normal 0.395 0.918 -0.036
outer loop
vertex 137.9 32.66 53.2
vertex 137.58 32.6 48.2
vertex 136.25 33.37 53.2
endloop
endfacet
facet normal 0.572 0.82 0.026
outer loop
vertex 136.25 33.37 53.2
vertex 137.58 32.6 48.2
vertex 136.19 33.57 48.2
endloop
endfacet
facet normal 0.973 -0.228 -0.021
outer loop
vertex 136.25 33.37 53.2
vertex 136.19 33.57 48.2
vertex 136.66 35.12 53.2
endloop
endfacet
facet normal 0.958 -0.286 -0.002
outer loop
vertex 136.66 35.12 53.2
vertex 136.19 33.57 48.2
vertex 136.64 35.08 48.2
endloop
endfacet
facet normal 0.024 -1 0.008
outer loop
vertex 136.66 35.12 53.2
vertex 136.64 35.08 48.2
vertex 138.34 35.12 48.2
endloop
endfacet
facet normal 0.006 -1 0.002
outer loop
vertex 136.66 35.12 53.2
vertex 138.34 35.12 48.2
vertex 138.25 35.13 53.2
endloop
endfacet
facet normal -0.896 -0.444 -0.015
outer loop
vertex 138.25 35.13 53.2
vertex 138.34 35.12 48.2
vertex 138.85 33.92 53.2
endloop
endfacet
facet normal -0.956 -0.291 0.028
outer loop
vertex 138.85 33.92 53.2
vertex 138.34 35.12 48.2
vertex 138.8 33.61 48.2
endloop
endfacet
facet normal -0.672 0.74 -0.017
outer loop
vertex 43.86 -34.32 53.2
vertex 43.78 -34.51 48.2
vertex 42.77 -35.31 53.2
endloop
endfacet
facet normal -0.573 0.819 0.015
outer loop
vertex 42.77 -35.31 53.2
vertex 43.78 -34.51 48.2
vertex 42.58 -35.35 48.2
endloop
endfacet
facet normal 0.354 0.935 -0.021
outer loop
vertex 42.77 -35.31 53.2
vertex 42.58 -35.35 48.2
vertex 41.29 -34.75 53.2
endloop
endfacet
facet normal 0.477 0.879 0.018
outer loop
vertex 41.29 -34.75 53.2
vertex 42.58 -35.35 48.2
vertex 41.29 -34.65 48.2
endloop
endfacet
facet normal 0.989 -0.148 -0.003
outer loop
vertex 41.29 -34.75 53.2
vertex 41.29 -34.65 48.2
vertex 41.54 -32.98 48.2
endloop
endfacet
facet normal 0.981 -0.194 -0.02
outer loop
vertex 41.29 -34.75 53.2
vertex 41.54 -32.98 48.2
vertex 41.66 -32.88 53.2
endloop
endfacet
facet normal 0.055 -0.998 0.019
outer loop
vertex 41.66 -32.88 53.2
vertex 41.54 -32.98 48.2
vertex 43.34 -32.88 48.2
endloop
endfacet
facet normal 0.006 -1 0.002
outer loop
vertex 41.66 -32.88 53.2
vertex 43.34 -32.88 48.2
vertex 43.25 -32.87 53.2
endloop
endfacet
facet normal -0.922 -0.388 -0.016
outer loop
vertex 43.25 -32.87 53.2
vertex 43.34 -32.88 48.2
vertex 43.86 -34.32 53.2
endloop
endfacet
facet normal -0.965 -0.261 0.025
outer loop
vertex 43.86 -34.32 53.2
vertex 43.34 -32.88 48.2
vertex 43.78 -34.51 48.2
endloop
endfacet
facet normal -0.993 -0.094 0.071
outer loop
vertex 138.8 -33.61 53.2
vertex 138.37 -32.83 48.2
vertex 138.57 -34.95 48.2
endloop
endfacet
facet normal -0.972 0.236 -0.018
outer loop
vertex 138.8 -33.61 53.2
vertex 138.57 -34.95 48.2
vertex 138.48 -34.93 53.2
endloop
endfacet
facet normal -0.26 0.966 -0.009
outer loop
vertex 138.48 -34.93 53.2
vertex 138.57 -34.95 48.2
vertex 137.07 -35.31 53.2
endloop
endfacet
facet normal -0.089 0.995 0.045
outer loop
vertex 137.07 -35.31 53.2
vertex 138.57 -34.95 48.2
vertex 136.66 -35.12 48.2
endloop
endfacet
facet normal 0.819 0.572 -0.045
outer loop
vertex 137.07 -35.31 53.2
vertex 136.66 -35.12 48.2
vertex 136.1 -33.92 53.2
endloop
endfacet
facet normal 0.979 0.194 0.063
outer loop
vertex 136.1 -33.92 53.2
vertex 136.66 -35.12 48.2
vertex 136.29 -33.25 48.2
endloop
endfacet
facet normal 0.703 -0.708 -0.068
outer loop
vertex 136.1 -33.92 53.2
vertex 136.29 -33.25 48.2
vertex 137.46 -32.57 53.2
endloop
endfacet
facet normal 0.197 -0.977 0.087
outer loop
vertex 137.46 -32.57 53.2
vertex 136.29 -33.25 48.2
vertex 138.37 -32.83 48.2
endloop
endfacet
facet normal -0.612 -0.788 -0.07
outer loop
vertex 137.46 -32.57 53.2
vertex 138.37 -32.83 48.2
vertex 138.8 -33.61 53.2
endloop
endfacet
facet normal -0.264 0.964 -0.007
outer loop
vertex 137.28 38.04 53.2
vertex 137.6 38.09 48.2
vertex 128.31 35.58 53.2
endloop
endfacet
facet normal -0.254 0.967 0.013
outer loop
vertex 128.31 35.58 53.2
vertex 137.6 38.09 48.2
vertex 126.77 35.24 48.2
endloop
endfacet
facet normal -0.123 0.992 -0.03
outer loop
vertex 128.31 35.58 53.2
vertex 126.77 35.24 48.2
vertex 116.02 34.06 53.2
endloop
endfacet
facet normal -0.102 0.995 0.016
outer loop
vertex 116.02 34.06 53.2
vertex 126.77 35.24 48.2
vertex 115.03 34.04 48.2
endloop
endfacet
facet normal 0.481 -0.876 -0.022
outer loop
vertex 137.91 29.89 53.2
vertex 137.65 29.87 48.2
vertex 140.89 31.65 48.2
endloop
endfacet
facet normal 0.54 -0.842 0.025
outer loop
vertex 137.91 29.89 53.2
vertex 140.89 31.65 48.2
vertex 141.06 31.91 53.2
endloop
endfacet
facet normal 0.98 -0.199 -0.023
outer loop
vertex 141.06 31.91 53.2
vertex 140.89 31.65 48.2
vertex 141.51 34.7 48.2
endloop
endfacet
facet normal 0.992 -0.125 0.019
outer loop
vertex 141.06 31.91 53.2
vertex 141.51 34.7 48.2
vertex 141.45 35 53.2
endloop
endfacet
facet normal 0.875 0.484 -0.019
outer loop
vertex 141.45 35 53.2
vertex 141.51 34.7 48.2
vertex 140.22 37.03 48.2
endloop
endfacet
facet normal 0.824 0.566 0.027
outer loop
vertex 141.45 35 53.2
vertex 140.22 37.03 48.2
vertex 139.81 37.39 53.2
endloop
endfacet
facet normal 0.375 0.926 -0.036
outer loop
vertex 139.81 37.39 53.2
vertex 140.22 37.03 48.2
vertex 137.6 38.09 48.2
endloop
endfacet
facet normal 0.249 0.968 0.026
outer loop
vertex 139.81 37.39 53.2
vertex 137.6 38.09 48.2
vertex 137.28 38.04 53.2
endloop
endfacet
facet normal 1 -0.002 -0.024
outer loop
vertex 137.53 -29.96 48.2
vertex 137.65 29.87 48.2
vertex 137.65 -29.87 53.2
endloop
endfacet
facet normal 0.999 -0.004 -0.052
outer loop
vertex 137.65 -29.87 53.2
vertex 137.65 29.87 48.2
vertex 137.91 29.89 53.2
endloop
endfacet
facet normal 0.441 -0.897 -0.011
outer loop
vertex 137.78 -38.12 53.2
vertex 137.72 -38.09 48.2
vertex 140.67 -36.64 48.2
endloop
endfacet
facet normal 0.49 -0.872 0.025
outer loop
vertex 137.78 -38.12 53.2
vertex 140.67 -36.64 48.2
vertex 140.86 -36.39 53.2
endloop
endfacet
facet normal 0.969 -0.247 -0.024
outer loop
vertex 140.86 -36.39 53.2
vertex 140.67 -36.64 48.2
vertex 141.55 -33.19 48.2
endloop
endfacet
facet normal 0.981 -0.192 0.013
outer loop
vertex 140.86 -36.39 53.2
vertex 141.55 -33.19 48.2
vertex 141.5 -33.12 53.2
endloop
endfacet
facet normal 0.854 0.52 0.001
outer loop
vertex 141.5 -33.12 53.2
vertex 141.55 -33.19 48.2
vertex 140.22 -31.02 53.2
endloop
endfacet
facet normal 0.822 0.568 -0.028
outer loop
vertex 140.22 -31.02 53.2
vertex 141.55 -33.19 48.2
vertex 139.78 -30.63 48.2
endloop
endfacet
facet normal 0.408 0.912 0.035
outer loop
vertex 140.22 -31.02 53.2
vertex 139.78 -30.63 48.2
vertex 137.65 -29.87 53.2
endloop
endfacet
facet normal 0.285 0.958 -0.024
outer loop
vertex 137.65 -29.87 53.2
vertex 139.78 -30.63 48.2
vertex 137.53 -29.96 48.2
endloop
endfacet
facet normal -0.153 -0.986 0.065
outer loop
vertex 121.53 -34.37 53.2
vertex 117.87 -34.13 48.2
vertex 130.15 -36.04 48.2
endloop
endfacet
facet normal -0.224 -0.973 -0.062
outer loop
vertex 121.53 -34.37 53.2
vertex 130.15 -36.04 48.2
vertex 137.78 -38.12 53.2
endloop
endfacet
facet normal -0.261 -0.965 -0.003
outer loop
vertex 137.78 -38.12 53.2
vertex 130.15 -36.04 48.2
vertex 137.72 -38.09 48.2
endloop
endfacet
facet normal -0.002 -0.999 -0.052
outer loop
vertex 64.97 -34.04 48.2
vertex 117.87 -34.13 48.2
vertex 59.33 -34.29 53.2
endloop
endfacet
facet normal -0.001 -0.999 -0.047
outer loop
vertex 59.33 -34.29 53.2
vertex 117.87 -34.13 48.2
vertex 121.53 -34.37 53.2
endloop
endfacet
facet normal 0.248 -0.969 0.005
outer loop
vertex 41.76 -38.15 53.2
vertex 41.98 -38.12 48.2
vertex 53.22 -35.24 48.2
endloop
endfacet
facet normal 0.214 -0.974 -0.076
outer loop
vertex 41.76 -38.15 53.2
vertex 53.22 -35.24 48.2
vertex 59.33 -34.29 53.2
endloop
endfacet
facet normal 0.101 -0.993 0.065
outer loop
vertex 59.33 -34.29 53.2
vertex 53.22 -35.24 48.2
vertex 64.97 -34.04 48.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 56.5 -29 48.2
vertex 42.41 -13.44 48.2
vertex 56.5 3 48.2
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 123.5 -29 48.2
vertex 64.97 -34.04 48.2
vertex 56.5 -29 48.2
endloop
endfacet
facet normal -0 -0 -1
outer loop
vertex 123.5 3 48.2
vertex 137.53 -29.96 48.2
vertex 123.5 -29 48.2
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 123.5 -29 48.2
vertex 137.53 -29.96 48.2
vertex 136.29 -33.25 48.2
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 123.5 -29 48.2
vertex 136.29 -33.25 48.2
vertex 130.15 -36.04 48.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 56.5 3 48.2
vertex 115.03 34.04 48.2
vertex 123.5 3 48.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 123.5 3 48.2
vertex 115.03 34.04 48.2
vertex 126.77 35.24 48.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 123.5 3 48.2
vertex 126.77 35.24 48.2
vertex 137.65 29.87 48.2
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 126.77 35.24 48.2
vertex 136.64 35.08 48.2
vertex 136.19 33.57 48.2
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 137.6 38.09 48.2
vertex 136.64 35.08 48.2
vertex 126.77 35.24 48.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 136.64 35.08 48.2
vertex 137.6 38.09 48.2
vertex 138.34 35.12 48.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 138.34 35.12 48.2
vertex 137.6 38.09 48.2
vertex 140.22 37.03 48.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 138.34 35.12 48.2
vertex 140.22 37.03 48.2
vertex 141.51 34.7 48.2
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 138.34 35.12 48.2
vertex 141.51 34.7 48.2
vertex 138.8 33.61 48.2
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 138.8 33.61 48.2
vertex 141.51 34.7 48.2
vertex 140.89 31.65 48.2
endloop
endfacet
facet normal -0 -0 -1
outer loop
vertex 138.8 33.61 48.2
vertex 140.89 31.65 48.2
vertex 137.58 32.6 48.2
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 137.58 32.6 48.2
vertex 140.89 31.65 48.2
vertex 137.65 29.87 48.2
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 137.65 29.87 48.2
vertex 137.53 -29.96 48.2
vertex 123.5 3 48.2
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 137.53 -29.96 48.2
vertex 138.37 -32.83 48.2
vertex 136.29 -33.25 48.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 138.37 -32.83 48.2
vertex 137.53 -29.96 48.2
vertex 139.78 -30.63 48.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 138.37 -32.83 48.2
vertex 139.78 -30.63 48.2
vertex 141.55 -33.19 48.2
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 138.37 -32.83 48.2
vertex 141.55 -33.19 48.2
vertex 138.57 -34.95 48.2
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 138.57 -34.95 48.2
vertex 141.55 -33.19 48.2
vertex 140.67 -36.64 48.2
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 138.57 -34.95 48.2
vertex 140.67 -36.64 48.2
vertex 137.72 -38.09 48.2
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 138.57 -34.95 48.2
vertex 137.72 -38.09 48.2
vertex 136.66 -35.12 48.2
endloop
endfacet
facet normal -0 -0 -1
outer loop
vertex 136.66 -35.12 48.2
vertex 137.72 -38.09 48.2
vertex 130.15 -36.04 48.2
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 136.66 -35.12 48.2
vertex 130.15 -36.04 48.2
vertex 136.29 -33.25 48.2
endloop
endfacet
facet normal -0 -0 -1
outer loop
vertex 123.5 -29 48.2
vertex 130.15 -36.04 48.2
vertex 117.87 -34.13 48.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 117.87 -34.13 48.2
vertex 64.97 -34.04 48.2
vertex 123.5 -29 48.2
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 56.5 -29 48.2
vertex 64.97 -34.04 48.2
vertex 53.22 -35.24 48.2
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 56.5 -29 48.2
vertex 53.22 -35.24 48.2
vertex 43.34 -32.88 48.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 53.22 -35.24 48.2
vertex 43.78 -34.51 48.2
vertex 43.34 -32.88 48.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 41.98 -38.12 48.2
vertex 42.58 -35.35 48.2
vertex 53.22 -35.24 48.2
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 53.22 -35.24 48.2
vertex 42.58 -35.35 48.2
vertex 43.78 -34.51 48.2
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 42.58 -35.35 48.2
vertex 41.98 -38.12 48.2
vertex 39.23 -36.42 48.2
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 42.58 -35.35 48.2
vertex 39.23 -36.42 48.2
vertex 41.29 -34.65 48.2
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 41.29 -34.65 48.2
vertex 39.23 -36.42 48.2
vertex 38.44 -33.97 48.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 41.29 -34.65 48.2
vertex 38.44 -33.97 48.2
vertex 41.54 -32.98 48.2
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 41.54 -32.98 48.2
vertex 38.44 -33.97 48.2
vertex 40.69 -25.73 48.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 41.54 -32.98 48.2
vertex 40.69 -25.73 48.2
vertex 43.34 -32.88 48.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 43.34 -32.88 48.2
vertex 40.69 -25.73 48.2
vertex 56.5 -29 48.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 56.5 -29 48.2
vertex 40.69 -25.73 48.2
vertex 42.41 -13.44 48.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 42.41 -13.44 48.2
vertex 42.36 14.28 48.2
vertex 56.5 3 48.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 56.5 3 48.2
vertex 42.36 14.28 48.2
vertex 63.06 34.09 48.2
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 63.06 34.09 48.2
vertex 42.36 14.28 48.2
vertex 40.59 26.07 48.2
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 63.06 34.09 48.2
vertex 40.59 26.07 48.2
vertex 50.77 35.81 48.2
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 50.77 35.81 48.2
vertex 40.59 26.07 48.2
vertex 42.82 32.64 48.2
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 42.82 32.64 48.2
vertex 40.59 26.07 48.2
vertex 41.45 33.17 48.2
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 41.45 33.17 48.2
vertex 40.59 26.07 48.2
vertex 38.38 34.52 48.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 41.45 33.17 48.2
vertex 38.38 34.52 48.2
vertex 41.2 34.39 48.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 41.2 34.39 48.2
vertex 38.38 34.52 48.2
vertex 42.42 35.4 48.2
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 42.42 35.4 48.2
vertex 38.38 34.52 48.2
vertex 40.08 37.27 48.2
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 40.08 37.27 48.2
vertex 42.53 38.06 48.2
vertex 42.42 35.4 48.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 42.42 35.4 48.2
vertex 42.53 38.06 48.2
vertex 50.77 35.81 48.2
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 42.42 35.4 48.2
vertex 50.77 35.81 48.2
vertex 43.91 34.21 48.2
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 43.91 34.21 48.2
vertex 50.77 35.81 48.2
vertex 42.82 32.64 48.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 56.5 3 48.2
vertex 63.06 34.09 48.2
vertex 115.03 34.04 48.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 126.77 35.24 48.2
vertex 136.19 33.57 48.2
vertex 137.65 29.87 48.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 137.65 29.87 48.2
vertex 136.19 33.57 48.2
vertex 137.58 32.6 48.2
endloop
endfacet
endsolid ISKRa
```

| Device | Full-resolution assembly | Individual parts for printing |
| --- | --- | --- |
| SOS transmitter | [View in 3D](./models/transmitter.stl) | [Body](./models/transmitter/body.stl), [cover](./models/transmitter/cover.stl) |
| Receiver | [View in 3D](./models/receiver.stl) | [Back](./models/receiver/back.stl), [body](./models/receiver/body.stl), [spacer](./models/receiver/spacer.stl), [display cover](./models/receiver/display-cover.stl) |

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

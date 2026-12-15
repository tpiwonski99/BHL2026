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
facet normal 0.939 0.343 -0.003
outer loop
vertex 12.24 56.02 30
vertex 12.01 56.35 0
vertex 11.7 57.5 30
endloop
endfacet
facet normal -0.092 -0.996 0
outer loop
vertex 14.79 59.66 30
vertex 13.6 59.77 30
vertex 14.79 59.66 0
endloop
endfacet
facet normal -0.502 -0.865 -0
outer loop
vertex 14.79 59.66 30
vertex 14.79 59.66 0
vertex 15.48 59.26 30
endloop
endfacet
facet normal -0.819 -0.574 -0.002
outer loop
vertex 15.48 59.26 30
vertex 15.76 58.98 0
vertex 16.16 58.29 30
endloop
endfacet
facet normal -0.962 -0.271 -0
outer loop
vertex 16.16 58.29 30
vertex 16.16 58.29 0
vertex 16.27 57.9 30
endloop
endfacet
facet normal -0.937 0.35 -0.001
outer loop
vertex 15.99 56.35 30
vertex 16.27 57.1 30
vertex 16.16 56.71 0
endloop
endfacet
facet normal -0.707 0.707 0.004
outer loop
vertex 15.99 56.35 30
vertex 16.16 56.71 0
vertex 15.15 55.51 30
endloop
endfacet
facet normal -0.765 0.644 0
outer loop
vertex 15.15 55.51 30
vertex 16.16 56.71 0
vertex 15.15 55.51 0
endloop
endfacet
facet normal -0.985 0.174 0.001
outer loop
vertex 16.3 57.5 0
vertex 16.16 56.71 0
vertex 16.27 57.1 30
endloop
endfacet
facet normal 0 -1 0.004
outer loop
vertex 13.21 59.66 0
vertex 14.79 59.66 0
vertex 13.6 59.77 30
endloop
endfacet
facet normal 0.502 -0.865 0
outer loop
vertex 13.21 59.66 0
vertex 12.52 59.26 30
vertex 12.52 59.26 0
endloop
endfacet
facet normal 0.937 -0.35 0
outer loop
vertex 12.01 58.65 0
vertex 12.01 58.65 30
vertex 11.73 57.9 0
endloop
endfacet
facet normal 1 -0 0.001
outer loop
vertex 11.73 57.1 0
vertex 11.73 57.9 0
vertex 11.7 57.5 30
endloop
endfacet
facet normal 0.644 0.765 0.003
outer loop
vertex 12.01 56.35 0
vertex 12.85 55.51 30
vertex 13.21 55.34 0
endloop
endfacet
facet normal -1 0 0.004
outer loop
vertex 16.27 57.9 30
vertex 16.16 58.29 0
vertex 16.27 57.1 30
endloop
endfacet
facet normal -0.26 0.966 -0.003
outer loop
vertex 14 55.2 30
vertex 15.15 55.51 30
vertex 14.4 55.23 0
endloop
endfacet
facet normal 0.092 0.996 0.002
outer loop
vertex 14 55.2 30
vertex 14.4 55.23 0
vertex 13.21 55.34 0
endloop
endfacet
facet normal 0.26 0.966 -0.002
outer loop
vertex 14 55.2 30
vertex 13.21 55.34 0
vertex 12.85 55.51 30
endloop
endfacet
facet normal 0.641 0.767 0.004
outer loop
vertex 12.24 56.02 30
vertex 12.85 55.51 30
vertex 12.01 56.35 0
endloop
endfacet
facet normal -0.574 -0.819 0.002
outer loop
vertex 15.48 59.26 30
vertex 14.79 59.66 0
vertex 15.76 58.98 0
endloop
endfacet
facet normal -0.865 -0.502 0
outer loop
vertex 16.16 58.29 30
vertex 15.76 58.98 0
vertex 16.16 58.29 0
endloop
endfacet
facet normal -0.35 0.937 0
outer loop
vertex 15.15 55.51 30
vertex 15.15 55.51 0
vertex 14.4 55.23 0
endloop
endfacet
facet normal 0.937 0.35 -0.004
outer loop
vertex 11.7 57.5 30
vertex 12.01 56.35 0
vertex 11.73 57.1 0
endloop
endfacet
facet normal 0.966 -0.26 -0.003
outer loop
vertex 11.7 57.5 30
vertex 11.73 57.9 0
vertex 12.01 58.65 30
endloop
endfacet
facet normal 0.767 -0.641 0
outer loop
vertex 12.01 58.65 30
vertex 12.01 58.65 0
vertex 12.52 59.26 30
endloop
endfacet
facet normal 0.767 -0.641 0
outer loop
vertex 12.52 59.26 30
vertex 12.01 58.65 0
vertex 12.52 59.26 0
endloop
endfacet
facet normal 0.427 -0.904 -0.002
outer loop
vertex 12.52 59.26 30
vertex 13.21 59.66 0
vertex 13.6 59.77 30
endloop
endfacet
facet normal -0.985 -0.174 -0.003
outer loop
vertex 16.16 58.29 0
vertex 16.3 57.5 0
vertex 16.27 57.1 30
endloop
endfacet
facet normal 0.07 -0.998 0
outer loop
vertex 14 53.5 0
vertex 14.57 53.54 0
vertex 14 53.5 30
endloop
endfacet
facet normal 0.14 -0.99 0.001
outer loop
vertex 14 53.5 30
vertex 14.57 53.54 0
vertex 15.13 53.66 30
endloop
endfacet
facet normal 0.482 -0.876 0.003
outer loop
vertex 15.13 53.66 30
vertex 15.66 53.86 0
vertex 16.62 54.48 30
endloop
endfacet
facet normal 1 -0 0
outer loop
vertex 17.96 56.93 30
vertex 17.96 56.93 0
vertex 17.96 58.07 30
endloop
endfacet
facet normal 0.96 0.282 0
outer loop
vertex 17.96 58.07 30
vertex 17.96 58.07 0
vertex 17.64 59.16 30
endloop
endfacet
facet normal -0.876 0.482 0.003
outer loop
vertex 10.98 60.12 30
vertex 10.63 59.66 0
vertex 10.16 58.63 30
endloop
endfacet
facet normal -0.99 0.14 0.001
outer loop
vertex 10 57.5 30
vertex 10.16 58.63 30
vertex 10.04 58.07 0
endloop
endfacet
facet normal -0.998 0.07 0
outer loop
vertex 10 57.5 30
vertex 10.04 58.07 0
vertex 10 57.5 0
endloop
endfacet
facet normal -0.754 0.657 -0.001
outer loop
vertex 10.63 59.66 0
vertex 10.98 60.12 30
vertex 11.38 60.52 0
endloop
endfacet
facet normal -0.543 0.84 0.004
outer loop
vertex 11.38 60.52 0
vertex 10.98 60.12 30
vertex 12.34 61.14 0
endloop
endfacet
facet normal -0.212 0.977 -0.003
outer loop
vertex 12.34 61.14 0
vertex 12.87 61.34 30
vertex 14 61.5 0
endloop
endfacet
facet normal 0.707 0.707 -0.003
outer loop
vertex 16.16 60.87 0
vertex 16.62 60.52 30
vertex 17.37 59.66 0
endloop
endfacet
facet normal 0.96 -0.282 0
outer loop
vertex 17.96 56.93 0
vertex 17.96 56.93 30
vertex 17.64 55.84 0
endloop
endfacet
facet normal 0.282 -0.96 -0.001
outer loop
vertex 15.66 53.86 0
vertex 15.13 53.66 30
vertex 14.57 53.54 0
endloop
endfacet
facet normal 0.6 -0.8 -0.003
outer loop
vertex 16.62 54.48 30
vertex 15.66 53.86 0
vertex 17.02 54.88 0
endloop
endfacet
facet normal 0.8 -0.6 0.003
outer loop
vertex 17.64 55.84 30
vertex 16.62 54.48 30
vertex 17.02 54.88 0
endloop
endfacet
facet normal 0.84 -0.543 0
outer loop
vertex 17.64 55.84 30
vertex 17.02 54.88 0
vertex 17.64 55.84 0
endloop
endfacet
facet normal 0.96 -0.282 0
outer loop
vertex 17.96 56.93 30
vertex 17.64 55.84 30
vertex 17.64 55.84 0
endloop
endfacet
facet normal 1 -0 0
outer loop
vertex 17.96 58.07 30
vertex 17.96 56.93 0
vertex 17.96 58.07 0
endloop
endfacet
facet normal 0.938 0.348 -0.003
outer loop
vertex 17.64 59.16 30
vertex 17.96 58.07 0
vertex 17.37 59.66 0
endloop
endfacet
facet normal 0.8 0.6 0.003
outer loop
vertex 16.62 60.52 30
vertex 17.64 59.16 30
vertex 17.37 59.66 0
endloop
endfacet
facet normal 0.606 0.796 0
outer loop
vertex 16.16 60.87 30
vertex 16.62 60.52 30
vertex 16.16 60.87 0
endloop
endfacet
facet normal 0.415 0.91 0
outer loop
vertex 16.16 60.87 30
vertex 16.16 60.87 0
vertex 15.13 61.34 0
endloop
endfacet
facet normal 0.415 0.91 0
outer loop
vertex 15.13 61.34 30
vertex 16.16 60.87 30
vertex 15.13 61.34 0
endloop
endfacet
facet normal 0.14 0.99 0
outer loop
vertex 15.13 61.34 30
vertex 15.13 61.34 0
vertex 14 61.5 0
endloop
endfacet
facet normal 0.14 0.99 0
outer loop
vertex 14 61.5 30
vertex 15.13 61.34 30
vertex 14 61.5 0
endloop
endfacet
facet normal -0.14 0.99 0
outer loop
vertex 12.87 61.34 30
vertex 14 61.5 30
vertex 14 61.5 0
endloop
endfacet
facet normal -0.415 0.91 0.001
outer loop
vertex 11.84 60.87 30
vertex 12.87 61.34 30
vertex 12.34 61.14 0
endloop
endfacet
facet normal -0.657 0.754 -0.004
outer loop
vertex 10.98 60.12 30
vertex 11.84 60.87 30
vertex 12.34 61.14 0
endloop
endfacet
facet normal -0.938 0.348 -0.003
outer loop
vertex 10.16 58.63 30
vertex 10.63 59.66 0
vertex 10.04 58.07 0
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 14 53.5 30
vertex 14 -53.5 30
vertex 14 53.5 0
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 14 53.5 0
vertex 14 -53.5 30
vertex 14 -53.5 0
endloop
endfacet
facet normal 0 1 -0
outer loop
vertex 10 57.5 0
vertex -134 57.5 0
vertex 10 57.5 30
endloop
endfacet
facet normal 0 1 -0
outer loop
vertex 10 57.5 30
vertex -134 57.5 0
vertex -134 57.5 30
endloop
endfacet
facet normal -0.343 0.939 -0.005
outer loop
vertex -136.52 55.74 30
vertex -137.21 55.34 0
vertex -138 55.2 30
endloop
endfacet
facet normal 0.174 0.985 -0.001
outer loop
vertex -138 55.2 30
vertex -138.4 55.23 0
vertex -138.79 55.34 30
endloop
endfacet
facet normal 0.502 0.865 0
outer loop
vertex -139.48 55.74 30
vertex -138.79 55.34 30
vertex -139.48 55.74 0
endloop
endfacet
facet normal 0.865 0.502 0
outer loop
vertex -139.48 55.74 30
vertex -139.48 55.74 0
vertex -140.27 57.1 30
endloop
endfacet
facet normal 0.819 0.574 -0.004
outer loop
vertex -140.27 57.1 30
vertex -139.48 55.74 0
vertex -140.16 56.71 0
endloop
endfacet
facet normal 0.865 -0.502 0
outer loop
vertex -140.16 58.29 30
vertex -139.76 58.98 0
vertex -139.76 58.98 30
endloop
endfacet
facet normal 0.641 -0.767 0
outer loop
vertex -139.76 58.98 30
vertex -139.76 58.98 0
vertex -139.15 59.49 30
endloop
endfacet
facet normal -0.343 -0.939 -0.004
outer loop
vertex -138 59.8 30
vertex -137.6 59.77 0
vertex -136.52 59.26 30
endloop
endfacet
facet normal -0.865 -0.502 -0.004
outer loop
vertex -136.52 59.26 30
vertex -136.01 58.65 0
vertex -135.73 57.9 30
endloop
endfacet
facet normal -0.996 0.092 0.002
outer loop
vertex -135.84 56.71 0
vertex -135.73 57.1 30
vertex -135.73 57.9 0
endloop
endfacet
facet normal 0.939 -0.343 0.005
outer loop
vertex -139.76 58.98 0
vertex -140.16 58.29 30
vertex -140.3 57.5 0
endloop
endfacet
facet normal -0.092 0.996 0.002
outer loop
vertex -138.4 55.23 0
vertex -138 55.2 30
vertex -137.21 55.34 0
endloop
endfacet
facet normal -0.574 0.819 0.002
outer loop
vertex -136.24 56.02 0
vertex -137.21 55.34 0
vertex -136.52 55.74 30
endloop
endfacet
facet normal -0.937 0.35 -0.001
outer loop
vertex -135.73 57.1 30
vertex -135.84 56.71 0
vertex -136.01 56.35 30
endloop
endfacet
facet normal -0.767 0.641 -0.001
outer loop
vertex -136.52 55.74 30
vertex -136.01 56.35 30
vertex -136.24 56.02 0
endloop
endfacet
facet normal 0.996 -0.092 -0.002
outer loop
vertex -140.27 57.1 30
vertex -140.3 57.5 0
vertex -140.16 58.29 30
endloop
endfacet
facet normal 0.574 -0.819 0.002
outer loop
vertex -139.15 59.49 30
vertex -139.76 58.98 0
vertex -138.79 59.66 0
endloop
endfacet
facet normal 0.26 -0.966 -0.002
outer loop
vertex -139.15 59.49 30
vertex -138.79 59.66 0
vertex -138 59.8 30
endloop
endfacet
facet normal -1 -0 -0
outer loop
vertex -135.73 57.9 30
vertex -135.73 57.9 0
vertex -135.73 57.1 30
endloop
endfacet
facet normal -0.865 0.502 0.001
outer loop
vertex -136.01 56.35 30
vertex -135.84 56.71 0
vertex -136.24 56.02 0
endloop
endfacet
facet normal 0.427 0.904 0.002
outer loop
vertex -138.79 55.34 30
vertex -138.4 55.23 0
vertex -139.48 55.74 0
endloop
endfacet
facet normal 0.985 0.174 0.001
outer loop
vertex -140.27 57.1 30
vertex -140.16 56.71 0
vertex -140.3 57.5 0
endloop
endfacet
facet normal 0.092 -0.996 0.002
outer loop
vertex -138 59.8 30
vertex -138.79 59.66 0
vertex -137.6 59.77 0
endloop
endfacet
facet normal -0.35 -0.937 -0.003
outer loop
vertex -136.52 59.26 30
vertex -137.6 59.77 0
vertex -136.85 59.49 0
endloop
endfacet
facet normal -0.707 -0.707 0.002
outer loop
vertex -136.52 59.26 30
vertex -136.85 59.49 0
vertex -136.01 58.65 0
endloop
endfacet
facet normal -0.937 -0.35 0
outer loop
vertex -135.73 57.9 30
vertex -136.01 58.65 0
vertex -135.73 57.9 0
endloop
endfacet
facet normal 0.99 0.14 0
outer loop
vertex -134 57.5 0
vertex -134.16 58.63 0
vertex -134 57.5 30
endloop
endfacet
facet normal 0.07 0.998 0
outer loop
vertex -136.87 61.34 30
vertex -136.87 61.34 0
vertex -138.57 61.46 30
endloop
endfacet
facet normal -0.543 -0.84 0.004
outer loop
vertex -139.66 53.86 0
vertex -139.13 53.66 30
vertex -140.62 54.48 0
endloop
endfacet
facet normal -0.482 0.876 -0.003
outer loop
vertex -140.62 60.52 0
vertex -139.66 61.14 30
vertex -139.13 61.34 0
endloop
endfacet
facet normal 0 1 -0.004
outer loop
vertex -139.13 61.34 0
vertex -138.57 61.46 30
vertex -136.87 61.34 0
endloop
endfacet
facet normal 0.657 0.754 -0
outer loop
vertex -135.84 60.87 0
vertex -135.84 60.87 30
vertex -134.98 60.12 0
endloop
endfacet
facet normal 0.99 0.14 0
outer loop
vertex -134.16 58.63 30
vertex -134 57.5 30
vertex -134.16 58.63 0
endloop
endfacet
facet normal 0.876 0.482 0
outer loop
vertex -134.98 60.12 30
vertex -134.16 58.63 30
vertex -134.16 58.63 0
endloop
endfacet
facet normal 0.876 0.482 0
outer loop
vertex -134.98 60.12 30
vertex -134.16 58.63 0
vertex -134.98 60.12 0
endloop
endfacet
facet normal 0.657 0.754 0
outer loop
vertex -135.84 60.87 30
vertex -134.98 60.12 30
vertex -134.98 60.12 0
endloop
endfacet
facet normal 0.415 0.91 0
outer loop
vertex -136.87 61.34 30
vertex -135.84 60.87 30
vertex -135.84 60.87 0
endloop
endfacet
facet normal 0.415 0.91 0
outer loop
vertex -136.87 61.34 30
vertex -135.84 60.87 0
vertex -136.87 61.34 0
endloop
endfacet
facet normal -0.282 0.96 0.001
outer loop
vertex -138.57 61.46 30
vertex -139.13 61.34 0
vertex -139.66 61.14 30
endloop
endfacet
facet normal -0.654 0.756 0.005
outer loop
vertex -141.37 59.66 30
vertex -139.66 61.14 30
vertex -140.62 60.52 0
endloop
endfacet
facet normal -0.754 0.657 0
outer loop
vertex -141.37 59.66 30
vertex -140.62 60.52 0
vertex -141.37 59.66 0
endloop
endfacet
facet normal -0.91 0.415 0
outer loop
vertex -141.84 58.63 30
vertex -141.37 59.66 30
vertex -141.37 59.66 0
endloop
endfacet
facet normal -0.938 0.348 -0.003
outer loop
vertex -141.84 58.63 30
vertex -141.37 59.66 0
vertex -141.96 58.07 0
endloop
endfacet
facet normal -0.99 0.14 0.001
outer loop
vertex -142 57.5 30
vertex -141.84 58.63 30
vertex -141.96 58.07 0
endloop
endfacet
facet normal -1 -0 -0.001
outer loop
vertex -142 57.5 30
vertex -141.96 58.07 0
vertex -141.96 56.93 0
endloop
endfacet
facet normal -0.977 -0.212 0.003
outer loop
vertex -141.64 55.84 30
vertex -142 57.5 30
vertex -141.96 56.93 0
endloop
endfacet
facet normal -0.96 -0.282 0
outer loop
vertex -141.64 55.84 30
vertex -141.96 56.93 0
vertex -141.64 55.84 0
endloop
endfacet
facet normal -0.8 -0.6 -0
outer loop
vertex -141.64 55.84 30
vertex -141.64 55.84 0
vertex -140.62 54.48 0
endloop
endfacet
facet normal -0.84 -0.543 -0.004
outer loop
vertex -141.02 54.88 30
vertex -141.64 55.84 30
vertex -140.62 54.48 0
endloop
endfacet
facet normal -0.657 -0.754 0.001
outer loop
vertex -140.16 54.13 30
vertex -141.02 54.88 30
vertex -140.62 54.48 0
endloop
endfacet
facet normal -0.415 -0.91 -0.004
outer loop
vertex -140.16 54.13 30
vertex -140.62 54.48 0
vertex -139.13 53.66 30
endloop
endfacet
facet normal -0.14 -0.99 -0.004
outer loop
vertex -138 53.5 30
vertex -139.13 53.66 30
vertex -139.66 53.86 0
endloop
endfacet
facet normal -0.212 -0.977 0
outer loop
vertex -138 53.5 30
vertex -139.66 53.86 0
vertex -138 53.5 0
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -138 53.5 0
vertex -138 -53.5 0
vertex -138 53.5 30
endloop
endfacet
facet normal -1 -0 0
outer loop
vertex -138 53.5 30
vertex -138 -53.5 0
vertex -138 -53.5 30
endloop
endfacet
facet normal 0.819 0.574 0.002
outer loop
vertex 11.84 -58.29 0
vertex 12.24 -58.98 30
vertex 12.52 -59.26 0
endloop
endfacet
facet normal -0.343 0.939 0.004
outer loop
vertex 14 -59.8 0
vertex 14.4 -59.77 30
vertex 15.48 -59.26 0
endloop
endfacet
facet normal -0.819 0.574 0
outer loop
vertex 15.48 -59.26 0
vertex 15.48 -59.26 30
vertex 16.16 -58.29 0
endloop
endfacet
facet normal -0.937 -0.35 0.001
outer loop
vertex 16.27 -57.1 0
vertex 16.16 -56.71 30
vertex 15.99 -56.35 0
endloop
endfacet
facet normal -0.5 -0.866 0.01
outer loop
vertex 15.99 -56.35 0
vertex 15.15 -55.51 30
vertex 14 -55.2 0
endloop
endfacet
facet normal 0.707 -0.707 0.002
outer loop
vertex 12.85 -55.51 0
vertex 12.52 -55.74 30
vertex 12.01 -56.35 0
endloop
endfacet
facet normal 0.937 -0.35 0
outer loop
vertex 11.73 -57.1 0
vertex 12.01 -56.35 0
vertex 11.73 -57.1 30
endloop
endfacet
facet normal -0.26 -0.966 -0
outer loop
vertex 14 -55.2 30
vertex 14 -55.2 0
vertex 15.15 -55.51 30
endloop
endfacet
facet normal -0.765 -0.644 -0.003
outer loop
vertex 16.16 -56.71 30
vertex 15.15 -55.51 30
vertex 15.99 -56.35 0
endloop
endfacet
facet normal -0.996 -0.092 -0.002
outer loop
vertex 16.16 -56.71 30
vertex 16.27 -57.1 0
vertex 16.27 -57.9 30
endloop
endfacet
facet normal -0.427 0.904 0
outer loop
vertex 15.48 -59.26 30
vertex 15.48 -59.26 0
vertex 14.4 -59.77 30
endloop
endfacet
facet normal 0.502 0.865 -0.003
outer loop
vertex 13.6 -59.77 30
vertex 12.52 -59.26 0
vertex 12.24 -58.98 30
endloop
endfacet
facet normal 0.26 -0.966 0
outer loop
vertex 14 -55.2 0
vertex 14 -55.2 30
vertex 12.85 -55.51 0
endloop
endfacet
facet normal 0.343 0.939 0.004
outer loop
vertex 14 -59.8 0
vertex 12.52 -59.26 0
vertex 13.6 -59.77 30
endloop
endfacet
facet normal 0.343 -0.939 -0.003
outer loop
vertex 12.85 -55.51 0
vertex 14 -55.2 30
vertex 12.52 -55.74 30
endloop
endfacet
facet normal 0.865 -0.502 -0.004
outer loop
vertex 12.01 -56.35 0
vertex 12.52 -55.74 30
vertex 11.73 -57.1 30
endloop
endfacet
facet normal 0.996 0.092 -0
outer loop
vertex 11.73 -57.1 0
vertex 11.73 -57.1 30
vertex 11.84 -58.29 0
endloop
endfacet
facet normal 1 0 0.004
outer loop
vertex 11.84 -58.29 0
vertex 11.73 -57.1 30
vertex 11.73 -57.9 30
endloop
endfacet
facet normal 0.904 0.427 -0.002
outer loop
vertex 11.84 -58.29 0
vertex 11.73 -57.9 30
vertex 12.24 -58.98 30
endloop
endfacet
facet normal 0 1 -0.001
outer loop
vertex 14 -59.8 0
vertex 13.6 -59.77 30
vertex 14.4 -59.77 30
endloop
endfacet
facet normal -0.865 0.502 -0.003
outer loop
vertex 16.16 -58.29 0
vertex 15.48 -59.26 30
vertex 16.27 -57.9 30
endloop
endfacet
facet normal -0.996 0.092 0.002
outer loop
vertex 16.16 -58.29 0
vertex 16.27 -57.9 30
vertex 16.27 -57.1 0
endloop
endfacet
facet normal -0.8 -0.6 -0
outer loop
vertex 10.36 -59.16 30
vertex 10.36 -59.16 0
vertex 11.38 -60.52 30
endloop
endfacet
facet normal 0.977 -0.212 0
outer loop
vertex 17.64 -59.16 30
vertex 17.64 -59.16 0
vertex 18 -57.5 30
endloop
endfacet
facet normal 0.96 0.28 0.004
outer loop
vertex 18 -57.5 30
vertex 17.96 -56.93 0
vertex 17.37 -55.34 30
endloop
endfacet
facet normal 0.754 0.657 -0
outer loop
vertex 17.37 -55.34 30
vertex 16.62 -54.48 0
vertex 16.62 -54.48 30
endloop
endfacet
facet normal 0.99 -0.142 -0.004
outer loop
vertex 17.64 -59.16 0
vertex 17.96 -56.93 0
vertex 18 -57.5 30
endloop
endfacet
facet normal -0.977 -0.212 0
outer loop
vertex 10.36 -59.16 0
vertex 10.36 -59.16 30
vertex 10 -57.5 0
endloop
endfacet
facet normal -0.977 -0.212 0
outer loop
vertex 10 -57.5 0
vertex 10.36 -59.16 30
vertex 10 -57.5 30
endloop
endfacet
facet normal -0.8 -0.6 0
outer loop
vertex 11.38 -60.52 30
vertex 10.36 -59.16 0
vertex 11.38 -60.52 0
endloop
endfacet
facet normal -0.482 -0.876 -0
outer loop
vertex 12.87 -61.34 30
vertex 11.38 -60.52 30
vertex 11.38 -60.52 0
endloop
endfacet
facet normal -0.482 -0.876 0
outer loop
vertex 12.87 -61.34 30
vertex 11.38 -60.52 0
vertex 12.87 -61.34 0
endloop
endfacet
facet normal -0.14 -0.99 -0
outer loop
vertex 12.87 -61.34 30
vertex 12.87 -61.34 0
vertex 14 -61.5 0
endloop
endfacet
facet normal -0.07 -0.998 0.003
outer loop
vertex 14.57 -61.46 30
vertex 12.87 -61.34 30
vertex 14 -61.5 0
endloop
endfacet
facet normal 0.212 -0.977 -0.003
outer loop
vertex 14.57 -61.46 30
vertex 14 -61.5 0
vertex 15.66 -61.14 0
endloop
endfacet
facet normal 0.282 -0.96 0
outer loop
vertex 15.66 -61.14 30
vertex 14.57 -61.46 30
vertex 15.66 -61.14 0
endloop
endfacet
facet normal 0.543 -0.84 0
outer loop
vertex 16.62 -60.52 30
vertex 15.66 -61.14 30
vertex 15.66 -61.14 0
endloop
endfacet
facet normal 0.543 -0.84 0
outer loop
vertex 16.62 -60.52 30
vertex 15.66 -61.14 0
vertex 16.62 -60.52 0
endloop
endfacet
facet normal 0.8 -0.6 0
outer loop
vertex 17.64 -59.16 30
vertex 16.62 -60.52 30
vertex 16.62 -60.52 0
endloop
endfacet
facet normal 0.8 -0.6 0
outer loop
vertex 17.64 -59.16 30
vertex 16.62 -60.52 0
vertex 17.64 -59.16 0
endloop
endfacet
facet normal 0.959 0.282 0.004
outer loop
vertex 17.37 -55.34 30
vertex 17.96 -56.93 0
vertex 17.64 -55.84 0
endloop
endfacet
facet normal 0.8 0.6 -0.003
outer loop
vertex 16.62 -54.48 0
vertex 17.37 -55.34 30
vertex 17.64 -55.84 0
endloop
endfacet
facet normal 0.543 0.84 0
outer loop
vertex 15.66 -53.86 30
vertex 16.62 -54.48 30
vertex 16.62 -54.48 0
endloop
endfacet
facet normal 0.482 0.876 -0.003
outer loop
vertex 15.66 -53.86 30
vertex 16.62 -54.48 0
vertex 15.13 -53.66 0
endloop
endfacet
facet normal 0.212 0.977 0.003
outer loop
vertex 14 -53.5 30
vertex 15.66 -53.86 30
vertex 15.13 -53.66 0
endloop
endfacet
facet normal 0.14 0.99 0
outer loop
vertex 14 -53.5 30
vertex 15.13 -53.66 0
vertex 14 -53.5 0
endloop
endfacet
facet normal -0 -1 -0
outer loop
vertex 10 -57.5 30
vertex -134 -57.5 30
vertex 10 -57.5 0
endloop
endfacet
facet normal -0 -1 -0
outer loop
vertex 10 -57.5 0
vertex -134 -57.5 30
vertex -134 -57.5 0
endloop
endfacet
facet normal -0.14 0.99 0
outer loop
vertex -138 -53.5 0
vertex -139.13 -53.66 0
vertex -138 -53.5 30
endloop
endfacet
facet normal 0.99 -0.14 0
outer loop
vertex -134 -57.5 30
vertex -134.16 -58.63 30
vertex -134 -57.5 0
endloop
endfacet
facet normal -0.212 0.977 0.003
outer loop
vertex -139.66 -53.86 30
vertex -138 -53.5 30
vertex -139.13 -53.66 0
endloop
endfacet
facet normal -0.415 0.91 -0.001
outer loop
vertex -139.66 -53.86 30
vertex -139.13 -53.66 0
vertex -140.16 -54.13 0
endloop
endfacet
facet normal -0.543 0.84 0.001
outer loop
vertex -140.62 -54.48 30
vertex -139.66 -53.86 30
vertex -140.16 -54.13 0
endloop
endfacet
facet normal -0.657 0.754 -0.001
outer loop
vertex -140.62 -54.48 30
vertex -140.16 -54.13 0
vertex -141.02 -54.88 0
endloop
endfacet
facet normal -0.8 0.6 0.003
outer loop
vertex -141.64 -55.84 30
vertex -140.62 -54.48 30
vertex -141.02 -54.88 0
endloop
endfacet
facet normal -0.84 0.543 0
outer loop
vertex -141.64 -55.84 30
vertex -141.02 -54.88 0
vertex -141.64 -55.84 0
endloop
endfacet
facet normal -0.96 0.282 0
outer loop
vertex -141.64 -55.84 30
vertex -141.64 -55.84 0
vertex -141.96 -56.93 0
endloop
endfacet
facet normal -0.96 0.282 0
outer loop
vertex -141.96 -56.93 30
vertex -141.64 -55.84 30
vertex -141.96 -56.93 0
endloop
endfacet
facet normal -1 -0 -0
outer loop
vertex -141.96 -56.93 30
vertex -141.96 -56.93 0
vertex -141.96 -58.07 0
endloop
endfacet
facet normal -1 0 -0
outer loop
vertex -141.96 -58.07 30
vertex -141.96 -56.93 30
vertex -141.96 -58.07 0
endloop
endfacet
facet normal -0.96 -0.282 -0
outer loop
vertex -141.96 -58.07 30
vertex -141.96 -58.07 0
vertex -141.64 -59.16 0
endloop
endfacet
facet normal -0.96 -0.282 0
outer loop
vertex -141.64 -59.16 30
vertex -141.96 -58.07 30
vertex -141.64 -59.16 0
endloop
endfacet
facet normal -0.84 -0.543 -0
outer loop
vertex -141.64 -59.16 30
vertex -141.64 -59.16 0
vertex -141.02 -60.12 0
endloop
endfacet
facet normal -0.84 -0.543 0
outer loop
vertex -141.02 -60.12 30
vertex -141.64 -59.16 30
vertex -141.02 -60.12 0
endloop
endfacet
facet normal -0.657 -0.754 -0
outer loop
vertex -141.02 -60.12 30
vertex -141.02 -60.12 0
vertex -140.16 -60.87 0
endloop
endfacet
facet normal -0.657 -0.754 0
outer loop
vertex -140.16 -60.87 30
vertex -141.02 -60.12 30
vertex -140.16 -60.87 0
endloop
endfacet
facet normal -0.415 -0.91 -0
outer loop
vertex -140.16 -60.87 30
vertex -140.16 -60.87 0
vertex -139.13 -61.34 0
endloop
endfacet
facet normal -0.415 -0.91 0
outer loop
vertex -139.13 -61.34 30
vertex -140.16 -60.87 30
vertex -139.13 -61.34 0
endloop
endfacet
facet normal -0.14 -0.99 -0
outer loop
vertex -139.13 -61.34 30
vertex -139.13 -61.34 0
vertex -138 -61.5 0
endloop
endfacet
facet normal -0.14 -0.99 0
outer loop
vertex -138 -61.5 30
vertex -139.13 -61.34 30
vertex -138 -61.5 0
endloop
endfacet
facet normal 0.14 -0.99 0
outer loop
vertex -138 -61.5 30
vertex -138 -61.5 0
vertex -136.87 -61.34 0
endloop
endfacet
facet normal 0.14 -0.99 0
outer loop
vertex -136.87 -61.34 30
vertex -138 -61.5 30
vertex -136.87 -61.34 0
endloop
endfacet
facet normal 0.415 -0.91 0
outer loop
vertex -136.87 -61.34 30
vertex -136.87 -61.34 0
vertex -135.84 -60.87 0
endloop
endfacet
facet normal 0.415 -0.91 0
outer loop
vertex -135.84 -60.87 30
vertex -136.87 -61.34 30
vertex -135.84 -60.87 0
endloop
endfacet
facet normal 0.657 -0.754 0
outer loop
vertex -135.84 -60.87 30
vertex -135.84 -60.87 0
vertex -134.98 -60.12 0
endloop
endfacet
facet normal 0.657 -0.754 0
outer loop
vertex -134.98 -60.12 30
vertex -135.84 -60.87 30
vertex -134.98 -60.12 0
endloop
endfacet
facet normal 0.84 -0.543 0
outer loop
vertex -134.98 -60.12 30
vertex -134.98 -60.12 0
vertex -134.36 -59.16 0
endloop
endfacet
facet normal 0.876 -0.482 0.003
outer loop
vertex -134.16 -58.63 30
vertex -134.98 -60.12 30
vertex -134.36 -59.16 0
endloop
endfacet
facet normal 0.977 -0.212 -0.003
outer loop
vertex -134.16 -58.63 30
vertex -134.36 -59.16 0
vertex -134 -57.5 0
endloop
endfacet
facet normal -0.35 -0.937 -0.001
outer loop
vertex -137.6 -55.23 30
vertex -137.21 -55.34 0
vertex -136.85 -55.51 30
endloop
endfacet
facet normal -0.765 -0.644 -0.003
outer loop
vertex -136.85 -55.51 30
vertex -136.52 -55.74 0
vertex -135.84 -56.71 30
endloop
endfacet
facet normal -0.985 -0.174 -0
outer loop
vertex -135.84 -56.71 30
vertex -135.84 -56.71 0
vertex -135.7 -57.5 30
endloop
endfacet
facet normal -0.939 0.343 -0.005
outer loop
vertex -135.7 -57.5 30
vertex -135.84 -58.29 0
vertex -136.24 -58.98 30
endloop
endfacet
facet normal 0.574 0.819 0
outer loop
vertex -138.79 -59.66 30
vertex -138.79 -59.66 0
vertex -139.76 -58.98 30
endloop
endfacet
facet normal 0.765 -0.644 0.003
outer loop
vertex -139.15 -55.51 0
vertex -139.48 -55.74 30
vertex -140.16 -56.71 0
endloop
endfacet
facet normal 0.985 -0.174 0.001
outer loop
vertex -140.16 -56.71 0
vertex -140.27 -57.1 30
vertex -140.3 -57.5 0
endloop
endfacet
facet normal 0.939 0.343 0.004
outer loop
vertex -140.3 -57.5 0
vertex -140.27 -57.9 30
vertex -139.76 -58.98 0
endloop
endfacet
facet normal 0.904 0.427 0
outer loop
vertex -139.76 -58.98 30
vertex -139.76 -58.98 0
vertex -140.27 -57.9 30
endloop
endfacet
facet normal 1 0 -0.001
outer loop
vertex -140.27 -57.9 30
vertex -140.3 -57.5 0
vertex -140.27 -57.1 30
endloop
endfacet
facet normal 0.865 -0.502 -0.003
outer loop
vertex -140.27 -57.1 30
vertex -140.16 -56.71 0
vertex -139.48 -55.74 30
endloop
endfacet
facet normal 0.427 -0.904 -0.002
outer loop
vertex -139.48 -55.74 30
vertex -139.15 -55.51 0
vertex -138.4 -55.23 30
endloop
endfacet
facet normal -0.765 0.644 0.005
outer loop
vertex -136.24 -58.98 30
vertex -135.84 -58.29 0
vertex -136.85 -59.49 0
endloop
endfacet
facet normal -0.574 0.819 -0.002
outer loop
vertex -136.24 -58.98 30
vertex -136.85 -59.49 0
vertex -137.21 -59.66 30
endloop
endfacet
facet normal -0.26 0.966 0.002
outer loop
vertex -137.21 -59.66 30
vertex -136.85 -59.49 0
vertex -138 -59.8 0
endloop
endfacet
facet normal 0 1 -0.005
outer loop
vertex -137.21 -59.66 30
vertex -138 -59.8 0
vertex -138.79 -59.66 30
endloop
endfacet
facet normal 0.174 0.985 0
outer loop
vertex -138.79 -59.66 30
vertex -138 -59.8 0
vertex -138.79 -59.66 0
endloop
endfacet
facet normal 0.574 0.819 0
outer loop
vertex -139.76 -58.98 30
vertex -138.79 -59.66 0
vertex -139.76 -58.98 0
endloop
endfacet
facet normal 0.26 -0.966 0.003
outer loop
vertex -138.4 -55.23 30
vertex -139.15 -55.51 0
vertex -138 -55.2 0
endloop
endfacet
facet normal 0 -1 -0.001
outer loop
vertex -138.4 -55.23 30
vertex -138 -55.2 0
vertex -137.6 -55.23 30
endloop
endfacet
facet normal -0.174 -0.985 0.001
outer loop
vertex -137.6 -55.23 30
vertex -138 -55.2 0
vertex -137.21 -55.34 0
endloop
endfacet
facet normal -0.502 -0.865 0.001
outer loop
vertex -136.85 -55.51 30
vertex -137.21 -55.34 0
vertex -136.52 -55.74 0
endloop
endfacet
facet normal -0.819 -0.574 0
outer loop
vertex -135.84 -56.71 30
vertex -136.52 -55.74 0
vertex -135.84 -56.71 0
endloop
endfacet
facet normal -1 0 0.005
outer loop
vertex -135.7 -57.5 30
vertex -135.84 -56.71 0
vertex -135.84 -58.29 0
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 11 54.5 3
vertex 11 -54.5 3
vertex 11 54.5 30
endloop
endfacet
facet normal -1 -0 0
outer loop
vertex 11 54.5 30
vertex 11 -54.5 3
vertex 11 -54.5 30
endloop
endfacet
facet normal 0 1 -0
outer loop
vertex 11 -54.5 3
vertex -135 -54.5 3
vertex 11 -54.5 30
endloop
endfacet
facet normal 0 1 -0
outer loop
vertex 11 -54.5 30
vertex -135 -54.5 3
vertex -135 -54.5 30
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -135 54.5 3
vertex 11 54.5 3
vertex -135 54.5 30
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -135 54.5 30
vertex 11 54.5 3
vertex 11 54.5 30
endloop
endfacet
facet normal 1 0 -0
outer loop
vertex -135 -54.5 3
vertex -135 54.5 3
vertex -135 -54.5 30
endloop
endfacet
facet normal 1 -0 0
outer loop
vertex -135 -54.5 30
vertex -135 54.5 3
vertex -135 54.5 30
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 14 55.2 30
vertex 14 53.5 30
vertex 15.15 55.51 30
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 15.15 55.51 30
vertex 14 53.5 30
vertex 15.13 53.66 30
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 15.15 55.51 30
vertex 15.13 53.66 30
vertex 16.62 54.48 30
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex 15.15 55.51 30
vertex 16.62 54.48 30
vertex 15.99 56.35 30
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 15.99 56.35 30
vertex 16.62 54.48 30
vertex 17.64 55.84 30
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 15.99 56.35 30
vertex 17.64 55.84 30
vertex 17.96 56.93 30
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 15.99 56.35 30
vertex 17.96 56.93 30
vertex 16.27 57.1 30
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex 16.27 57.1 30
vertex 17.96 56.93 30
vertex 16.27 57.9 30
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 16.27 57.9 30
vertex 17.96 56.93 30
vertex 17.96 58.07 30
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 16.27 57.9 30
vertex 17.96 58.07 30
vertex 16.16 58.29 30
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex 16.16 58.29 30
vertex 17.96 58.07 30
vertex 17.64 59.16 30
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 16.16 58.29 30
vertex 17.64 59.16 30
vertex 15.48 59.26 30
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex 15.48 59.26 30
vertex 17.64 59.16 30
vertex 16.62 60.52 30
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 15.48 59.26 30
vertex 16.62 60.52 30
vertex 14.79 59.66 30
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 14.79 59.66 30
vertex 16.62 60.52 30
vertex 16.16 60.87 30
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 14.79 59.66 30
vertex 16.16 60.87 30
vertex 15.13 61.34 30
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 14.79 59.66 30
vertex 15.13 61.34 30
vertex 13.6 59.77 30
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 13.6 59.77 30
vertex 15.13 61.34 30
vertex 14 61.5 30
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 13.6 59.77 30
vertex 14 61.5 30
vertex 12.87 61.34 30
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 13.6 59.77 30
vertex 12.87 61.34 30
vertex 12.52 59.26 30
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 12.52 59.26 30
vertex 12.87 61.34 30
vertex 11.84 60.87 30
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 12.52 59.26 30
vertex 11.84 60.87 30
vertex 10.98 60.12 30
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 12.52 59.26 30
vertex 10.98 60.12 30
vertex 12.01 58.65 30
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 12.01 58.65 30
vertex 10.98 60.12 30
vertex 10.16 58.63 30
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 12.01 58.65 30
vertex 10.16 58.63 30
vertex 11.7 57.5 30
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 11.7 57.5 30
vertex 10.16 58.63 30
vertex 10 57.5 30
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 11.7 57.5 30
vertex 10 57.5 30
vertex 12.24 56.02 30
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 12.24 56.02 30
vertex 10 57.5 30
vertex 11 54.5 30
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 12.24 56.02 30
vertex 11 54.5 30
vertex 12.85 55.51 30
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 12.85 55.51 30
vertex 11 54.5 30
vertex 14 55.2 30
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 14 55.2 30
vertex 11 54.5 30
vertex 14 53.5 30
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 10 57.5 30
vertex -134 57.5 30
vertex 11 54.5 30
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 11 54.5 30
vertex -134 57.5 30
vertex -135 54.5 30
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -135 54.5 30
vertex -134 57.5 30
vertex -136.01 56.35 30
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -134 57.5 30
vertex -135.73 57.9 30
vertex -135.73 57.1 30
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex -135.73 57.9 30
vertex -134 57.5 30
vertex -134.16 58.63 30
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -135.73 57.9 30
vertex -134.16 58.63 30
vertex -134.98 60.12 30
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -135.73 57.9 30
vertex -134.98 60.12 30
vertex -136.52 59.26 30
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -136.52 59.26 30
vertex -134.98 60.12 30
vertex -135.84 60.87 30
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -136.52 59.26 30
vertex -135.84 60.87 30
vertex -138 59.8 30
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -138 59.8 30
vertex -135.84 60.87 30
vertex -136.87 61.34 30
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -138 59.8 30
vertex -136.87 61.34 30
vertex -138.57 61.46 30
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -138 59.8 30
vertex -138.57 61.46 30
vertex -139.66 61.14 30
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -138 59.8 30
vertex -139.66 61.14 30
vertex -139.15 59.49 30
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -139.15 59.49 30
vertex -139.66 61.14 30
vertex -139.76 58.98 30
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -139.76 58.98 30
vertex -139.66 61.14 30
vertex -141.37 59.66 30
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -139.76 58.98 30
vertex -141.37 59.66 30
vertex -140.16 58.29 30
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -140.16 58.29 30
vertex -141.37 59.66 30
vertex -141.84 58.63 30
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -140.16 58.29 30
vertex -141.84 58.63 30
vertex -142 57.5 30
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -140.16 58.29 30
vertex -142 57.5 30
vertex -140.27 57.1 30
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -140.27 57.1 30
vertex -142 57.5 30
vertex -141.64 55.84 30
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -140.27 57.1 30
vertex -141.64 55.84 30
vertex -139.48 55.74 30
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -139.48 55.74 30
vertex -141.64 55.84 30
vertex -141.02 54.88 30
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -139.48 55.74 30
vertex -141.02 54.88 30
vertex -140.16 54.13 30
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -139.48 55.74 30
vertex -140.16 54.13 30
vertex -138.79 55.34 30
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -138.79 55.34 30
vertex -140.16 54.13 30
vertex -138 55.2 30
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -138 55.2 30
vertex -140.16 54.13 30
vertex -139.13 53.66 30
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -138 55.2 30
vertex -139.13 53.66 30
vertex -138 53.5 30
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -138 55.2 30
vertex -138 53.5 30
vertex -136.52 55.74 30
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -136.52 55.74 30
vertex -138 53.5 30
vertex -135 54.5 30
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex -136.52 55.74 30
vertex -135 54.5 30
vertex -136.01 56.35 30
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -138 53.5 30
vertex -138 -53.5 30
vertex -135 54.5 30
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -135 54.5 30
vertex -138 -53.5 30
vertex -135 -54.5 30
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -135 -54.5 30
vertex -138 -53.5 30
vertex -137.6 -55.23 30
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -135 -54.5 30
vertex -137.6 -55.23 30
vertex -136.85 -55.51 30
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -138 -53.5 30
vertex -138.4 -55.23 30
vertex -137.6 -55.23 30
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -138.4 -55.23 30
vertex -138 -53.5 30
vertex -139.66 -53.86 30
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -138.4 -55.23 30
vertex -139.66 -53.86 30
vertex -139.48 -55.74 30
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -139.48 -55.74 30
vertex -139.66 -53.86 30
vertex -140.62 -54.48 30
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -139.48 -55.74 30
vertex -140.62 -54.48 30
vertex -141.64 -55.84 30
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -139.48 -55.74 30
vertex -141.64 -55.84 30
vertex -140.27 -57.1 30
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -140.27 -57.1 30
vertex -141.64 -55.84 30
vertex -141.96 -56.93 30
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -140.27 -57.1 30
vertex -141.96 -56.93 30
vertex -140.27 -57.9 30
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -140.27 -57.9 30
vertex -141.96 -56.93 30
vertex -141.96 -58.07 30
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -140.27 -57.9 30
vertex -141.96 -58.07 30
vertex -139.76 -58.98 30
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -139.76 -58.98 30
vertex -141.96 -58.07 30
vertex -141.64 -59.16 30
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -139.76 -58.98 30
vertex -141.64 -59.16 30
vertex -141.02 -60.12 30
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -139.76 -58.98 30
vertex -141.02 -60.12 30
vertex -138.79 -59.66 30
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -138.79 -59.66 30
vertex -141.02 -60.12 30
vertex -140.16 -60.87 30
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -138.79 -59.66 30
vertex -140.16 -60.87 30
vertex -139.13 -61.34 30
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -138.79 -59.66 30
vertex -139.13 -61.34 30
vertex -138 -61.5 30
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -138.79 -59.66 30
vertex -138 -61.5 30
vertex -137.21 -59.66 30
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -137.21 -59.66 30
vertex -138 -61.5 30
vertex -136.87 -61.34 30
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -137.21 -59.66 30
vertex -136.87 -61.34 30
vertex -135.84 -60.87 30
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex -137.21 -59.66 30
vertex -135.84 -60.87 30
vertex -136.24 -58.98 30
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -136.24 -58.98 30
vertex -135.84 -60.87 30
vertex -134.98 -60.12 30
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -136.24 -58.98 30
vertex -134.98 -60.12 30
vertex -134.16 -58.63 30
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -136.24 -58.98 30
vertex -134.16 -58.63 30
vertex -135.7 -57.5 30
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -135.7 -57.5 30
vertex -134.16 -58.63 30
vertex -134 -57.5 30
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -135.7 -57.5 30
vertex -134 -57.5 30
vertex -135.84 -56.71 30
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex -135.84 -56.71 30
vertex -134 -57.5 30
vertex -135 -54.5 30
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -135.84 -56.71 30
vertex -135 -54.5 30
vertex -136.85 -55.51 30
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -134 -57.5 30
vertex 10 -57.5 30
vertex -135 -54.5 30
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -135 -54.5 30
vertex 10 -57.5 30
vertex 11 -54.5 30
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 11 -54.5 30
vertex 10 -57.5 30
vertex 12.52 -55.74 30
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 10.36 -59.16 30
vertex 11.73 -57.9 30
vertex 10 -57.5 30
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 10 -57.5 30
vertex 11.73 -57.9 30
vertex 11.73 -57.1 30
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 11.73 -57.9 30
vertex 10.36 -59.16 30
vertex 12.24 -58.98 30
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 12.24 -58.98 30
vertex 10.36 -59.16 30
vertex 11.38 -60.52 30
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 12.24 -58.98 30
vertex 11.38 -60.52 30
vertex 13.6 -59.77 30
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 13.6 -59.77 30
vertex 11.38 -60.52 30
vertex 12.87 -61.34 30
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 13.6 -59.77 30
vertex 12.87 -61.34 30
vertex 14.4 -59.77 30
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 14.4 -59.77 30
vertex 12.87 -61.34 30
vertex 14.57 -61.46 30
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 14.4 -59.77 30
vertex 14.57 -61.46 30
vertex 15.66 -61.14 30
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 14.4 -59.77 30
vertex 15.66 -61.14 30
vertex 16.62 -60.52 30
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex 14.4 -59.77 30
vertex 16.62 -60.52 30
vertex 15.48 -59.26 30
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 15.48 -59.26 30
vertex 16.62 -60.52 30
vertex 17.64 -59.16 30
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 15.48 -59.26 30
vertex 17.64 -59.16 30
vertex 16.27 -57.9 30
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 16.27 -57.9 30
vertex 17.64 -59.16 30
vertex 18 -57.5 30
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 16.27 -57.9 30
vertex 18 -57.5 30
vertex 16.16 -56.71 30
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex 16.16 -56.71 30
vertex 18 -57.5 30
vertex 17.37 -55.34 30
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 16.16 -56.71 30
vertex 17.37 -55.34 30
vertex 15.15 -55.51 30
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 15.15 -55.51 30
vertex 17.37 -55.34 30
vertex 16.62 -54.48 30
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 15.15 -55.51 30
vertex 16.62 -54.48 30
vertex 15.66 -53.86 30
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 15.15 -55.51 30
vertex 15.66 -53.86 30
vertex 14 -55.2 30
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 14 -55.2 30
vertex 15.66 -53.86 30
vertex 14 -53.5 30
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 14 -55.2 30
vertex 14 -53.5 30
vertex 11 -54.5 30
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 14 -55.2 30
vertex 11 -54.5 30
vertex 12.52 -55.74 30
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 11 -54.5 30
vertex 14 -53.5 30
vertex 11 54.5 30
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 11 54.5 30
vertex 14 -53.5 30
vertex 14 53.5 30
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -134 57.5 30
vertex -135.73 57.1 30
vertex -136.01 56.35 30
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 10 -57.5 30
vertex 11.73 -57.1 30
vertex 12.52 -55.74 30
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 11 -54.5 3
vertex -84.26 -50.98 3
vertex -135 -54.5 3
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 11 54.5 3
vertex 7.48 20.24 3
vertex 11 -54.5 3
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -135 54.5 3
vertex -113 49.5 3
vertex 11 54.5 3
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 11 54.5 3
vertex -113 49.5 3
vertex -22.25 38.97 3
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -135 -54.5 3
vertex -132 37.5 3
vertex -135 54.5 3
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -135 54.5 3
vertex -132 37.5 3
vertex -132 49.5 3
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -135 54.5 3
vertex -132 49.5 3
vertex -113 49.5 3
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -113 37.5 3
vertex -85.5 20.5 3
vertex -85.3 21.25 3
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -113 37.5 3
vertex -85.3 21.25 3
vertex -84.26 21.98 3
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex -113 37.5 3
vertex -84.26 21.98 3
vertex -113 49.5 3
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -82.59 21.01 3
vertex -23.63 38 3
vertex -84.26 21.98 3
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -84.26 21.98 3
vertex -23.63 38 3
vertex -22.25 38.97 3
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -23.63 38 3
vertex -82.59 21.01 3
vertex -23.87 36.65 3
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -23.87 36.65 3
vertex -82.59 21.01 3
vertex -23.19 35.47 3
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -23.19 35.47 3
vertex -82.59 21.01 3
vertex -82.52 20.24 3
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -23.19 35.47 3
vertex -82.52 20.24 3
vertex -21.22 35.12 3
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -21.22 35.12 3
vertex -82.52 20.24 3
vertex 4.7 19.75 3
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 4.7 19.75 3
vertex -82.52 20.24 3
vertex 6 -48 3
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 6 -48 3
vertex -82.52 20.24 3
vertex -84 -48 3
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 6 -48 3
vertex -84 -48 3
vertex -82.7 -48.75 3
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 6 -48 3
vertex -82.7 -48.75 3
vertex 4.52 -49.24 3
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 4.52 -49.24 3
vertex -82.7 -48.75 3
vertex 4.85 -50.46 3
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 4.85 -50.46 3
vertex -82.7 -48.75 3
vertex -82.7 -50.25 3
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 4.85 -50.46 3
vertex -82.7 -50.25 3
vertex 5.74 -50.98 3
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 5.74 -50.98 3
vertex -82.7 -50.25 3
vertex 11 -54.5 3
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 11 -54.5 3
vertex -82.7 -50.25 3
vertex -84.26 -50.98 3
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -82.52 20.24 3
vertex -83.49 19.09 3
vertex -84 -48 3
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -84 -48 3
vertex -83.49 19.09 3
vertex -85.41 -48.99 3
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -85.41 -48.99 3
vertex -83.49 19.09 3
vertex -135 -54.5 3
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -85.41 -48.99 3
vertex -135 -54.5 3
vertex -85.48 -49.76 3
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -85.48 -49.76 3
vertex -135 -54.5 3
vertex -84.96 -50.65 3
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -84.96 -50.65 3
vertex -135 -54.5 3
vertex -84.26 -50.98 3
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -83.49 19.09 3
vertex -85.5 20.5 3
vertex -135 -54.5 3
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -135 -54.5 3
vertex -85.5 20.5 3
vertex -132 37.5 3
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex -132 37.5 3
vertex -85.5 20.5 3
vertex -113 37.5 3
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -9.47 34.39 3
vertex 4.7 19.75 3
vertex 4.85 21.46 3
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex -9.47 34.39 3
vertex 4.85 21.46 3
vertex -4.27 34.08 3
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 4.85 21.46 3
vertex 5.49 21.91 3
vertex -4.27 34.08 3
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -4.27 34.08 3
vertex 5.49 21.91 3
vertex 6.51 21.91 3
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex -4.27 34.08 3
vertex 6.51 21.91 3
vertex -2.94 36.45 3
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -2.94 36.45 3
vertex 6.51 21.91 3
vertex 11 54.5 3
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -2.94 36.45 3
vertex 11 54.5 3
vertex -3.06 38.09 3
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -3.06 38.09 3
vertex 11 54.5 3
vertex -4.27 39.92 3
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -4.27 39.92 3
vertex 11 54.5 3
vertex -8.74 39.92 3
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -8.74 39.92 3
vertex 11 54.5 3
vertex -21.22 38.88 3
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -8.74 39.92 3
vertex -21.22 38.88 3
vertex -9.47 39.61 3
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 6.51 21.91 3
vertex 7.15 21.46 3
vertex 11 54.5 3
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 11 54.5 3
vertex 7.15 21.46 3
vertex 7.48 20.24 3
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 11 -54.5 3
vertex 7.48 20.24 3
vertex 7.41 -48.99 3
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 7.48 20.24 3
vertex 6.96 19.35 3
vertex 7.41 -48.99 3
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 7.41 -48.99 3
vertex 6.96 19.35 3
vertex 6 -48 3
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 6 -48 3
vertex 6.96 19.35 3
vertex 6 19 3
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 6 -48 3
vertex 6 19 3
vertex 4.7 19.75 3
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 11 -54.5 3
vertex 7.41 -48.99 3
vertex 7.41 -50.01 3
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 11 -54.5 3
vertex 7.41 -50.01 3
vertex 6.75 -50.8 3
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 6.75 -50.8 3
vertex 5.74 -50.98 3
vertex 11 -54.5 3
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -84.26 21.98 3
vertex -22.25 38.97 3
vertex -113 49.5 3
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 11 54.5 3
vertex -22.25 38.97 3
vertex -21.22 38.88 3
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -21.22 38.88 3
vertex -20.37 38.29 3
vertex -9.47 39.61 3
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -9.47 39.61 3
vertex -20.37 38.29 3
vertex -10.42 37.78 3
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -10.42 37.78 3
vertex -20.37 38.29 3
vertex -19.9 37 3
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -10.42 37.78 3
vertex -19.9 37 3
vertex -10.07 35.24 3
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -10.07 35.24 3
vertex -19.9 37 3
vertex -20.17 36 3
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -10.07 35.24 3
vertex -20.17 36 3
vertex -21.22 35.12 3
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -10.07 35.24 3
vertex -21.22 35.12 3
vertex -9.47 34.39 3
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -9.47 34.39 3
vertex -21.22 35.12 3
vertex 4.7 19.75 3
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex -23.78 36.32 0
vertex -82.85 21.46 0
vertex -23.78 37.68 0
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex -23.78 37.68 0
vertex -82.85 21.46 0
vertex -22.9 38.73 0
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex -22.9 38.73 0
vertex -82.85 21.46 0
vertex -113 49.5 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -22.9 38.73 0
vertex -113 49.5 0
vertex 10 57.5 0
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex -22.9 38.73 0
vertex 10 57.5 0
vertex -21.9 39 0
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex -21.9 39 0
vertex 10 57.5 0
vertex -9.47 39.61 0
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex -21.9 39 0
vertex -9.47 39.61 0
vertex -20.9 38.73 0
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex -20.9 38.73 0
vertex -9.47 39.61 0
vertex -10.07 38.76 0
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex -20.9 38.73 0
vertex -10.07 38.76 0
vertex -19.9 37 0
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex -19.9 37 0
vertex -10.07 38.76 0
vertex -10.49 36.74 0
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex -19.9 37 0
vertex -10.49 36.74 0
vertex -20.17 36 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -20.17 36 0
vertex -10.49 36.74 0
vertex -10.07 35.24 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -20.17 36 0
vertex -10.07 35.24 0
vertex -9.47 34.39 0
endloop
endfacet
facet normal -0 -0 -1
outer loop
vertex -20.17 36 0
vertex -9.47 34.39 0
vertex -21.22 35.12 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -21.22 35.12 0
vertex -9.47 34.39 0
vertex -8.74 34.08 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -21.22 35.12 0
vertex -8.74 34.08 0
vertex 4.59 19.99 0
endloop
endfacet
facet normal -0 -0 -1
outer loop
vertex -21.22 35.12 0
vertex 4.59 19.99 0
vertex -22.9 35.27 0
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex -82.85 21.46 0
vertex -23.78 36.32 0
vertex -82.5 20.5 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -82.5 20.5 0
vertex -23.78 36.32 0
vertex -22.9 35.27 0
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex -82.5 20.5 0
vertex -22.9 35.27 0
vertex -83.74 19.02 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -83.74 19.02 0
vertex -22.9 35.27 0
vertex 4.59 19.99 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 4.52 -49.24 0
vertex -82.59 -48.99 0
vertex 5.74 -48.02 0
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 5.74 -48.02 0
vertex -82.59 -48.99 0
vertex 6.51 19.09 0
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 6.51 19.09 0
vertex -82.59 -48.99 0
vertex -83.74 19.02 0
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 6.51 19.09 0
vertex -83.74 19.02 0
vertex 4.59 19.99 0
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex -82.59 -48.99 0
vertex 4.52 -49.24 0
vertex -82.7 -50.25 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -82.7 -50.25 0
vertex 4.52 -49.24 0
vertex 4.7 -50.25 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -82.7 -50.25 0
vertex 4.7 -50.25 0
vertex 10 -57.5 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 10 -57.5 0
vertex 4.7 -50.25 0
vertex 5.49 -50.91 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 10 -57.5 0
vertex 5.49 -50.91 0
vertex 6.26 -50.98 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 10 -57.5 0
vertex 6.26 -50.98 0
vertex 12.01 -56.35 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 12.01 -56.35 0
vertex 6.26 -50.98 0
vertex 12.85 -55.51 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 12.85 -55.51 0
vertex 6.26 -50.98 0
vertex 7.15 -50.46 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 12.85 -55.51 0
vertex 7.15 -50.46 0
vertex 14 -53.5 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 7.15 -50.46 0
vertex 7.41 -48.99 0
vertex 14 -53.5 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 14 -53.5 0
vertex 7.41 -48.99 0
vertex 6.51 -48.09 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 6.51 -48.09 0
vertex 6.51 19.09 0
vertex 14 -53.5 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 14 -53.5 0
vertex 6.51 19.09 0
vertex 7.3 19.75 0
endloop
endfacet
facet normal -0 -0 -1
outer loop
vertex 6.51 19.09 0
vertex 6.51 -48.09 0
vertex 5.74 -48.02 0
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex -85.48 -49.24 0
vertex -84.75 -50.8 0
vertex -134 -57.5 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -134 -57.5 0
vertex -84.75 -50.8 0
vertex -83.74 -50.98 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -134 -57.5 0
vertex -83.74 -50.98 0
vertex 10 -57.5 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -83.74 -50.98 0
vertex -82.7 -50.25 0
vertex 10 -57.5 0
endloop
endfacet
facet normal -0 -0 -1
outer loop
vertex -83.74 19.02 0
vertex -82.59 -48.99 0
vertex -84 -48 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -84 -48 0
vertex -85.48 20.24 0
vertex -83.74 19.02 0
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex -85.48 20.24 0
vertex -84 -48 0
vertex -138 -53.5 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -84 -48 0
vertex -85.48 -49.24 0
vertex -138 -53.5 0
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex -138 -53.5 0
vertex -85.48 -49.24 0
vertex -134 -57.5 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -8.74 34.08 0
vertex 4.59 21.01 0
vertex 4.59 19.99 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 14 -53.5 0
vertex 7.3 19.75 0
vertex 14 53.5 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 7.3 19.75 0
vertex 7.3 21.25 0
vertex 14 53.5 0
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 14 53.5 0
vertex 7.3 21.25 0
vertex -3.06 35.91 0
endloop
endfacet
facet normal -0 -0 -1
outer loop
vertex -3.06 35.91 0
vertex 7.3 21.25 0
vertex 6 22 0
endloop
endfacet
facet normal -0 -0 -1
outer loop
vertex -3.06 35.91 0
vertex 6 22 0
vertex -4.27 34.08 0
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex -4.27 34.08 0
vertex 6 22 0
vertex 5.25 21.8 0
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex -4.27 34.08 0
vertex 5.25 21.8 0
vertex 4.59 21.01 0
endloop
endfacet
facet normal -0 -0 -1
outer loop
vertex -4.27 34.08 0
vertex 4.59 21.01 0
vertex -8.74 34.08 0
endloop
endfacet
facet normal -0 -0 -1
outer loop
vertex -113 37.5 0
vertex -85.48 20.24 0
vertex -132 37.5 0
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex -132 37.5 0
vertex -85.48 20.24 0
vertex -138 -53.5 0
endloop
endfacet
facet normal -0 -0 -1
outer loop
vertex -113 49.5 0
vertex -82.85 21.46 0
vertex -84.51 21.91 0
endloop
endfacet
facet normal -0 -0 -1
outer loop
vertex -113 49.5 0
vertex -84.51 21.91 0
vertex -113 37.5 0
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex -113 37.5 0
vertex -84.51 21.91 0
vertex -85.15 21.46 0
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex -113 37.5 0
vertex -85.15 21.46 0
vertex -85.48 20.24 0
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 10 57.5 0
vertex -113 49.5 0
vertex -134 57.5 0
endloop
endfacet
facet normal -0 -0 -1
outer loop
vertex -134 57.5 0
vertex -113 49.5 0
vertex -132 49.5 0
endloop
endfacet
facet normal -0 -0 -1
outer loop
vertex -134 57.5 0
vertex -132 49.5 0
vertex -136.24 56.02 0
endloop
endfacet
facet normal -0 -0 -1
outer loop
vertex -136.24 56.02 0
vertex -132 49.5 0
vertex -138 53.5 0
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex -136.24 56.02 0
vertex -138 53.5 0
vertex -137.21 55.34 0
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex -137.21 55.34 0
vertex -138 53.5 0
vertex -138.4 55.23 0
endloop
endfacet
facet normal -0 -0 -1
outer loop
vertex -138.4 55.23 0
vertex -138 53.5 0
vertex -139.66 53.86 0
endloop
endfacet
facet normal -0 -0 -1
outer loop
vertex -132 49.5 0
vertex -132 37.5 0
vertex -138 53.5 0
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex -138 53.5 0
vertex -132 37.5 0
vertex -138 -53.5 0
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 14 53.5 0
vertex -3.06 35.91 0
vertex -3.26 38.61 0
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 14 53.5 0
vertex -3.26 38.61 0
vertex -4.27 39.92 0
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 14 53.5 0
vertex -4.27 39.92 0
vertex 10 57.5 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 10 57.5 0
vertex -4.27 39.92 0
vertex -9.47 39.61 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 10 -57.5 0
vertex 11.73 -57.1 0
vertex 11.84 -58.29 0
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 10 -57.5 0
vertex 11.84 -58.29 0
vertex 10.36 -59.16 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 10.36 -59.16 0
vertex 11.84 -58.29 0
vertex 12.52 -59.26 0
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 10.36 -59.16 0
vertex 12.52 -59.26 0
vertex 11.38 -60.52 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 11.38 -60.52 0
vertex 12.52 -59.26 0
vertex 12.87 -61.34 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 12.87 -61.34 0
vertex 12.52 -59.26 0
vertex 14 -59.8 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 12.87 -61.34 0
vertex 14 -59.8 0
vertex 14 -61.5 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 14 -61.5 0
vertex 14 -59.8 0
vertex 15.66 -61.14 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 15.66 -61.14 0
vertex 14 -59.8 0
vertex 15.48 -59.26 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 15.66 -61.14 0
vertex 15.48 -59.26 0
vertex 16.62 -60.52 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 16.62 -60.52 0
vertex 15.48 -59.26 0
vertex 17.64 -59.16 0
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 17.64 -59.16 0
vertex 15.48 -59.26 0
vertex 16.16 -58.29 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 17.64 -59.16 0
vertex 16.16 -58.29 0
vertex 17.96 -56.93 0
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 17.96 -56.93 0
vertex 16.16 -58.29 0
vertex 16.27 -57.1 0
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 17.96 -56.93 0
vertex 16.27 -57.1 0
vertex 17.64 -55.84 0
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 17.64 -55.84 0
vertex 16.27 -57.1 0
vertex 15.99 -56.35 0
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 17.64 -55.84 0
vertex 15.99 -56.35 0
vertex 16.62 -54.48 0
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 16.62 -54.48 0
vertex 15.99 -56.35 0
vertex 14 -55.2 0
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 16.62 -54.48 0
vertex 14 -55.2 0
vertex 15.13 -53.66 0
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 15.13 -53.66 0
vertex 14 -55.2 0
vertex 14 -53.5 0
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 14 -53.5 0
vertex 14 -55.2 0
vertex 12.85 -55.51 0
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 10 -57.5 0
vertex 12.01 -56.35 0
vertex 11.73 -57.1 0
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex -134 -57.5 0
vertex -135.84 -58.29 0
vertex -135.84 -56.71 0
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex -135.84 -58.29 0
vertex -134 -57.5 0
vertex -134.36 -59.16 0
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex -135.84 -58.29 0
vertex -134.36 -59.16 0
vertex -134.98 -60.12 0
endloop
endfacet
facet normal -0 -0 -1
outer loop
vertex -135.84 -58.29 0
vertex -134.98 -60.12 0
vertex -136.85 -59.49 0
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex -136.85 -59.49 0
vertex -134.98 -60.12 0
vertex -135.84 -60.87 0
endloop
endfacet
facet normal -0 -0 -1
outer loop
vertex -136.85 -59.49 0
vertex -135.84 -60.87 0
vertex -138 -59.8 0
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex -138 -59.8 0
vertex -135.84 -60.87 0
vertex -136.87 -61.34 0
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex -138 -59.8 0
vertex -136.87 -61.34 0
vertex -138 -61.5 0
endloop
endfacet
facet normal -0 -0 -1
outer loop
vertex -138 -59.8 0
vertex -138 -61.5 0
vertex -138.79 -59.66 0
endloop
endfacet
facet normal -0 -0 -1
outer loop
vertex -138.79 -59.66 0
vertex -138 -61.5 0
vertex -139.13 -61.34 0
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex -138.79 -59.66 0
vertex -139.13 -61.34 0
vertex -140.16 -60.87 0
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex -138.79 -59.66 0
vertex -140.16 -60.87 0
vertex -139.76 -58.98 0
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex -139.76 -58.98 0
vertex -140.16 -60.87 0
vertex -141.02 -60.12 0
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex -139.76 -58.98 0
vertex -141.02 -60.12 0
vertex -141.64 -59.16 0
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex -139.76 -58.98 0
vertex -141.64 -59.16 0
vertex -141.96 -58.07 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -139.76 -58.98 0
vertex -141.96 -58.07 0
vertex -140.3 -57.5 0
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex -140.3 -57.5 0
vertex -141.96 -58.07 0
vertex -140.16 -56.71 0
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex -140.16 -56.71 0
vertex -141.96 -58.07 0
vertex -141.96 -56.93 0
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex -140.16 -56.71 0
vertex -141.96 -56.93 0
vertex -141.64 -55.84 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -140.16 -56.71 0
vertex -141.64 -55.84 0
vertex -141.02 -54.88 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -140.16 -56.71 0
vertex -141.02 -54.88 0
vertex -139.15 -55.51 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -139.15 -55.51 0
vertex -141.02 -54.88 0
vertex -140.16 -54.13 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -139.15 -55.51 0
vertex -140.16 -54.13 0
vertex -138 -55.2 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -138 -55.2 0
vertex -140.16 -54.13 0
vertex -139.13 -53.66 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -138 -55.2 0
vertex -139.13 -53.66 0
vertex -138 -53.5 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -138 -55.2 0
vertex -138 -53.5 0
vertex -137.21 -55.34 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -137.21 -55.34 0
vertex -138 -53.5 0
vertex -136.52 -55.74 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -136.52 -55.74 0
vertex -138 -53.5 0
vertex -134 -57.5 0
endloop
endfacet
facet normal -0 -0 -1
outer loop
vertex -136.52 -55.74 0
vertex -134 -57.5 0
vertex -135.84 -56.71 0
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex -138.4 55.23 0
vertex -139.66 53.86 0
vertex -139.48 55.74 0
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex -139.48 55.74 0
vertex -139.66 53.86 0
vertex -140.62 54.48 0
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex -139.48 55.74 0
vertex -140.62 54.48 0
vertex -140.16 56.71 0
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex -140.16 56.71 0
vertex -140.62 54.48 0
vertex -141.64 55.84 0
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex -140.16 56.71 0
vertex -141.64 55.84 0
vertex -141.96 56.93 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -140.16 56.71 0
vertex -141.96 56.93 0
vertex -140.3 57.5 0
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex -140.3 57.5 0
vertex -141.96 56.93 0
vertex -139.76 58.98 0
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex -139.76 58.98 0
vertex -141.96 56.93 0
vertex -141.96 58.07 0
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex -139.76 58.98 0
vertex -141.96 58.07 0
vertex -141.37 59.66 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -139.76 58.98 0
vertex -141.37 59.66 0
vertex -138.79 59.66 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -138.79 59.66 0
vertex -141.37 59.66 0
vertex -140.62 60.52 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -138.79 59.66 0
vertex -140.62 60.52 0
vertex -139.13 61.34 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -138.79 59.66 0
vertex -139.13 61.34 0
vertex -137.6 59.77 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -137.6 59.77 0
vertex -139.13 61.34 0
vertex -136.87 61.34 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -137.6 59.77 0
vertex -136.87 61.34 0
vertex -135.84 60.87 0
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex -137.6 59.77 0
vertex -135.84 60.87 0
vertex -136.85 59.49 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -136.85 59.49 0
vertex -135.84 60.87 0
vertex -134.98 60.12 0
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex -136.85 59.49 0
vertex -134.98 60.12 0
vertex -136.01 58.65 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -136.01 58.65 0
vertex -134.98 60.12 0
vertex -134.16 58.63 0
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex -136.01 58.65 0
vertex -134.16 58.63 0
vertex -135.73 57.9 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -135.73 57.9 0
vertex -134.16 58.63 0
vertex -134 57.5 0
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex -135.73 57.9 0
vertex -134 57.5 0
vertex -135.84 56.71 0
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex -135.84 56.71 0
vertex -134 57.5 0
vertex -136.24 56.02 0
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 10.04 58.07 0
vertex 11.73 57.9 0
vertex 10 57.5 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 10 57.5 0
vertex 11.73 57.9 0
vertex 11.73 57.1 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 11.73 57.9 0
vertex 10.04 58.07 0
vertex 12.01 58.65 0
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 12.01 58.65 0
vertex 10.04 58.07 0
vertex 10.63 59.66 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 12.01 58.65 0
vertex 10.63 59.66 0
vertex 12.52 59.26 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 12.52 59.26 0
vertex 10.63 59.66 0
vertex 11.38 60.52 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 12.52 59.26 0
vertex 11.38 60.52 0
vertex 13.21 59.66 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 13.21 59.66 0
vertex 11.38 60.52 0
vertex 12.34 61.14 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 13.21 59.66 0
vertex 12.34 61.14 0
vertex 14.79 59.66 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 14.79 59.66 0
vertex 12.34 61.14 0
vertex 14 61.5 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 14.79 59.66 0
vertex 14 61.5 0
vertex 15.13 61.34 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 14.79 59.66 0
vertex 15.13 61.34 0
vertex 16.16 60.87 0
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 14.79 59.66 0
vertex 16.16 60.87 0
vertex 15.76 58.98 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 15.76 58.98 0
vertex 16.16 60.87 0
vertex 17.37 59.66 0
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 15.76 58.98 0
vertex 17.37 59.66 0
vertex 16.16 58.29 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 16.16 58.29 0
vertex 17.37 59.66 0
vertex 17.96 58.07 0
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 16.16 58.29 0
vertex 17.96 58.07 0
vertex 16.3 57.5 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 16.3 57.5 0
vertex 17.96 58.07 0
vertex 17.96 56.93 0
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 16.3 57.5 0
vertex 17.96 56.93 0
vertex 16.16 56.71 0
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 16.16 56.71 0
vertex 17.96 56.93 0
vertex 17.64 55.84 0
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 16.16 56.71 0
vertex 17.64 55.84 0
vertex 17.02 54.88 0
endloop
endfacet
facet normal -0 -0 -1
outer loop
vertex 16.16 56.71 0
vertex 17.02 54.88 0
vertex 15.15 55.51 0
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 15.15 55.51 0
vertex 17.02 54.88 0
vertex 15.66 53.86 0
endloop
endfacet
facet normal -0 -0 -1
outer loop
vertex 15.15 55.51 0
vertex 15.66 53.86 0
vertex 14.4 55.23 0
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 14.4 55.23 0
vertex 15.66 53.86 0
vertex 14.57 53.54 0
endloop
endfacet
facet normal -0 -0 -1
outer loop
vertex 14.4 55.23 0
vertex 14.57 53.54 0
vertex 13.21 55.34 0
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 13.21 55.34 0
vertex 14.57 53.54 0
vertex 14 53.5 0
endloop
endfacet
facet normal -0 -0 -1
outer loop
vertex 13.21 55.34 0
vertex 14 53.5 0
vertex 12.01 56.35 0
endloop
endfacet
facet normal -0 -0 -1
outer loop
vertex 12.01 56.35 0
vertex 14 53.5 0
vertex 10 57.5 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 12.01 56.35 0
vertex 10 57.5 0
vertex 11.73 57.1 0
endloop
endfacet
facet normal 0.983 -0.175 0.049
outer loop
vertex -23.87 36.65 3
vertex -23.78 36.32 0
vertex -23.63 38 3
endloop
endfacet
facet normal 0.999 0 -0.05
outer loop
vertex -23.63 38 3
vertex -23.78 36.32 0
vertex -23.78 37.68 0
endloop
endfacet
facet normal 0.574 -0.817 0.058
outer loop
vertex -23.63 38 3
vertex -23.78 37.68 0
vertex -22.25 38.97 3
endloop
endfacet
facet normal 0.761 -0.638 -0.114
outer loop
vertex -22.25 38.97 3
vertex -23.78 37.68 0
vertex -22.9 38.73 0
endloop
endfacet
facet normal 0.261 -0.965 0.021
outer loop
vertex -22.25 38.97 3
vertex -22.9 38.73 0
vertex -21.9 39 0
endloop
endfacet
facet normal -0.087 -0.996 -0.02
outer loop
vertex -22.25 38.97 3
vertex -21.9 39 0
vertex -21.22 38.88 3
endloop
endfacet
facet normal -0.261 -0.965 0.02
outer loop
vertex -21.22 38.88 3
vertex -21.9 39 0
vertex -20.9 38.73 0
endloop
endfacet
facet normal -0.57 -0.821 -0.02
outer loop
vertex -21.22 38.88 3
vertex -20.9 38.73 0
vertex -20.37 38.29 3
endloop
endfacet
facet normal -0.863 -0.499 0.079
outer loop
vertex -20.37 38.29 3
vertex -20.9 38.73 0
vertex -19.9 37 0
endloop
endfacet
facet normal -0.94 -0.342 0
outer loop
vertex -20.37 38.29 3
vertex -19.9 37 0
vertex -19.9 37 3
endloop
endfacet
facet normal -0.965 0.261 0
outer loop
vertex -19.9 37 3
vertex -19.9 37 0
vertex -20.17 36 3
endloop
endfacet
facet normal -0.965 0.261 0
outer loop
vertex -20.17 36 3
vertex -19.9 37 0
vertex -20.17 36 0
endloop
endfacet
facet normal -0.642 0.766 0
outer loop
vertex -20.17 36 3
vertex -20.17 36 0
vertex -21.22 35.12 3
endloop
endfacet
facet normal -0.642 0.766 0
outer loop
vertex -21.22 35.12 3
vertex -20.17 36 0
vertex -21.22 35.12 0
endloop
endfacet
facet normal 0.089 0.996 0
outer loop
vertex -21.22 35.12 3
vertex -21.22 35.12 0
vertex -22.9 35.27 0
endloop
endfacet
facet normal 0.175 0.983 -0.049
outer loop
vertex -21.22 35.12 3
vertex -22.9 35.27 0
vertex -23.19 35.47 3
endloop
endfacet
facet normal 0.766 0.642 0.031
outer loop
vertex -23.19 35.47 3
vertex -22.9 35.27 0
vertex -23.78 36.32 0
endloop
endfacet
facet normal 0.866 0.499 -0.029
outer loop
vertex -23.19 35.47 3
vertex -23.78 36.32 0
vertex -23.87 36.65 3
endloop
endfacet
facet normal 0.642 -0.767 0
outer loop
vertex 4.52 -49.24 3
vertex 4.52 -49.24 0
vertex 6 -48 3
endloop
endfacet
facet normal 0.706 -0.706 -0.056
outer loop
vertex 6 -48 3
vertex 4.52 -49.24 0
vertex 5.74 -48.02 0
endloop
endfacet
facet normal -0.091 -0.996 0.014
outer loop
vertex 6 -48 3
vertex 5.74 -48.02 0
vertex 6.51 -48.09 0
endloop
endfacet
facet normal -0.573 -0.816 -0.073
outer loop
vertex 6 -48 3
vertex 6.51 -48.09 0
vertex 7.41 -48.99 3
endloop
endfacet
facet normal -0.707 -0.707 0
outer loop
vertex 7.41 -48.99 3
vertex 6.51 -48.09 0
vertex 7.41 -48.99 0
endloop
endfacet
facet normal -1 -0 -0
outer loop
vertex 7.41 -48.99 3
vertex 7.41 -48.99 0
vertex 7.41 -50.01 3
endloop
endfacet
facet normal -0.983 0.174 0.059
outer loop
vertex 7.41 -50.01 3
vertex 7.41 -48.99 0
vertex 7.15 -50.46 0
endloop
endfacet
facet normal -0.767 0.641 -0.03
outer loop
vertex 7.41 -50.01 3
vertex 7.15 -50.46 0
vertex 6.75 -50.8 3
endloop
endfacet
facet normal -0.504 0.863 0.031
outer loop
vertex 6.75 -50.8 3
vertex 7.15 -50.46 0
vertex 6.26 -50.98 0
endloop
endfacet
facet normal -0.175 0.984 -0.03
outer loop
vertex 6.75 -50.8 3
vertex 6.26 -50.98 0
vertex 5.74 -50.98 3
endloop
endfacet
facet normal 0.091 0.996 0.016
outer loop
vertex 5.74 -50.98 3
vertex 6.26 -50.98 0
vertex 5.49 -50.91 0
endloop
endfacet
facet normal 0.504 0.863 -0.022
outer loop
vertex 5.74 -50.98 3
vertex 5.49 -50.91 0
vertex 4.85 -50.46 3
endloop
endfacet
facet normal 0.641 0.767 0.022
outer loop
vertex 4.85 -50.46 3
vertex 5.49 -50.91 0
vertex 4.7 -50.25 0
endloop
endfacet
facet normal 0.965 0.261 -0.03
outer loop
vertex 4.85 -50.46 3
vertex 4.7 -50.25 0
vertex 4.52 -49.24 3
endloop
endfacet
facet normal 0.984 0.175 0
outer loop
vertex 4.52 -49.24 3
vertex 4.7 -50.25 0
vertex 4.52 -49.24 0
endloop
endfacet
facet normal 0.996 -0.091 -0.016
outer loop
vertex -85.48 -49.76 3
vertex -85.48 -49.24 0
vertex -85.41 -48.99 3
endloop
endfacet
facet normal 0.641 -0.766 0.049
outer loop
vertex -85.41 -48.99 3
vertex -85.48 -49.24 0
vertex -84 -48 0
endloop
endfacet
facet normal 0.575 -0.818 0
outer loop
vertex -85.41 -48.99 3
vertex -84 -48 0
vertex -84 -48 3
endloop
endfacet
facet normal -0.575 -0.818 -0
outer loop
vertex -84 -48 3
vertex -84 -48 0
vertex -82.59 -48.99 0
endloop
endfacet
facet normal -0.499 -0.865 0.051
outer loop
vertex -84 -48 3
vertex -82.59 -48.99 0
vertex -82.7 -48.75 3
endloop
endfacet
facet normal -0.999 0 -0.037
outer loop
vertex -82.7 -48.75 3
vertex -82.59 -48.99 0
vertex -82.7 -50.25 3
endloop
endfacet
facet normal -0.996 0.087 0
outer loop
vertex -82.7 -50.25 3
vertex -82.59 -48.99 0
vertex -82.7 -50.25 0
endloop
endfacet
facet normal -0.424 0.906 0
outer loop
vertex -82.7 -50.25 3
vertex -82.7 -50.25 0
vertex -84.26 -50.98 3
endloop
endfacet
facet normal -0.572 0.814 -0.099
outer loop
vertex -84.26 -50.98 3
vertex -82.7 -50.25 0
vertex -83.74 -50.98 0
endloop
endfacet
facet normal 0.175 0.984 0.03
outer loop
vertex -84.26 -50.98 3
vertex -83.74 -50.98 0
vertex -84.75 -50.8 0
endloop
endfacet
facet normal 0.426 0.904 -0.015
outer loop
vertex -84.26 -50.98 3
vertex -84.75 -50.8 0
vertex -84.96 -50.65 3
endloop
endfacet
facet normal 0.863 0.504 0.035
outer loop
vertex -84.96 -50.65 3
vertex -84.75 -50.8 0
vertex -85.48 -49.76 3
endloop
endfacet
facet normal 0.903 0.423 0.073
outer loop
vertex -85.48 -49.76 3
vertex -84.75 -50.8 0
vertex -85.48 -49.24 0
endloop
endfacet
facet normal 0.999 0 -0.037
outer loop
vertex 4.7 19.75 3
vertex 4.59 19.99 0
vertex 4.59 21.01 0
endloop
endfacet
facet normal 0.994 -0.087 -0.073
outer loop
vertex 4.7 19.75 3
vertex 4.59 21.01 0
vertex 4.85 21.46 3
endloop
endfacet
facet normal 0.767 -0.641 0.03
outer loop
vertex 4.85 21.46 3
vertex 4.59 21.01 0
vertex 5.25 21.8 0
endloop
endfacet
facet normal 0.575 -0.818 -0.016
outer loop
vertex 4.85 21.46 3
vertex 5.25 21.8 0
vertex 5.49 21.91 3
endloop
endfacet
facet normal 0.258 -0.966 0.015
outer loop
vertex 5.49 21.91 3
vertex 5.25 21.8 0
vertex 6 22 0
endloop
endfacet
facet normal 0 -1 -0.03
outer loop
vertex 5.49 21.91 3
vertex 6 22 0
vertex 6.51 21.91 3
endloop
endfacet
facet normal -0.499 -0.865 0.059
outer loop
vertex 6.51 21.91 3
vertex 6 22 0
vertex 7.3 21.25 0
endloop
endfacet
facet normal -0.575 -0.818 0.028
outer loop
vertex 6.51 21.91 3
vertex 7.3 21.25 0
vertex 7.15 21.46 3
endloop
endfacet
facet normal -0.965 -0.261 -0.03
outer loop
vertex 7.15 21.46 3
vertex 7.3 21.25 0
vertex 7.48 20.24 3
endloop
endfacet
facet normal -0.998 0 0.06
outer loop
vertex 7.48 20.24 3
vertex 7.3 21.25 0
vertex 7.3 19.75 0
endloop
endfacet
facet normal -0.863 0.504 -0.031
outer loop
vertex 7.48 20.24 3
vertex 7.3 19.75 0
vertex 6.96 19.35 3
endloop
endfacet
facet normal -0.641 0.767 0.03
outer loop
vertex 6.96 19.35 3
vertex 7.3 19.75 0
vertex 6.51 19.09 0
endloop
endfacet
facet normal -0.342 0.939 -0.03
outer loop
vertex 6.96 19.35 3
vertex 6.51 19.09 0
vertex 6 19 3
endloop
endfacet
facet normal 0.497 0.861 0.11
outer loop
vertex 6 19 3
vertex 6.51 19.09 0
vertex 4.7 19.75 3
endloop
endfacet
facet normal 0.424 0.904 0.057
outer loop
vertex 4.7 19.75 3
vertex 6.51 19.09 0
vertex 4.59 19.99 0
endloop
endfacet
facet normal 0.966 -0.258 0.029
outer loop
vertex -85.5 20.5 3
vertex -85.48 20.24 0
vertex -85.3 21.25 3
endloop
endfacet
facet normal 0.965 -0.261 0.03
outer loop
vertex -85.3 21.25 3
vertex -85.48 20.24 0
vertex -85.15 21.46 0
endloop
endfacet
facet normal 0.575 -0.818 -0.028
outer loop
vertex -85.3 21.25 3
vertex -85.15 21.46 0
vertex -84.51 21.91 0
endloop
endfacet
facet normal 0.574 -0.818 -0.029
outer loop
vertex -85.3 21.25 3
vertex -84.51 21.91 0
vertex -84.26 21.98 3
endloop
endfacet
facet normal -0.261 -0.964 0.044
outer loop
vertex -84.26 21.98 3
vertex -84.51 21.91 0
vertex -82.85 21.46 0
endloop
endfacet
facet normal -0.5 -0.862 -0.086
outer loop
vertex -84.26 21.98 3
vertex -82.85 21.46 0
vertex -82.59 21.01 3
endloop
endfacet
facet normal -0.939 -0.342 0.03
outer loop
vertex -82.59 21.01 3
vertex -82.85 21.46 0
vertex -82.5 20.5 0
endloop
endfacet
facet normal -0.996 -0.091 -0.014
outer loop
vertex -82.59 21.01 3
vertex -82.5 20.5 0
vertex -82.52 20.24 3
endloop
endfacet
facet normal -0.766 0.641 0.05
outer loop
vertex -82.52 20.24 3
vertex -82.5 20.5 0
vertex -83.74 19.02 0
endloop
endfacet
facet normal -0.763 0.644 0.049
outer loop
vertex -82.52 20.24 3
vertex -83.74 19.02 0
vertex -83.49 19.09 3
endloop
endfacet
facet normal 0.573 0.817 -0.067
outer loop
vertex -83.49 19.09 3
vertex -83.74 19.02 0
vertex -85.48 20.24 0
endloop
endfacet
facet normal 0.573 0.817 -0.067
outer loop
vertex -83.49 19.09 3
vertex -85.48 20.24 0
vertex -85.5 20.5 3
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -132 49.5 0
vertex -113 49.5 0
vertex -132 49.5 3
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -132 49.5 3
vertex -113 49.5 0
vertex -113 49.5 3
endloop
endfacet
facet normal 1 0 -0
outer loop
vertex -132 37.5 0
vertex -132 49.5 0
vertex -132 37.5 3
endloop
endfacet
facet normal 1 -0 0
outer loop
vertex -132 37.5 3
vertex -132 49.5 0
vertex -132 49.5 3
endloop
endfacet
facet normal 0 1 -0
outer loop
vertex -113 37.5 0
vertex -132 37.5 0
vertex -113 37.5 3
endloop
endfacet
facet normal 0 1 -0
outer loop
vertex -113 37.5 3
vertex -132 37.5 0
vertex -132 37.5 3
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -113 49.5 0
vertex -113 37.5 0
vertex -113 49.5 3
endloop
endfacet
facet normal -1 -0 0
outer loop
vertex -113 49.5 3
vertex -113 37.5 0
vertex -113 37.5 3
endloop
endfacet
facet normal 0.391 0.92 -0
outer loop
vertex -9.47 34.39 0
vertex -9.47 34.39 3
vertex -8.74 34.08 0
endloop
endfacet
facet normal 0.817 -0.577 0
outer loop
vertex -9.47 39.61 0
vertex -9.47 39.61 3
vertex -10.07 38.76 0
endloop
endfacet
facet normal 0.887 -0.46 -0.047
outer loop
vertex -10.07 38.76 0
vertex -9.47 39.61 3
vertex -10.42 37.78 3
endloop
endfacet
facet normal 0.978 -0.203 0.048
outer loop
vertex -10.07 38.76 0
vertex -10.42 37.78 3
vertex -10.49 36.74 0
endloop
endfacet
facet normal 0.988 0.136 -0.07
outer loop
vertex -10.49 36.74 0
vertex -10.42 37.78 3
vertex -10.07 35.24 3
endloop
endfacet
facet normal 0.963 0.27 0
outer loop
vertex -10.49 36.74 0
vertex -10.07 35.24 3
vertex -10.07 35.24 0
endloop
endfacet
facet normal 0.817 0.577 -0
outer loop
vertex -10.07 35.24 0
vertex -10.07 35.24 3
vertex -9.47 34.39 0
endloop
endfacet
facet normal 0.817 0.577 0
outer loop
vertex -9.47 34.39 0
vertex -10.07 35.24 3
vertex -9.47 34.39 3
endloop
endfacet
facet normal 0.391 -0.92 0
outer loop
vertex -8.74 39.92 3
vertex -9.47 39.61 3
vertex -9.47 39.61 0
endloop
endfacet
facet normal -0 -1 -0
outer loop
vertex -4.27 39.92 3
vertex -8.74 39.92 3
vertex -4.27 39.92 0
endloop
endfacet
facet normal 0.059 -0.994 0.088
outer loop
vertex -4.27 39.92 0
vertex -8.74 39.92 3
vertex -9.47 39.61 0
endloop
endfacet
facet normal -0.834 0.552 0
outer loop
vertex -4.27 34.08 0
vertex -4.27 34.08 3
vertex -3.06 35.91 0
endloop
endfacet
facet normal -0.871 0.489 -0.053
outer loop
vertex -3.06 35.91 0
vertex -4.27 34.08 3
vertex -2.94 36.45 3
endloop
endfacet
facet normal -0.996 -0.073 0.053
outer loop
vertex -3.06 35.91 0
vertex -2.94 36.45 3
vertex -3.06 38.09 3
endloop
endfacet
facet normal -0.996 -0.074 0.054
outer loop
vertex -3.06 35.91 0
vertex -3.06 38.09 3
vertex -3.26 38.61 0
endloop
endfacet
facet normal -0.791 -0.61 -0.053
outer loop
vertex -3.26 38.61 0
vertex -3.06 38.09 3
vertex -4.27 39.92 0
endloop
endfacet
facet normal -0.834 -0.552 0
outer loop
vertex -4.27 39.92 0
vertex -3.06 38.09 3
vertex -4.27 39.92 3
endloop
endfacet
facet normal 0.059 0.994 -0.088
outer loop
vertex -9.47 34.39 3
vertex -4.27 34.08 3
vertex -8.74 34.08 0
endloop
endfacet
facet normal -0 1 0
outer loop
vertex -8.74 34.08 0
vertex -4.27 34.08 3
vertex -4.27 34.08 0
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
facet normal 0.726 -0.686 -0.043
outer loop
vertex -27.96 -3.34 35
vertex -27.86 -3.11 33
vertex -25.87 -1.13 35
endloop
endfacet
facet normal 0.705 -0.709 0
outer loop
vertex -25.87 -1.13 35
vertex -27.86 -3.11 33
vertex -25.87 -1.13 33
endloop
endfacet
facet normal 0.999 -0.015 0.03
outer loop
vertex -28.2 -4.75 35
vertex -28.18 -7.46 33
vertex -28.13 -4.11 33
endloop
endfacet
facet normal 0.986 -0.168 -0.019
outer loop
vertex -28.2 -4.75 35
vertex -28.13 -4.11 33
vertex -27.96 -3.34 35
endloop
endfacet
facet normal 0.965 -0.261 0.018
outer loop
vertex -27.96 -3.34 35
vertex -28.13 -4.11 33
vertex -27.86 -3.11 33
endloop
endfacet
facet normal 0.957 0.286 -0.042
outer loop
vertex -27.84 -8.6 35
vertex -28 -8.36 33
vertex -28.18 -7.46 35
endloop
endfacet
facet normal 0.981 0.196 0
outer loop
vertex -28.18 -7.46 35
vertex -28 -8.36 33
vertex -28.18 -7.46 33
endloop
endfacet
facet normal 1 0.007 0
outer loop
vertex -28.18 -7.46 35
vertex -28.18 -7.46 33
vertex -28.2 -4.75 35
endloop
endfacet
facet normal 0.061 0.992 -0.108
outer loop
vertex -26.68 -8.89 33
vertex -27.49 -8.84 33
vertex -27.84 -8.6 35
endloop
endfacet
facet normal 0.685 0.728 0.033
outer loop
vertex -27.84 -8.6 35
vertex -27.49 -8.84 33
vertex -28 -8.36 33
endloop
endfacet
facet normal -0.764 0.645 -0.034
outer loop
vertex -26.04 -8.36 35
vertex -26.18 -8.63 33
vertex -26.42 -8.81 35
endloop
endfacet
facet normal -0.461 0.887 0.024
outer loop
vertex -26.42 -8.81 35
vertex -26.18 -8.63 33
vertex -26.68 -8.89 33
endloop
endfacet
facet normal 0.146 0.988 -0.058
outer loop
vertex -26.42 -8.81 35
vertex -26.68 -8.89 33
vertex -27.84 -8.6 35
endloop
endfacet
facet normal -1 0.012 0
outer loop
vertex -25.87 -1.13 33
vertex -25.95 -7.96 33
vertex -25.87 -1.13 35
endloop
endfacet
facet normal -0.999 0.023 -0.04
outer loop
vertex -25.87 -1.13 35
vertex -25.95 -7.96 33
vertex -26.04 -8.36 35
endloop
endfacet
facet normal -0.946 0.325 0.022
outer loop
vertex -26.04 -8.36 35
vertex -25.95 -7.96 33
vertex -26.18 -8.63 33
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -35.26 2.24 33
vertex -28.24 2.24 33
vertex -35.26 2.24 35
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -35.26 2.24 35
vertex -28.24 2.24 33
vertex -28.24 2.24 35
endloop
endfacet
facet normal -0.967 0.253 0.022
outer loop
vertex -34.61 8.28 35
vertex -34.76 7.88 33
vertex -35.1 6.41 35
endloop
endfacet
facet normal -0.98 0.197 -0.022
outer loop
vertex -35.1 6.41 35
vertex -34.76 7.88 33
vertex -35.17 5.84 33
endloop
endfacet
facet normal -0.999 0.038 0.024
outer loop
vertex -35.1 6.41 35
vertex -35.17 5.84 33
vertex -35.26 2.24 35
endloop
endfacet
facet normal -1 0.025 0
outer loop
vertex -35.26 2.24 35
vertex -35.17 5.84 33
vertex -35.26 2.24 33
endloop
endfacet
facet normal -0.639 0.769 0
outer loop
vertex -32.44 10.72 35
vertex -32.44 10.72 33
vertex -33.62 9.74 33
endloop
endfacet
facet normal -0.663 0.748 0.024
outer loop
vertex -32.44 10.72 35
vertex -33.62 9.74 33
vertex -33.93 9.4 35
endloop
endfacet
facet normal -0.854 0.518 -0.044
outer loop
vertex -33.93 9.4 35
vertex -33.62 9.74 33
vertex -34.61 8.28 35
endloop
endfacet
facet normal -0.852 0.522 -0.041
outer loop
vertex -34.61 8.28 35
vertex -33.62 9.74 33
vertex -34.76 7.88 33
endloop
endfacet
facet normal -0.021 1 -0.017
outer loop
vertex -25.89 12.19 33
vertex -28.32 12.14 33
vertex -27.59 12.19 35
endloop
endfacet
facet normal -0.133 0.991 0.024
outer loop
vertex -27.59 12.19 35
vertex -28.32 12.14 33
vertex -29.68 11.91 35
endloop
endfacet
facet normal -0.192 0.981 -0.018
outer loop
vertex -29.68 11.91 35
vertex -28.32 12.14 33
vertex -30.31 11.75 33
endloop
endfacet
facet normal -0.395 0.917 0.051
outer loop
vertex -29.68 11.91 35
vertex -30.31 11.75 33
vertex -32.44 10.72 35
endloop
endfacet
facet normal -0.435 0.9 0
outer loop
vertex -32.44 10.72 35
vertex -30.31 11.75 33
vertex -32.44 10.72 33
endloop
endfacet
facet normal 0.51 0.856 -0.085
outer loop
vertex -20.22 10.15 33
vertex -22.79 11.68 33
vertex -21.6 11.17 35
endloop
endfacet
facet normal 0.16 0.975 0.153
outer loop
vertex -21.6 11.17 35
vertex -22.79 11.68 33
vertex -25.89 12.19 33
endloop
endfacet
facet normal 0.266 0.961 -0.081
outer loop
vertex -21.6 11.17 35
vertex -25.89 12.19 33
vertex -25.03 12.12 35
endloop
endfacet
facet normal 0.027 0.999 0.023
outer loop
vertex -25.03 12.12 35
vertex -25.89 12.19 33
vertex -27.59 12.19 35
endloop
endfacet
facet normal 0.871 0.488 0.05
outer loop
vertex -18.89 8.04 35
vertex -19.28 8.94 33
vertex -19.86 9.77 35
endloop
endfacet
facet normal 0.789 0.613 -0.026
outer loop
vertex -19.86 9.77 35
vertex -19.28 8.94 33
vertex -20.22 10.15 33
endloop
endfacet
facet normal 0.626 0.779 0.035
outer loop
vertex -19.86 9.77 35
vertex -20.22 10.15 33
vertex -21.6 11.17 35
endloop
endfacet
facet normal 1 0.011 0
outer loop
vertex -18.38 -12.82 35
vertex -18.38 -12.82 33
vertex -18.6 6.33 35
endloop
endfacet
facet normal 1 0.01 0.018
outer loop
vertex -18.6 6.33 35
vertex -18.38 -12.82 33
vertex -18.56 5.94 33
endloop
endfacet
facet normal 0.986 0.167 -0.013
outer loop
vertex -18.6 6.33 35
vertex -18.56 5.94 33
vertex -18.89 8.04 35
endloop
endfacet
facet normal 0.969 0.233 -0.084
outer loop
vertex -18.89 8.04 35
vertex -18.56 5.94 33
vertex -19.28 8.94 33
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
facet normal -1 0 0
outer loop
vertex -25.66 -10.64 33
vertex -25.66 -12.82 33
vertex -25.66 -10.64 35
endloop
endfacet
facet normal -1 -0 0
outer loop
vertex -25.66 -10.64 35
vertex -25.66 -12.82 33
vertex -25.66 -12.82 35
endloop
endfacet
facet normal 0.55 -0.832 -0.073
outer loop
vertex -28.31 -13.02 33
vertex -26.45 -11.79 33
vertex -27.44 -12.62 35
endloop
endfacet
facet normal 0.613 -0.79 -0.024
outer loop
vertex -27.44 -12.62 35
vertex -26.45 -11.79 33
vertex -26.68 -12.03 35
endloop
endfacet
facet normal 0.824 -0.566 0.027
outer loop
vertex -26.68 -12.03 35
vertex -26.45 -11.79 33
vertex -25.66 -10.64 33
endloop
endfacet
facet normal 0.806 -0.592 0
outer loop
vertex -26.68 -12.03 35
vertex -25.66 -10.64 33
vertex -25.66 -10.64 35
endloop
endfacet
facet normal -0.006 -0.997 -0.082
outer loop
vertex -31.9 -13 33
vertex -28.31 -13.02 33
vertex -28.95 -13.18 35
endloop
endfacet
facet normal 0.347 -0.937 0.036
outer loop
vertex -28.95 -13.18 35
vertex -28.31 -13.02 33
vertex -27.44 -12.62 35
endloop
endfacet
facet normal -0.449 -0.893 -0
outer loop
vertex -33.83 -12.03 35
vertex -33.83 -12.03 33
vertex -31.9 -13 35
endloop
endfacet
facet normal -0.449 -0.893 0
outer loop
vertex -31.9 -13 35
vertex -33.83 -12.03 33
vertex -31.9 -13 33
endloop
endfacet
facet normal -0.061 -0.998 -0
outer loop
vertex -31.9 -13 35
vertex -31.9 -13 33
vertex -28.95 -13.18 35
endloop
endfacet
facet normal -0.987 -0.155 -0.046
outer loop
vertex -35.1 -9.41 35
vertex -35.26 -7.8 33
vertex -34.85 -10.41 33
endloop
endfacet
facet normal -0.955 -0.294 0.028
outer loop
vertex -35.1 -9.41 35
vertex -34.85 -10.41 33
vertex -34.62 -10.97 35
endloop
endfacet
facet normal -0.845 -0.532 -0.052
outer loop
vertex -34.62 -10.97 35
vertex -34.85 -10.41 33
vertex -33.83 -12.03 33
endloop
endfacet
facet normal -0.802 -0.598 0
outer loop
vertex -34.62 -10.97 35
vertex -33.83 -12.03 33
vertex -33.83 -12.03 35
endloop
endfacet
facet normal -0.996 0.009 0.087
outer loop
vertex -35.04 -3 35
vertex -35.26 -7.8 33
vertex -35.1 -9.41 35
endloop
endfacet
facet normal -0.829 0.56 0.013
outer loop
vertex -34.27 -1.43 35
vertex -34.39 -1.56 33
vertex -34.77 -2.17 35
endloop
endfacet
facet normal -0.947 0.308 -0.086
outer loop
vertex -34.77 -2.17 35
vertex -34.39 -1.56 33
vertex -35.04 -3 35
endloop
endfacet
facet normal -0.911 0.411 0
outer loop
vertex -35.04 -3 35
vertex -34.39 -1.56 33
vertex -35.04 -3 33
endloop
endfacet
facet normal -0.999 0.046 0
outer loop
vertex -35.04 -3 35
vertex -35.04 -3 33
vertex -35.26 -7.8 33
endloop
endfacet
facet normal -0.406 0.913 -0.045
outer loop
vertex -32.3 -0.18 35
vertex -28.44 1.44 33
vertex -33.38 -0.76 33
endloop
endfacet
facet normal -0.535 0.844 0.044
outer loop
vertex -32.3 -0.18 35
vertex -33.38 -0.76 33
vertex -34.27 -1.43 35
endloop
endfacet
facet normal -0.621 0.784 -0.014
outer loop
vertex -34.27 -1.43 35
vertex -33.38 -0.76 33
vertex -34.39 -1.56 33
endloop
endfacet
facet normal -0.423 0.906 -0.031
outer loop
vertex -26.15 2.69 35
vertex -26.24 2.58 33
vertex -32.3 -0.18 35
endloop
endfacet
facet normal -0.454 0.875 -0.166
outer loop
vertex -32.3 -0.18 35
vertex -26.24 2.58 33
vertex -28.44 1.44 33
endloop
endfacet
facet normal -0.994 0.057 -0.094
outer loop
vertex -25.94 6.35 35
vertex -25.9 3.75 33
vertex -26.15 2.69 35
endloop
endfacet
facet normal -0.96 0.279 0.028
outer loop
vertex -26.15 2.69 35
vertex -25.9 3.75 33
vertex -26.24 2.58 33
endloop
endfacet
facet normal -0.912 -0.402 -0.083
outer loop
vertex -26.54 7.71 35
vertex -26.16 7.26 33
vertex -25.94 6.35 35
endloop
endfacet
facet normal -0.994 -0.074 0.076
outer loop
vertex -25.94 6.35 35
vertex -26.16 7.26 33
vertex -25.9 3.75 33
endloop
endfacet
facet normal -0.066 -0.996 -0.056
outer loop
vertex -27.6 7.78 35
vertex -26.95 7.85 33
vertex -26.54 7.71 35
endloop
endfacet
facet normal -0.597 -0.799 0.066
outer loop
vertex -26.54 7.71 35
vertex -26.95 7.85 33
vertex -26.16 7.26 33
endloop
endfacet
facet normal 0.751 -0.659 -0.052
outer loop
vertex -28.1 7.21 35
vertex -27.88 7.62 33
vertex -27.6 7.78 35
endloop
endfacet
facet normal 0.24 -0.97 0.044
outer loop
vertex -27.6 7.78 35
vertex -27.88 7.62 33
vertex -26.95 7.85 33
endloop
endfacet
facet normal 1 -0.012 0
outer loop
vertex -28.24 2.24 35
vertex -28.24 2.24 33
vertex -28.19 6.48 33
endloop
endfacet
facet normal 0.999 -0.028 -0.035
outer loop
vertex -28.24 2.24 35
vertex -28.19 6.48 33
vertex -28.1 7.21 35
endloop
endfacet
facet normal 0.964 -0.262 0.052
outer loop
vertex -28.1 7.21 35
vertex -28.19 6.48 33
vertex -27.88 7.62 33
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -35.26 2.24 35
vertex -28.24 2.24 35
vertex -35.1 6.41 35
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex -35.1 6.41 35
vertex -28.24 2.24 35
vertex -34.61 8.28 35
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -28.24 2.24 35
vertex -28.1 7.21 35
vertex -34.61 8.28 35
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -28.1 7.21 35
vertex -27.6 7.78 35
vertex -34.61 8.28 35
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex -34.61 8.28 35
vertex -27.6 7.78 35
vertex -32.44 10.72 35
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex -32.44 10.72 35
vertex -27.6 7.78 35
vertex -29.68 11.91 35
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -29.68 11.91 35
vertex -27.6 7.78 35
vertex -27.59 12.19 35
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -27.59 12.19 35
vertex -27.6 7.78 35
vertex -26.54 7.71 35
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -27.59 12.19 35
vertex -26.54 7.71 35
vertex -25.03 12.12 35
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -25.03 12.12 35
vertex -26.54 7.71 35
vertex -21.6 11.17 35
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -21.6 11.17 35
vertex -26.54 7.71 35
vertex -25.94 6.35 35
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -21.6 11.17 35
vertex -25.94 6.35 35
vertex -19.86 9.77 35
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -19.86 9.77 35
vertex -25.94 6.35 35
vertex -18.6 6.33 35
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex -19.86 9.77 35
vertex -18.6 6.33 35
vertex -18.89 8.04 35
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -18.6 6.33 35
vertex -25.94 6.35 35
vertex -26.15 2.69 35
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -18.6 6.33 35
vertex -26.15 2.69 35
vertex -25.87 -1.13 35
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -25.87 -1.13 35
vertex -26.15 2.69 35
vertex -32.3 -0.18 35
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -25.87 -1.13 35
vertex -32.3 -0.18 35
vertex -34.27 -1.43 35
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -25.87 -1.13 35
vertex -34.27 -1.43 35
vertex -27.96 -3.34 35
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -27.96 -3.34 35
vertex -34.27 -1.43 35
vertex -28.2 -4.75 35
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -28.2 -4.75 35
vertex -34.27 -1.43 35
vertex -35.04 -3 35
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -28.2 -4.75 35
vertex -35.04 -3 35
vertex -35.1 -9.41 35
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -28.2 -4.75 35
vertex -35.1 -9.41 35
vertex -28.18 -7.46 35
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -34.27 -1.43 35
vertex -34.77 -2.17 35
vertex -35.04 -3 35
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -28.18 -7.46 35
vertex -35.1 -9.41 35
vertex -27.84 -8.6 35
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -27.84 -8.6 35
vertex -35.1 -9.41 35
vertex -31.9 -13 35
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -31.9 -13 35
vertex -35.1 -9.41 35
vertex -33.83 -12.03 35
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -33.83 -12.03 35
vertex -35.1 -9.41 35
vertex -34.62 -10.97 35
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -27.84 -8.6 35
vertex -31.9 -13 35
vertex -28.95 -13.18 35
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -27.84 -8.6 35
vertex -28.95 -13.18 35
vertex -27.44 -12.62 35
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -27.44 -12.62 35
vertex -26.68 -12.03 35
vertex -27.84 -8.6 35
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -27.84 -8.6 35
vertex -26.68 -12.03 35
vertex -26.42 -8.81 35
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -26.42 -8.81 35
vertex -26.68 -12.03 35
vertex -25.66 -10.64 35
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex -26.42 -8.81 35
vertex -25.66 -10.64 35
vertex -26.04 -8.36 35
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -26.04 -8.36 35
vertex -25.66 -10.64 35
vertex -18.38 -12.82 35
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex -26.04 -8.36 35
vertex -18.38 -12.82 35
vertex -25.87 -1.13 35
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -25.66 -10.64 35
vertex -25.66 -12.82 35
vertex -18.38 -12.82 35
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -18.38 -12.82 35
vertex -18.6 6.33 35
vertex -25.87 -1.13 35
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -32.44 10.72 35
vertex -33.93 9.4 35
vertex -34.61 8.28 35
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -26.68 -8.89 33
vertex -25.87 -1.13 33
vertex -27.49 -8.84 33
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -27.49 -8.84 33
vertex -25.87 -1.13 33
vertex -27.86 -3.11 33
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -27.49 -8.84 33
vertex -27.86 -3.11 33
vertex -28.18 -7.46 33
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -28.18 -7.46 33
vertex -27.86 -3.11 33
vertex -28.13 -4.11 33
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -27.49 -8.84 33
vertex -28.18 -7.46 33
vertex -28 -8.36 33
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -25.87 -1.13 33
vertex -26.68 -8.89 33
vertex -25.95 -7.96 33
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -25.95 -7.96 33
vertex -26.68 -8.89 33
vertex -26.18 -8.63 33
endloop
endfacet
facet normal 1 0 -0
outer loop
vertex -47.34 5.37 33
vertex -47.34 12.04 33
vertex -47.34 5.37 35
endloop
endfacet
facet normal 1 -0 0
outer loop
vertex -47.34 5.37 35
vertex -47.34 12.04 33
vertex -47.34 12.04 35
endloop
endfacet
facet normal -0.233 0.972 0.043
outer loop
vertex -45.51 5.72 35
vertex -45.38 5.84 33
vertex -47.34 5.37 33
endloop
endfacet
facet normal -0.188 0.982 0
outer loop
vertex -45.51 5.72 35
vertex -47.34 5.37 33
vertex -47.34 5.37 35
endloop
endfacet
facet normal -1 0.032 0
outer loop
vertex -45.04 10.66 33
vertex -45.18 6.23 33
vertex -45.04 10.66 35
endloop
endfacet
facet normal -1 0.032 0
outer loop
vertex -45.04 10.66 35
vertex -45.18 6.23 33
vertex -45.18 6.23 35
endloop
endfacet
facet normal -0.89 0.456 0
outer loop
vertex -45.18 6.23 35
vertex -45.18 6.23 33
vertex -45.38 5.84 33
endloop
endfacet
facet normal -0.839 0.543 -0.022
outer loop
vertex -45.18 6.23 35
vertex -45.38 5.84 33
vertex -45.51 5.72 35
endloop
endfacet
facet normal -0.926 -0.377 -0
outer loop
vertex -45.37 11.47 35
vertex -45.37 11.47 33
vertex -45.04 10.66 33
endloop
endfacet
facet normal -0.926 -0.377 0
outer loop
vertex -45.37 11.47 35
vertex -45.04 10.66 33
vertex -45.04 10.66 35
endloop
endfacet
facet normal -0.278 -0.961 -0
outer loop
vertex -47.34 12.04 35
vertex -47.34 12.04 33
vertex -45.37 11.47 33
endloop
endfacet
facet normal -0.278 -0.961 0
outer loop
vertex -47.34 12.04 35
vertex -45.37 11.47 33
vertex -45.37 11.47 35
endloop
endfacet
facet normal 0.004 1 -0
outer loop
vertex -47.08 17.15 33
vertex -55.14 17.18 33
vertex -55.14 17.18 35
endloop
endfacet
facet normal 0.081 0.996 -0.028
outer loop
vertex -42.7 16.85 35
vertex -42.15 16.75 33
vertex -47.08 17.15 33
endloop
endfacet
facet normal 0.026 0.995 0.091
outer loop
vertex -42.7 16.85 35
vertex -47.08 17.15 33
vertex -55.14 17.18 35
endloop
endfacet
facet normal 0.775 0.63 0.048
outer loop
vertex -38.68 14.09 35
vertex -39.28 14.98 33
vertex -39.99 15.7 35
endloop
endfacet
facet normal 0.521 0.845 -0.119
outer loop
vertex -39.99 15.7 35
vertex -39.28 14.98 33
vertex -42.15 16.75 33
endloop
endfacet
facet normal 0.517 0.848 -0.113
outer loop
vertex -39.99 15.7 35
vertex -42.15 16.75 33
vertex -41.22 16.45 35
endloop
endfacet
facet normal 0.261 0.965 0.023
outer loop
vertex -41.22 16.45 35
vertex -42.15 16.75 33
vertex -42.7 16.85 35
endloop
endfacet
facet normal 0.988 0.149 -0.05
outer loop
vertex -37.9 11.57 35
vertex -37.75 9.91 33
vertex -38.21 12.96 33
endloop
endfacet
facet normal 0.954 0.295 0.057
outer loop
vertex -37.9 11.57 35
vertex -38.21 12.96 33
vertex -38.68 14.09 35
endloop
endfacet
facet normal 0.882 0.467 -0.057
outer loop
vertex -38.68 14.09 35
vertex -38.21 12.96 33
vertex -39.28 14.98 33
endloop
endfacet
facet normal 0.856 -0.516 -0.028
outer loop
vertex -38.84 3.99 33
vertex -38.22 5.02 33
vertex -38.6 4.28 35
endloop
endfacet
facet normal 0.917 -0.398 0.027
outer loop
vertex -38.6 4.28 35
vertex -38.22 5.02 33
vertex -38.07 5.5 35
endloop
endfacet
facet normal 0.994 -0.096 -0.052
outer loop
vertex -38.07 5.5 35
vertex -38.22 5.02 33
vertex -37.75 9.91 33
endloop
endfacet
facet normal 0.995 -0.028 0.098
outer loop
vertex -38.07 5.5 35
vertex -37.75 9.91 33
vertex -37.9 11.57 35
endloop
endfacet
facet normal 0.187 -0.982 0
outer loop
vertex -42.02 2.83 33
vertex -40.34 3.15 33
vertex -42.02 2.83 35
endloop
endfacet
facet normal 0.259 -0.964 0.063
outer loop
vertex -42.02 2.83 35
vertex -40.34 3.15 33
vertex -39.49 3.51 35
endloop
endfacet
facet normal 0.488 -0.871 -0.051
outer loop
vertex -39.49 3.51 35
vertex -40.34 3.15 33
vertex -38.84 3.99 33
endloop
endfacet
facet normal 0.654 -0.756 0.031
outer loop
vertex -39.49 3.51 35
vertex -38.84 3.99 33
vertex -38.6 4.28 35
endloop
endfacet
facet normal 0.382 0.924 0
outer loop
vertex -39.41 1.75 35
vertex -39.41 1.75 33
vertex -42.02 2.83 33
endloop
endfacet
facet normal 0.382 0.924 -0
outer loop
vertex -39.41 1.75 35
vertex -42.02 2.83 33
vertex -42.02 2.83 35
endloop
endfacet
facet normal 0.77 0.636 0.059
outer loop
vertex -38.06 -0.07 35
vertex -38.27 0.37 33
vertex -39.41 1.75 33
endloop
endfacet
facet normal 0.803 0.596 -0
outer loop
vertex -38.06 -0.07 35
vertex -39.41 1.75 33
vertex -39.41 1.75 35
endloop
endfacet
facet normal 1 0.005 0
outer loop
vertex -37.73 -12.82 35
vertex -37.73 -12.82 33
vertex -37.79 -1.72 35
endloop
endfacet
facet normal 1 0.005 0
outer loop
vertex -37.79 -1.72 35
vertex -37.73 -12.82 33
vertex -37.79 -1.72 33
endloop
endfacet
facet normal 0.987 0.161 0
outer loop
vertex -37.79 -1.72 35
vertex -37.79 -1.72 33
vertex -38.06 -0.07 35
endloop
endfacet
facet normal 0.973 0.224 -0.053
outer loop
vertex -38.06 -0.07 35
vertex -37.79 -1.72 33
vertex -38.27 0.37 33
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
facet normal -0.956 -0.293 -0.026
outer loop
vertex -45.41 0.2 35
vertex -45.31 0.05 33
vertex -45.07 -0.91 35
endloop
endfacet
facet normal -0.985 -0.168 0.038
outer loop
vertex -45.07 -0.91 35
vertex -45.31 0.05 33
vertex -45 -1.77 33
endloop
endfacet
facet normal -0.999 -0.008 -0.031
outer loop
vertex -45.07 -0.91 35
vertex -45 -1.77 33
vertex -44.97 -12.82 35
endloop
endfacet
facet normal -1 -0.003 0
outer loop
vertex -44.97 -12.82 35
vertex -45 -1.77 33
vertex -44.97 -12.82 33
endloop
endfacet
facet normal -0.251 -0.968 -0
outer loop
vertex -47.34 0.7 35
vertex -47.34 0.7 33
vertex -45.41 0.2 35
endloop
endfacet
facet normal -0.304 -0.951 0.056
outer loop
vertex -45.41 0.2 35
vertex -47.34 0.7 33
vertex -45.31 0.05 33
endloop
endfacet
facet normal 1 0 -0
outer loop
vertex -47.34 -12.82 33
vertex -47.34 0.7 33
vertex -47.34 -12.82 35
endloop
endfacet
facet normal 1 -0 0
outer loop
vertex -47.34 -12.82 35
vertex -47.34 0.7 33
vertex -47.34 0.7 35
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
vertex -47.34 0.7 35
vertex -55.14 17.18 35
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -55.14 17.18 35
vertex -47.34 0.7 35
vertex -47.34 5.37 35
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -55.14 17.18 35
vertex -47.34 5.37 35
vertex -47.34 12.04 35
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -55.14 -12.82 35
vertex -47.34 -12.82 35
vertex -47.34 0.7 35
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex -47.34 0.7 35
vertex -45.41 0.2 35
vertex -47.34 5.37 35
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -47.34 5.37 35
vertex -45.41 0.2 35
vertex -42.02 2.83 35
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -42.02 2.83 35
vertex -45.41 0.2 35
vertex -45.07 -0.91 35
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -42.02 2.83 35
vertex -45.07 -0.91 35
vertex -44.97 -12.82 35
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -42.02 2.83 35
vertex -44.97 -12.82 35
vertex -39.41 1.75 35
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -39.41 1.75 35
vertex -44.97 -12.82 35
vertex -37.79 -1.72 35
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -44.97 -12.82 35
vertex -37.73 -12.82 35
vertex -37.79 -1.72 35
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex -39.41 1.75 35
vertex -37.79 -1.72 35
vertex -38.06 -0.07 35
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -42.02 2.83 35
vertex -45.51 5.72 35
vertex -47.34 5.37 35
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -45.04 10.66 35
vertex -42.02 2.83 35
vertex -37.9 11.57 35
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -37.9 11.57 35
vertex -42.02 2.83 35
vertex -38.07 5.5 35
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -38.07 5.5 35
vertex -42.02 2.83 35
vertex -39.49 3.51 35
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -38.07 5.5 35
vertex -39.49 3.51 35
vertex -38.6 4.28 35
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -37.9 11.57 35
vertex -38.68 14.09 35
vertex -39.99 15.7 35
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -37.9 11.57 35
vertex -39.99 15.7 35
vertex -45.04 10.66 35
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -45.04 10.66 35
vertex -39.99 15.7 35
vertex -41.22 16.45 35
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -45.04 10.66 35
vertex -41.22 16.45 35
vertex -42.7 16.85 35
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -45.04 10.66 35
vertex -42.7 16.85 35
vertex -45.37 11.47 35
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -45.37 11.47 35
vertex -42.7 16.85 35
vertex -47.34 12.04 35
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -47.34 12.04 35
vertex -42.7 16.85 35
vertex -55.14 17.18 35
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -42.02 2.83 35
vertex -45.04 10.66 35
vertex -45.18 6.23 35
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -45.18 6.23 35
vertex -45.51 5.72 35
vertex -42.02 2.83 35
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -47.34 12.04 33
vertex -47.34 5.37 33
vertex -45.38 5.84 33
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -47.34 12.04 33
vertex -45.38 5.84 33
vertex -45.37 11.47 33
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -45.37 11.47 33
vertex -45.38 5.84 33
vertex -45.04 10.66 33
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -45.04 10.66 33
vertex -45.38 5.84 33
vertex -45.18 6.23 33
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
facet normal 0 -1 0
outer loop
vertex -85.85 8.1 35
vertex -78.6 8.1 33
vertex -78.6 8.1 35
endloop
endfacet
facet normal -1 -0.03 0
outer loop
vertex -85.96 11.82 33
vertex -85.85 8.1 33
vertex -85.85 8.1 35
endloop
endfacet
facet normal -0.942 -0.334 -0.044
outer loop
vertex -86.29 12.49 35
vertex -86.13 12.3 33
vertex -85.96 11.82 33
endloop
endfacet
facet normal -0.897 -0.442 0
outer loop
vertex -86.29 12.49 35
vertex -85.96 11.82 33
vertex -85.96 11.82 35
endloop
endfacet
facet normal -1 -0.03 -0
outer loop
vertex -85.96 11.82 35
vertex -85.96 11.82 33
vertex -85.85 8.1 35
endloop
endfacet
facet normal -0.079 -0.997 0.021
outer loop
vertex -87.22 12.72 35
vertex -87.38 12.69 33
vertex -86.5 12.62 33
endloop
endfacet
facet normal -0.24 -0.97 -0.038
outer loop
vertex -87.22 12.72 35
vertex -86.5 12.62 33
vertex -86.29 12.49 35
endloop
endfacet
facet normal -0.654 -0.756 0.02
outer loop
vertex -86.29 12.49 35
vertex -86.5 12.62 33
vertex -86.13 12.3 33
endloop
endfacet
facet normal 0.689 -0.721 0.08
outer loop
vertex -88.03 12.29 35
vertex -88.28 11.83 33
vertex -87.38 12.69 33
endloop
endfacet
facet normal 0.469 -0.883 -0.024
outer loop
vertex -88.03 12.29 35
vertex -87.38 12.69 33
vertex -87.22 12.72 35
endloop
endfacet
facet normal 0.979 -0.203 0.013
outer loop
vertex -88.39 11.43 35
vertex -88.46 10.96 33
vertex -88.28 11.83 33
endloop
endfacet
facet normal 0.922 -0.386 -0.026
outer loop
vertex -88.39 11.43 35
vertex -88.28 11.83 33
vertex -88.03 12.29 35
endloop
endfacet
facet normal 0.99 0.137 0.036
outer loop
vertex -88.17 8.35 35
vertex -88.07 8.15 33
vertex -88.46 10.96 33
endloop
endfacet
facet normal 0.996 0.071 -0.052
outer loop
vertex -88.17 8.35 35
vertex -88.46 10.96 33
vertex -88.39 11.43 35
endloop
endfacet
facet normal 0.593 0.789 -0.161
outer loop
vertex -83.5 4.84 35
vertex -86.69 6.83 33
vertex -88.17 8.35 35
endloop
endfacet
facet normal 0.691 0.722 -0.038
outer loop
vertex -88.17 8.35 35
vertex -86.69 6.83 33
vertex -88.07 8.15 33
endloop
endfacet
facet normal 0.699 0.715 -0.026
outer loop
vertex -79.49 1.49 35
vertex -79.31 1.24 33
vertex -81.62 3.5 33
endloop
endfacet
facet normal 0.639 0.764 0.088
outer loop
vertex -79.49 1.49 35
vertex -81.62 3.5 33
vertex -83.5 4.84 35
endloop
endfacet
facet normal 0.548 0.835 -0.044
outer loop
vertex -83.5 4.84 35
vertex -81.62 3.5 33
vertex -86.69 6.83 33
endloop
endfacet
facet normal 1 0.011 0.024
outer loop
vertex -78 -6.65 35
vertex -77.98 -4.09 33
vertex -78.04 -3.1 35
endloop
endfacet
facet normal 0.983 0.174 -0.056
outer loop
vertex -78.04 -3.1 35
vertex -77.98 -4.09 33
vertex -78.72 0.1 33
endloop
endfacet
facet normal 0.982 0.189 -0.032
outer loop
vertex -78.04 -3.1 35
vertex -78.72 0.1 33
vertex -78.59 -0.24 35
endloop
endfacet
facet normal 0.888 0.46 0.02
outer loop
vertex -78.59 -0.24 35
vertex -78.72 0.1 33
vertex -79.31 1.24 33
endloop
endfacet
facet normal 0.887 0.461 0.022
outer loop
vertex -78.59 -0.24 35
vertex -79.31 1.24 33
vertex -79.49 1.49 35
endloop
endfacet
facet normal 0.949 -0.316 0
outer loop
vertex -78.71 -9.88 35
vertex -78.71 -9.88 33
vertex -78.25 -8.5 33
endloop
endfacet
facet normal 0.974 -0.214 0.076
outer loop
vertex -78.71 -9.88 35
vertex -78.25 -8.5 33
vertex -78 -6.65 35
endloop
endfacet
facet normal 0.996 -0.061 -0.068
outer loop
vertex -78 -6.65 35
vertex -78.25 -8.5 33
vertex -77.98 -4.09 33
endloop
endfacet
facet normal 0.573 -0.819 0
outer loop
vertex -81.6 -12.44 35
vertex -81.6 -12.44 33
vertex -79.47 -10.95 33
endloop
endfacet
facet normal 0.543 -0.838 -0.046
outer loop
vertex -81.6 -12.44 35
vertex -79.47 -10.95 33
vertex -79.81 -11.28 35
endloop
endfacet
facet normal 0.815 -0.579 0.043
outer loop
vertex -79.81 -11.28 35
vertex -79.47 -10.95 33
vertex -78.71 -9.88 33
endloop
endfacet
facet normal 0.786 -0.618 0
outer loop
vertex -79.81 -11.28 35
vertex -78.71 -9.88 33
vertex -78.71 -9.88 35
endloop
endfacet
facet normal 0.093 -0.996 0
outer loop
vertex -86.61 -13.45 35
vertex -86.61 -13.45 33
vertex -83.93 -13.2 33
endloop
endfacet
facet normal 0.093 -0.996 0
outer loop
vertex -86.61 -13.45 35
vertex -83.93 -13.2 33
vertex -83.93 -13.2 35
endloop
endfacet
facet normal 0.31 -0.951 0
outer loop
vertex -83.93 -13.2 35
vertex -83.93 -13.2 33
vertex -81.6 -12.44 33
endloop
endfacet
facet normal 0.31 -0.951 0
outer loop
vertex -83.93 -13.2 35
vertex -81.6 -12.44 33
vertex -81.6 -12.44 35
endloop
endfacet
facet normal -0.467 -0.884 -0
outer loop
vertex -92.97 -11.64 35
vertex -92.97 -11.64 33
vertex -90.79 -12.79 35
endloop
endfacet
facet normal -0.434 -0.9 -0.045
outer loop
vertex -90.79 -12.79 35
vertex -92.97 -11.64 33
vertex -90.17 -12.99 33
endloop
endfacet
facet normal -0.247 -0.969 0.02
outer loop
vertex -90.79 -12.79 35
vertex -90.17 -12.99 33
vertex -88.83 -13.29 35
endloop
endfacet
facet normal -0.128 -0.99 -0.063
outer loop
vertex -88.83 -13.29 35
vertex -90.17 -12.99 33
vertex -86.61 -13.45 33
endloop
endfacet
facet normal -0.072 -0.997 0
outer loop
vertex -88.83 -13.29 35
vertex -86.61 -13.45 33
vertex -86.61 -13.45 35
endloop
endfacet
facet normal -0.893 -0.447 0.051
outer loop
vertex -95.01 -8.77 35
vertex -94.66 -9.7 33
vertex -94.13 -10.53 35
endloop
endfacet
facet normal -0.752 -0.655 -0.073
outer loop
vertex -94.13 -10.53 35
vertex -94.66 -9.7 33
vertex -92.97 -11.64 33
endloop
endfacet
facet normal -0.691 -0.723 0
outer loop
vertex -94.13 -10.53 35
vertex -92.97 -11.64 33
vertex -92.97 -11.64 35
endloop
endfacet
facet normal -0.999 -0.034 -0.041
outer loop
vertex -95.54 -2.08 33
vertex -95.37 -7.03 33
vertex -95.5 -5.63 35
endloop
endfacet
facet normal -0.987 -0.154 0.044
outer loop
vertex -95.5 -5.63 35
vertex -95.37 -7.03 33
vertex -95.01 -8.77 35
endloop
endfacet
facet normal -0.965 -0.257 -0.05
outer loop
vertex -95.01 -8.77 35
vertex -95.37 -7.03 33
vertex -94.66 -9.7 33
endloop
endfacet
facet normal -1 -0.011 -0
outer loop
vertex -95.54 -2.08 35
vertex -95.54 -2.08 33
vertex -95.5 -5.63 35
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
facet normal 1 0.021 -0
outer loop
vertex -88.18 -7.37 33
vertex -88.29 -2.08 33
vertex -88.29 -2.08 35
endloop
endfacet
facet normal 0.894 0.447 0.038
outer loop
vertex -88.07 -7.76 35
vertex -87.81 -8.11 33
vertex -88.18 -7.37 33
endloop
endfacet
facet normal 0.998 0.039 -0.047
outer loop
vertex -88.07 -7.76 35
vertex -88.18 -7.37 33
vertex -88.29 -2.08 35
endloop
endfacet
facet normal -0.081 0.993 -0.081
outer loop
vertex -86.09 -8.14 35
vertex -86.54 -8.34 33
vertex -87.57 -8.26 35
endloop
endfacet
facet normal 0.178 0.983 0.052
outer loop
vertex -87.57 -8.26 35
vertex -86.54 -8.34 33
vertex -87.81 -8.11 33
endloop
endfacet
facet normal 0.707 0.707 -0.032
outer loop
vertex -87.57 -8.26 35
vertex -87.81 -8.11 33
vertex -88.07 -7.76 35
endloop
endfacet
facet normal -0.781 0.622 0.063
outer loop
vertex -85.66 -7.6 35
vertex -85.52 -7.22 33
vertex -86.09 -8.14 35
endloop
endfacet
facet normal -0.736 0.67 0.099
outer loop
vertex -86.09 -8.14 35
vertex -85.52 -7.22 33
vertex -86.54 -8.34 33
endloop
endfacet
facet normal -0.978 0.208 -0.029
outer loop
vertex -85.37 -6.24 35
vertex -85.52 -7.22 33
vertex -85.66 -7.6 35
endloop
endfacet
facet normal -0.942 -0.335 -0
outer loop
vertex -85.92 -2.72 35
vertex -85.92 -2.72 33
vertex -85.55 -3.76 33
endloop
endfacet
facet normal -0.942 -0.335 0
outer loop
vertex -85.92 -2.72 35
vertex -85.55 -3.76 33
vertex -85.55 -3.76 35
endloop
endfacet
facet normal -0.997 -0.072 -0
outer loop
vertex -85.55 -3.76 35
vertex -85.55 -3.76 33
vertex -85.37 -6.24 35
endloop
endfacet
facet normal -0.997 -0.009 0.079
outer loop
vertex -85.37 -6.24 35
vertex -85.55 -3.76 33
vertex -85.52 -7.22 33
endloop
endfacet
facet normal -0.597 -0.797 -0.093
outer loop
vertex -91.07 1.14 35
vertex -87.37 -1.4 33
vertex -85.92 -2.72 35
endloop
endfacet
facet normal -0.673 -0.739 0
outer loop
vertex -85.92 -2.72 35
vertex -87.37 -1.4 33
vertex -85.92 -2.72 33
endloop
endfacet
facet normal -0.622 -0.782 0.054
outer loop
vertex -94.05 3.51 35
vertex -93.33 2.8 33
vertex -91.07 1.14 35
endloop
endfacet
facet normal -0.576 -0.817 -0.028
outer loop
vertex -91.07 1.14 35
vertex -93.33 2.8 33
vertex -87.37 -1.4 33
endloop
endfacet
facet normal -0.866 -0.5 0.023
outer loop
vertex -95.17 5.45 35
vertex -94.26 3.78 33
vertex -94.05 3.51 35
endloop
endfacet
facet normal -0.725 -0.688 -0.017
outer loop
vertex -94.05 3.51 35
vertex -94.26 3.78 33
vertex -93.33 2.8 33
endloop
endfacet
facet normal -0.997 0.028 -0.068
outer loop
vertex -95.56 12.36 33
vertex -95.69 7.7 33
vertex -95.78 9.37 35
endloop
endfacet
facet normal -0.995 -0.09 0.03
outer loop
vertex -95.78 9.37 35
vertex -95.69 7.7 33
vertex -95.54 6.72 35
endloop
endfacet
facet normal -0.958 -0.279 -0.065
outer loop
vertex -95.54 6.72 35
vertex -95.69 7.7 33
vertex -95.17 5.45 35
endloop
endfacet
facet normal -0.93 -0.339 -0.14
outer loop
vertex -95.17 5.45 35
vertex -95.69 7.7 33
vertex -94.26 3.78 33
endloop
endfacet
facet normal -0.953 0.302 0
outer loop
vertex -94.91 14.41 35
vertex -94.91 14.41 33
vertex -95.56 12.36 33
endloop
endfacet
facet normal -0.953 0.302 0
outer loop
vertex -94.91 14.41 35
vertex -95.56 12.36 33
vertex -95.56 12.36 35
endloop
endfacet
facet normal -0.997 0.073 0
outer loop
vertex -95.56 12.36 35
vertex -95.56 12.36 33
vertex -95.78 9.37 35
endloop
endfacet
facet normal -0.747 0.664 -0.039
outer loop
vertex -93.75 15.83 35
vertex -93.38 16.13 33
vertex -94.91 14.41 33
endloop
endfacet
facet normal -0.774 0.633 0
outer loop
vertex -93.75 15.83 35
vertex -94.91 14.41 33
vertex -94.91 14.41 35
endloop
endfacet
facet normal -0.112 0.992 0.051
outer loop
vertex -86.57 17.79 35
vertex -87.31 17.81 33
vertex -91.02 17.29 35
endloop
endfacet
facet normal -0.113 0.992 0.048
outer loop
vertex -91.02 17.29 35
vertex -87.31 17.81 33
vertex -90.47 17.45 33
endloop
endfacet
facet normal -0.413 0.91 -0.041
outer loop
vertex -91.02 17.29 35
vertex -90.47 17.45 33
vertex -93.38 16.13 33
endloop
endfacet
facet normal -0.471 0.881 0.045
outer loop
vertex -91.02 17.29 35
vertex -93.38 16.13 33
vertex -93.75 15.83 35
endloop
endfacet
facet normal 0.41 0.911 0.048
outer loop
vertex -80.74 16.01 35
vertex -83.26 17.25 33
vertex -83.87 17.42 35
endloop
endfacet
facet normal 0.136 0.99 -0.043
outer loop
vertex -83.87 17.42 35
vertex -83.26 17.25 33
vertex -86.57 17.79 35
endloop
endfacet
facet normal 0.137 0.99 -0.041
outer loop
vertex -86.57 17.79 35
vertex -83.26 17.25 33
vertex -87.31 17.81 33
endloop
endfacet
facet normal 0.879 0.472 -0.069
outer loop
vertex -79 13.47 33
vertex -80.03 15.39 33
vertex -79.31 14.34 35
endloop
endfacet
facet normal 0.858 0.512 -0.04
outer loop
vertex -79.31 14.34 35
vertex -80.03 15.39 33
vertex -79.74 15.06 35
endloop
endfacet
facet normal 0.689 0.725 0.02
outer loop
vertex -79.74 15.06 35
vertex -80.03 15.39 33
vertex -80.74 16.01 35
endloop
endfacet
facet normal 0.627 0.779 -0.019
outer loop
vertex -80.74 16.01 35
vertex -80.03 15.39 33
vertex -81.16 16.3 33
endloop
endfacet
facet normal 0.412 0.91 0.046
outer loop
vertex -80.74 16.01 35
vertex -81.16 16.3 33
vertex -83.26 17.25 33
endloop
endfacet
facet normal 1 0.028 0
outer loop
vertex -78.6 8.1 33
vertex -78.7 11.67 33
vertex -78.6 8.1 35
endloop
endfacet
facet normal 0.982 0.112 0.15
outer loop
vertex -78.6 8.1 35
vertex -78.7 11.67 33
vertex -79.31 14.34 35
endloop
endfacet
facet normal 0.983 0.164 0.081
outer loop
vertex -79.31 14.34 35
vertex -78.7 11.67 33
vertex -79 13.47 33
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -85.85 8.1 35
vertex -78.6 8.1 35
vertex -85.96 11.82 35
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex -85.96 11.82 35
vertex -78.6 8.1 35
vertex -86.29 12.49 35
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex -86.29 12.49 35
vertex -78.6 8.1 35
vertex -79.31 14.34 35
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -86.29 12.49 35
vertex -79.31 14.34 35
vertex -87.22 12.72 35
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -87.22 12.72 35
vertex -79.31 14.34 35
vertex -80.74 16.01 35
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -79.31 14.34 35
vertex -79.74 15.06 35
vertex -80.74 16.01 35
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -87.22 12.72 35
vertex -80.74 16.01 35
vertex -83.87 17.42 35
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -87.22 12.72 35
vertex -83.87 17.42 35
vertex -86.57 17.79 35
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -87.22 12.72 35
vertex -86.57 17.79 35
vertex -88.03 12.29 35
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -88.03 12.29 35
vertex -86.57 17.79 35
vertex -91.02 17.29 35
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -88.03 12.29 35
vertex -91.02 17.29 35
vertex -88.39 11.43 35
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -88.39 11.43 35
vertex -91.02 17.29 35
vertex -93.75 15.83 35
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -88.39 11.43 35
vertex -93.75 15.83 35
vertex -95.78 9.37 35
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -95.78 9.37 35
vertex -93.75 15.83 35
vertex -95.56 12.36 35
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -95.56 12.36 35
vertex -93.75 15.83 35
vertex -94.91 14.41 35
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -88.39 11.43 35
vertex -95.78 9.37 35
vertex -88.17 8.35 35
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -88.17 8.35 35
vertex -95.78 9.37 35
vertex -95.54 6.72 35
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -95.54 6.72 35
vertex -95.17 5.45 35
vertex -88.17 8.35 35
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -94.05 3.51 35
vertex -83.5 4.84 35
vertex -95.17 5.45 35
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -83.5 4.84 35
vertex -94.05 3.51 35
vertex -79.49 1.49 35
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -79.49 1.49 35
vertex -94.05 3.51 35
vertex -91.07 1.14 35
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -79.49 1.49 35
vertex -91.07 1.14 35
vertex -78.59 -0.24 35
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -78.59 -0.24 35
vertex -91.07 1.14 35
vertex -85.92 -2.72 35
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -78.59 -0.24 35
vertex -85.92 -2.72 35
vertex -78.04 -3.1 35
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -78.04 -3.1 35
vertex -85.92 -2.72 35
vertex -85.55 -3.76 35
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -78.04 -3.1 35
vertex -85.55 -3.76 35
vertex -78 -6.65 35
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -78 -6.65 35
vertex -85.55 -3.76 35
vertex -85.37 -6.24 35
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -85.37 -6.24 35
vertex -85.66 -7.6 35
vertex -78 -6.65 35
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -78 -6.65 35
vertex -85.66 -7.6 35
vertex -78.71 -9.88 35
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -85.66 -7.6 35
vertex -86.09 -8.14 35
vertex -78.71 -9.88 35
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -78.71 -9.88 35
vertex -86.09 -8.14 35
vertex -81.6 -12.44 35
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -86.09 -8.14 35
vertex -87.57 -8.26 35
vertex -86.61 -13.45 35
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -86.61 -13.45 35
vertex -87.57 -8.26 35
vertex -88.83 -13.29 35
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -88.83 -13.29 35
vertex -87.57 -8.26 35
vertex -88.07 -7.76 35
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -88.83 -13.29 35
vertex -88.07 -7.76 35
vertex -90.79 -12.79 35
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -90.79 -12.79 35
vertex -88.07 -7.76 35
vertex -92.97 -11.64 35
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -92.97 -11.64 35
vertex -88.07 -7.76 35
vertex -88.29 -2.08 35
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -92.97 -11.64 35
vertex -88.29 -2.08 35
vertex -94.13 -10.53 35
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -94.13 -10.53 35
vertex -88.29 -2.08 35
vertex -95.01 -8.77 35
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -95.01 -8.77 35
vertex -88.29 -2.08 35
vertex -95.5 -5.63 35
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -95.5 -5.63 35
vertex -88.29 -2.08 35
vertex -95.54 -2.08 35
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -86.09 -8.14 35
vertex -86.61 -13.45 35
vertex -83.93 -13.2 35
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -86.09 -8.14 35
vertex -83.93 -13.2 35
vertex -81.6 -12.44 35
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -81.6 -12.44 35
vertex -79.81 -11.28 35
vertex -78.71 -9.88 35
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -83.5 4.84 35
vertex -88.17 8.35 35
vertex -95.17 5.45 35
endloop
endfacet
facet normal 0.996 0.092 0.022
outer loop
vertex 11.7 -57.5 33
vertex 11.84 -58.29 30
vertex 11.73 -57.1 30
endloop
endfacet
facet normal 0.939 -0.343 -0.036
outer loop
vertex 11.7 -57.5 33
vertex 11.73 -57.1 30
vertex 12.24 -56.02 33
endloop
endfacet
facet normal 0.864 -0.502 0.034
outer loop
vertex 12.24 -56.02 33
vertex 11.73 -57.1 30
vertex 12.52 -55.74 30
endloop
endfacet
facet normal 0.641 -0.767 -0.012
outer loop
vertex 12.24 -56.02 33
vertex 12.52 -55.74 30
vertex 12.85 -55.51 33
endloop
endfacet
facet normal 0.427 -0.904 0.022
outer loop
vertex 12.85 -55.51 33
vertex 12.52 -55.74 30
vertex 13.6 -55.23 30
endloop
endfacet
facet normal 0.178 -0.983 -0.047
outer loop
vertex 12.85 -55.51 33
vertex 13.6 -55.23 30
vertex 14.4 -55.23 33
endloop
endfacet
facet normal -0.092 -0.995 0.025
outer loop
vertex 14.4 -55.23 33
vertex 13.6 -55.23 30
vertex 14.79 -55.34 30
endloop
endfacet
facet normal -0.35 -0.937 -0.011
outer loop
vertex 14.4 -55.23 33
vertex 14.79 -55.34 30
vertex 15.15 -55.51 33
endloop
endfacet
facet normal -0.574 -0.819 0.022
outer loop
vertex 15.15 -55.51 33
vertex 14.79 -55.34 30
vertex 15.76 -56.02 30
endloop
endfacet
facet normal -0.816 -0.575 -0.068
outer loop
vertex 15.15 -55.51 33
vertex 15.76 -56.02 30
vertex 16.27 -57.1 33
endloop
endfacet
facet normal -0.904 -0.427 0
outer loop
vertex 16.27 -57.1 33
vertex 15.76 -56.02 30
vertex 16.27 -57.1 30
endloop
endfacet
facet normal -1 -0 -0
outer loop
vertex 16.27 -57.1 33
vertex 16.27 -57.1 30
vertex 16.27 -57.9 33
endloop
endfacet
facet normal -0.983 0.178 0.047
outer loop
vertex 16.27 -57.9 33
vertex 16.27 -57.1 30
vertex 15.99 -58.65 30
endloop
endfacet
facet normal -0.864 0.502 -0.045
outer loop
vertex 16.27 -57.9 33
vertex 15.99 -58.65 30
vertex 15.48 -59.26 33
endloop
endfacet
facet normal -0.707 0.707 0.024
outer loop
vertex 15.48 -59.26 33
vertex 15.99 -58.65 30
vertex 15.15 -59.49 30
endloop
endfacet
facet normal -0.427 0.904 -0.022
outer loop
vertex 15.48 -59.26 33
vertex 15.15 -59.49 30
vertex 14.4 -59.77 33
endloop
endfacet
facet normal -0.178 0.983 0.047
outer loop
vertex 14.4 -59.77 33
vertex 15.15 -59.49 30
vertex 13.6 -59.77 30
endloop
endfacet
facet normal 0.092 0.995 -0.025
outer loop
vertex 14.4 -59.77 33
vertex 13.6 -59.77 30
vertex 13.21 -59.66 33
endloop
endfacet
facet normal 0.573 0.818 0.045
outer loop
vertex 13.21 -59.66 33
vertex 13.6 -59.77 30
vertex 12.24 -58.98 33
endloop
endfacet
facet normal 0.502 0.865 0
outer loop
vertex 12.24 -58.98 33
vertex 13.6 -59.77 30
vertex 12.24 -58.98 30
endloop
endfacet
facet normal 0.865 0.502 0
outer loop
vertex 12.24 -58.98 33
vertex 12.24 -58.98 30
vertex 11.84 -58.29 30
endloop
endfacet
facet normal 0.938 0.342 -0.046
outer loop
vertex 12.24 -58.98 33
vertex 11.84 -58.29 30
vertex 11.7 -57.5 33
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 14.4 55.23 33
vertex 14.4 55.23 30
vertex 13.6 55.23 30
endloop
endfacet
facet normal 0 1 -0
outer loop
vertex 14.4 55.23 33
vertex 13.6 55.23 30
vertex 13.6 55.23 33
endloop
endfacet
facet normal 0.502 0.865 0
outer loop
vertex 13.6 55.23 33
vertex 13.6 55.23 30
vertex 12.24 56.02 33
endloop
endfacet
facet normal 0.348 0.933 -0.088
outer loop
vertex 12.24 56.02 33
vertex 13.6 55.23 30
vertex 12.85 55.51 30
endloop
endfacet
facet normal 0.707 0.707 0.024
outer loop
vertex 12.24 56.02 33
vertex 12.85 55.51 30
vertex 12.01 56.35 30
endloop
endfacet
facet normal 0.865 0.501 -0.011
outer loop
vertex 12.24 56.02 33
vertex 12.01 56.35 30
vertex 11.84 56.71 33
endloop
endfacet
facet normal 0.937 0.35 0.011
outer loop
vertex 11.84 56.71 33
vertex 12.01 56.35 30
vertex 11.73 57.1 30
endloop
endfacet
facet normal 0.995 0.092 -0.025
outer loop
vertex 11.84 56.71 33
vertex 11.73 57.1 30
vertex 11.73 57.9 33
endloop
endfacet
facet normal 0.995 -0.092 0.025
outer loop
vertex 11.73 57.9 33
vertex 11.73 57.1 30
vertex 11.84 58.29 30
endloop
endfacet
facet normal 0.865 -0.501 -0.033
outer loop
vertex 11.73 57.9 33
vertex 11.84 58.29 30
vertex 12.24 58.98 30
endloop
endfacet
facet normal 0.904 -0.427 0
outer loop
vertex 11.73 57.9 33
vertex 12.24 58.98 30
vertex 12.24 58.98 33
endloop
endfacet
facet normal 0.574 -0.819 0
outer loop
vertex 12.24 58.98 33
vertex 12.24 58.98 30
vertex 13.21 59.66 33
endloop
endfacet
facet normal 0.574 -0.819 0
outer loop
vertex 13.21 59.66 33
vertex 12.24 58.98 30
vertex 13.21 59.66 30
endloop
endfacet
facet normal 0.174 -0.985 0
outer loop
vertex 13.21 59.66 33
vertex 13.21 59.66 30
vertex 14 59.8 30
endloop
endfacet
facet normal 0.092 -0.996 -0.022
outer loop
vertex 13.21 59.66 33
vertex 14 59.8 30
vertex 14.4 59.77 33
endloop
endfacet
facet normal -0.26 -0.965 0.025
outer loop
vertex 14.4 59.77 33
vertex 14 59.8 30
vertex 15.15 59.49 30
endloop
endfacet
facet normal -0.502 -0.864 -0.045
outer loop
vertex 14.4 59.77 33
vertex 15.15 59.49 30
vertex 15.76 58.98 33
endloop
endfacet
facet normal -0.816 -0.575 0.068
outer loop
vertex 15.76 58.98 33
vertex 15.15 59.49 30
vertex 16.27 57.9 30
endloop
endfacet
facet normal -0.939 -0.343 -0.036
outer loop
vertex 15.76 58.98 33
vertex 16.27 57.9 30
vertex 16.3 57.5 33
endloop
endfacet
facet normal -0.996 0.092 0.022
outer loop
vertex 16.3 57.5 33
vertex 16.27 57.9 30
vertex 16.16 56.71 30
endloop
endfacet
facet normal -0.965 0.26 -0.023
outer loop
vertex 16.3 57.5 33
vertex 16.16 56.71 30
vertex 15.99 56.35 33
endloop
endfacet
facet normal -0.819 0.574 0.022
outer loop
vertex 15.99 56.35 33
vertex 16.16 56.71 30
vertex 15.48 55.74 30
endloop
endfacet
facet normal -0.575 0.816 -0.068
outer loop
vertex 15.99 56.35 33
vertex 15.48 55.74 30
vertex 14.4 55.23 33
endloop
endfacet
facet normal -0.427 0.904 0
outer loop
vertex 14.4 55.23 33
vertex 15.48 55.74 30
vertex 14.4 55.23 30
endloop
endfacet
facet normal -0.984 -0.178 0
outer loop
vertex -135.73 57.1 33
vertex -136.01 58.65 30
vertex -135.73 57.1 30
endloop
endfacet
facet normal -0.904 0.427 0
outer loop
vertex -135.73 57.1 33
vertex -135.73 57.1 30
vertex -136.24 56.02 33
endloop
endfacet
facet normal -0.904 0.427 0
outer loop
vertex -136.24 56.02 33
vertex -135.73 57.1 30
vertex -136.24 56.02 30
endloop
endfacet
facet normal -0.502 0.865 0
outer loop
vertex -136.24 56.02 33
vertex -136.24 56.02 30
vertex -137.6 55.23 33
endloop
endfacet
facet normal -0.502 0.865 0
outer loop
vertex -137.6 55.23 33
vertex -136.24 56.02 30
vertex -137.6 55.23 30
endloop
endfacet
facet normal 0.092 0.996 0
outer loop
vertex -137.6 55.23 33
vertex -137.6 55.23 30
vertex -138.79 55.34 33
endloop
endfacet
facet normal 0.092 0.996 0
outer loop
vertex -138.79 55.34 33
vertex -137.6 55.23 30
vertex -138.79 55.34 30
endloop
endfacet
facet normal 0.574 0.819 0
outer loop
vertex -138.79 55.34 33
vertex -138.79 55.34 30
vertex -139.76 56.02 33
endloop
endfacet
facet normal 0.644 0.765 0.035
outer loop
vertex -139.76 56.02 33
vertex -138.79 55.34 30
vertex -139.99 56.35 30
endloop
endfacet
facet normal 0.865 0.501 -0.011
outer loop
vertex -139.76 56.02 33
vertex -139.99 56.35 30
vertex -140.16 56.71 33
endloop
endfacet
facet normal 0.937 0.35 0.011
outer loop
vertex -140.16 56.71 33
vertex -139.99 56.35 30
vertex -140.27 57.1 30
endloop
endfacet
facet normal 0.995 0.092 -0.025
outer loop
vertex -140.16 56.71 33
vertex -140.27 57.1 30
vertex -140.27 57.9 33
endloop
endfacet
facet normal 0.983 -0.178 0.047
outer loop
vertex -140.27 57.9 33
vertex -140.27 57.1 30
vertex -139.99 58.65 30
endloop
endfacet
facet normal 0.904 -0.427 -0.022
outer loop
vertex -140.27 57.9 33
vertex -139.99 58.65 30
vertex -139.76 58.98 33
endloop
endfacet
facet normal 0.767 -0.641 0.012
outer loop
vertex -139.76 58.98 33
vertex -139.99 58.65 30
vertex -139.48 59.26 30
endloop
endfacet
facet normal 0.574 -0.819 -0.023
outer loop
vertex -139.76 58.98 33
vertex -139.48 59.26 30
vertex -138.79 59.66 33
endloop
endfacet
facet normal 0.427 -0.904 0.022
outer loop
vertex -138.79 59.66 33
vertex -139.48 59.26 30
vertex -138.4 59.77 30
endloop
endfacet
facet normal -0.087 -0.995 -0.048
outer loop
vertex -138.79 59.66 33
vertex -138.4 59.77 30
vertex -136.85 59.49 33
endloop
endfacet
facet normal -0.092 -0.995 -0.045
outer loop
vertex -136.85 59.49 33
vertex -138.4 59.77 30
vertex -137.21 59.66 30
endloop
endfacet
facet normal -0.706 -0.706 0.045
outer loop
vertex -136.85 59.49 33
vertex -137.21 59.66 30
vertex -136.01 58.65 33
endloop
endfacet
facet normal -0.644 -0.765 0
outer loop
vertex -136.01 58.65 33
vertex -137.21 59.66 30
vertex -136.01 58.65 30
endloop
endfacet
facet normal -0.984 -0.178 -0
outer loop
vertex -136.01 58.65 33
vertex -136.01 58.65 30
vertex -135.73 57.1 33
endloop
endfacet
facet normal 0.174 -0.985 0
outer loop
vertex -138.79 -55.34 33
vertex -138 -55.2 30
vertex -138 -55.2 33
endloop
endfacet
facet normal -0.174 -0.985 -0
outer loop
vertex -138 -55.2 33
vertex -138 -55.2 30
vertex -137.21 -55.34 30
endloop
endfacet
facet normal -0.26 -0.965 -0.023
outer loop
vertex -138 -55.2 33
vertex -137.21 -55.34 30
vertex -136.85 -55.51 33
endloop
endfacet
facet normal -0.574 -0.819 0.022
outer loop
vertex -136.85 -55.51 33
vertex -137.21 -55.34 30
vertex -136.24 -56.02 30
endloop
endfacet
facet normal -0.641 -0.767 0
outer loop
vertex -136.85 -55.51 33
vertex -136.24 -56.02 30
vertex -136.24 -56.02 33
endloop
endfacet
facet normal -0.865 -0.502 -0
outer loop
vertex -136.24 -56.02 33
vertex -136.24 -56.02 30
vertex -135.84 -56.71 30
endloop
endfacet
facet normal -0.904 -0.427 -0.022
outer loop
vertex -136.24 -56.02 33
vertex -135.84 -56.71 30
vertex -135.73 -57.1 33
endloop
endfacet
facet normal -0.995 -0.092 0.025
outer loop
vertex -135.73 -57.1 33
vertex -135.84 -56.71 30
vertex -135.73 -57.9 30
endloop
endfacet
facet normal -0.983 0.178 -0.047
outer loop
vertex -135.73 -57.1 33
vertex -135.73 -57.9 30
vertex -136.01 -58.65 33
endloop
endfacet
facet normal -0.864 0.502 0.045
outer loop
vertex -136.01 -58.65 33
vertex -135.73 -57.9 30
vertex -136.52 -59.26 30
endloop
endfacet
facet normal -0.707 0.707 -0.024
outer loop
vertex -136.01 -58.65 33
vertex -136.52 -59.26 30
vertex -136.85 -59.49 33
endloop
endfacet
facet normal -0.427 0.904 0.022
outer loop
vertex -136.85 -59.49 33
vertex -136.52 -59.26 30
vertex -137.6 -59.77 30
endloop
endfacet
facet normal -0.35 0.937 0
outer loop
vertex -136.85 -59.49 33
vertex -137.6 -59.77 30
vertex -137.6 -59.77 33
endloop
endfacet
facet normal 0.092 0.996 0
outer loop
vertex -137.6 -59.77 33
vertex -137.6 -59.77 30
vertex -138.79 -59.66 33
endloop
endfacet
facet normal 0.092 0.996 0
outer loop
vertex -138.79 -59.66 33
vertex -137.6 -59.77 30
vertex -138.79 -59.66 30
endloop
endfacet
facet normal 0.502 0.865 0
outer loop
vertex -138.79 -59.66 33
vertex -138.79 -59.66 30
vertex -139.48 -59.26 30
endloop
endfacet
facet normal 0.643 0.764 -0.046
outer loop
vertex -138.79 -59.66 33
vertex -139.48 -59.26 30
vertex -139.99 -58.65 33
endloop
endfacet
facet normal 0.819 0.574 0.022
outer loop
vertex -139.99 -58.65 33
vertex -139.48 -59.26 30
vertex -140.16 -58.29 30
endloop
endfacet
facet normal 0.983 0.178 -0.034
outer loop
vertex -139.99 -58.65 33
vertex -140.16 -58.29 30
vertex -140.27 -57.1 33
endloop
endfacet
facet normal 0.999 -0 0.037
outer loop
vertex -140.27 -57.1 33
vertex -140.16 -58.29 30
vertex -140.16 -56.71 30
endloop
endfacet
facet normal 0.904 -0.427 -0.022
outer loop
vertex -140.27 -57.1 33
vertex -140.16 -56.71 30
vertex -139.76 -56.02 33
endloop
endfacet
facet normal 0.764 -0.643 0.046
outer loop
vertex -139.76 -56.02 33
vertex -140.16 -56.71 30
vertex -139.15 -55.51 30
endloop
endfacet
facet normal 0.574 -0.819 -0.022
outer loop
vertex -139.76 -56.02 33
vertex -139.15 -55.51 30
vertex -138.79 -55.34 33
endloop
endfacet
facet normal 0.26 -0.965 0.023
outer loop
vertex -138.79 -55.34 33
vertex -139.15 -55.51 30
vertex -138 -55.2 30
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
facet normal -0.991 -0.136 -0
outer loop
vertex 10 -57.5 33
vertex 10 -57.5 30
vertex 10.15 -58.59 30
endloop
endfacet
facet normal -0.961 -0.273 0.051
outer loop
vertex 10 -57.5 33
vertex 10.15 -58.59 30
vertex 10.6 -59.61 33
endloop
endfacet
facet normal -0.886 -0.464 -0.025
outer loop
vertex 10.6 -59.61 33
vertex 10.15 -58.59 30
vertex 10.92 -60.06 30
endloop
endfacet
facet normal -0.671 -0.74 0.039
outer loop
vertex 10.6 -59.61 33
vertex 10.92 -60.06 30
vertex 12.22 -61.08 33
endloop
endfacet
facet normal -0.562 -0.827 -0.038
outer loop
vertex 12.22 -61.08 33
vertex 10.92 -60.06 30
vertex 12.73 -61.29 30
endloop
endfacet
facet normal -0.114 -0.992 0.05
outer loop
vertex 12.22 -61.08 33
vertex 12.73 -61.29 30
vertex 14.92 -61.39 33
endloop
endfacet
facet normal -0.046 -0.999 0
outer loop
vertex 14.92 -61.39 33
vertex 12.73 -61.29 30
vertex 14.92 -61.39 30
endloop
endfacet
facet normal 0.425 -0.905 0
outer loop
vertex 14.92 -61.39 33
vertex 14.92 -61.39 30
vertex 16.41 -60.69 30
endloop
endfacet
facet normal 0.485 -0.874 0.037
outer loop
vertex 14.92 -61.39 33
vertex 16.41 -60.69 30
vertex 16.83 -60.33 33
endloop
endfacet
facet normal 0.754 -0.657 -0.027
outer loop
vertex 16.83 -60.33 33
vertex 16.41 -60.69 30
vertex 17.49 -59.45 30
endloop
endfacet
facet normal 0.839 -0.543 0.025
outer loop
vertex 16.83 -60.33 33
vertex 17.49 -59.45 30
vertex 17.73 -58.94 33
endloop
endfacet
facet normal 0.986 -0.161 -0.051
outer loop
vertex 17.73 -58.94 33
vertex 17.49 -59.45 30
vertex 17.93 -56.76 30
endloop
endfacet
facet normal 0.985 -0.164 -0.054
outer loop
vertex 17.73 -58.94 33
vertex 17.93 -56.76 30
vertex 18 -57.32 33
endloop
endfacet
facet normal 0.967 0.254 0.025
outer loop
vertex 18 -57.32 33
vertex 17.93 -56.76 30
vertex 17.58 -55.72 33
endloop
endfacet
facet normal 0.924 0.383 -0.025
outer loop
vertex 17.58 -55.72 33
vertex 17.93 -56.76 30
vertex 17.3 -55.24 30
endloop
endfacet
facet normal 0.742 0.669 0.038
outer loop
vertex 17.58 -55.72 33
vertex 17.3 -55.24 30
vertex 16.56 -54.42 30
endloop
endfacet
facet normal 0.787 0.617 -0
outer loop
vertex 17.58 -55.72 33
vertex 16.56 -54.42 30
vertex 16.56 -54.42 33
endloop
endfacet
facet normal 0.525 0.851 0
outer loop
vertex 16.56 -54.42 33
vertex 16.56 -54.42 30
vertex 15.62 -53.84 30
endloop
endfacet
facet normal 0.464 0.886 0.026
outer loop
vertex 16.56 -54.42 33
vertex 15.62 -53.84 30
vertex 15.09 -53.65 33
endloop
endfacet
facet normal 0.205 0.978 -0.026
outer loop
vertex 15.09 -53.65 33
vertex 15.62 -53.84 30
vertex 14 -53.5 30
endloop
endfacet
facet normal 0.136 0.991 -0
outer loop
vertex 15.09 -53.65 33
vertex 14 -53.5 30
vertex 14 -53.5 33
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
facet normal -0.136 0.991 0
outer loop
vertex -138 -53.5 33
vertex -138 -53.5 30
vertex -139.09 -53.65 30
endloop
endfacet
facet normal -0.136 0.991 0
outer loop
vertex -138 -53.5 33
vertex -139.09 -53.65 30
vertex -139.09 -53.65 33
endloop
endfacet
facet normal -0.527 0.85 0
outer loop
vertex -139.09 -53.65 33
vertex -139.09 -53.65 30
vertex -140.96 -54.81 33
endloop
endfacet
facet normal -0.527 0.85 0
outer loop
vertex -140.96 -54.81 33
vertex -139.09 -53.65 30
vertex -140.96 -54.81 30
endloop
endfacet
facet normal -0.895 0.445 0
outer loop
vertex -140.96 -54.81 33
vertex -140.96 -54.81 30
vertex -141.93 -56.76 33
endloop
endfacet
facet normal -0.895 0.445 0
outer loop
vertex -141.93 -56.76 33
vertex -140.96 -54.81 30
vertex -141.93 -56.76 30
endloop
endfacet
facet normal -0.996 -0.091 -0
outer loop
vertex -141.93 -56.76 33
vertex -141.93 -56.76 30
vertex -141.73 -58.94 33
endloop
endfacet
facet normal -0.996 -0.091 0
outer loop
vertex -141.73 -58.94 33
vertex -141.93 -56.76 30
vertex -141.73 -58.94 30
endloop
endfacet
facet normal -0.798 -0.602 -0
outer loop
vertex -141.73 -58.94 33
vertex -141.73 -58.94 30
vertex -140.41 -60.69 33
endloop
endfacet
facet normal -0.798 -0.602 0
outer loop
vertex -140.41 -60.69 33
vertex -141.73 -58.94 30
vertex -140.41 -60.69 30
endloop
endfacet
facet normal -0.486 -0.874 -0
outer loop
vertex -140.41 -60.69 33
vertex -140.41 -60.69 30
vertex -139.44 -61.23 30
endloop
endfacet
facet normal -0.425 -0.905 0.025
outer loop
vertex -140.41 -60.69 33
vertex -139.44 -61.23 30
vertex -138.92 -61.39 33
endloop
endfacet
facet normal -0.164 -0.986 -0.024
outer loop
vertex -138.92 -61.39 33
vertex -139.44 -61.23 30
vertex -137.82 -61.5 30
endloop
endfacet
facet normal -0.1 -0.995 0
outer loop
vertex -138.92 -61.39 33
vertex -137.82 -61.5 30
vertex -137.82 -61.5 33
endloop
endfacet
facet normal 0.254 -0.967 0
outer loop
vertex -137.82 -61.5 33
vertex -137.82 -61.5 30
vertex -136.22 -61.08 33
endloop
endfacet
facet normal 0.254 -0.967 0
outer loop
vertex -136.22 -61.08 33
vertex -137.82 -61.5 30
vertex -136.22 -61.08 30
endloop
endfacet
facet normal 0.672 -0.741 0
outer loop
vertex -136.22 -61.08 33
vertex -136.22 -61.08 30
vertex -134.6 -59.61 33
endloop
endfacet
facet normal 0.672 -0.741 0
outer loop
vertex -134.6 -59.61 33
vertex -136.22 -61.08 30
vertex -134.6 -59.61 30
endloop
endfacet
facet normal 0.962 -0.274 0
outer loop
vertex -134.6 -59.61 33
vertex -134.6 -59.61 30
vertex -134 -57.5 33
endloop
endfacet
facet normal 0.962 -0.274 0
outer loop
vertex -134 -57.5 33
vertex -134.6 -59.61 30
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
facet normal -1 -0 0
outer loop
vertex -138 53.5 33
vertex -138 -53.5 30
vertex -138 -53.5 33
endloop
endfacet
facet normal 0.979 0.205 0
outer loop
vertex -134 57.5 33
vertex -134 57.5 30
vertex -134.34 59.12 30
endloop
endfacet
facet normal 0.961 0.273 0.039
outer loop
vertex -134 57.5 33
vertex -134.34 59.12 30
vertex -134.6 59.61 33
endloop
endfacet
facet normal 0.721 0.691 -0.05
outer loop
vertex -134.6 59.61 33
vertex -134.34 59.12 30
vertex -135.74 60.8 33
endloop
endfacet
facet normal 0.768 0.64 0
outer loop
vertex -135.74 60.8 33
vertex -134.34 59.12 30
vertex -135.74 60.8 30
endloop
endfacet
facet normal 0.319 0.948 0
outer loop
vertex -135.74 60.8 33
vertex -135.74 60.8 30
vertex -137.82 61.5 33
endloop
endfacet
facet normal 0.319 0.948 0
outer loop
vertex -137.82 61.5 33
vertex -135.74 60.8 30
vertex -137.82 61.5 30
endloop
endfacet
facet normal -0.1 0.995 0
outer loop
vertex -137.82 61.5 33
vertex -137.82 61.5 30
vertex -138.92 61.39 30
endloop
endfacet
facet normal -0.1 0.995 0
outer loop
vertex -137.82 61.5 33
vertex -138.92 61.39 30
vertex -138.92 61.39 33
endloop
endfacet
facet normal -0.362 0.932 0
outer loop
vertex -138.92 61.39 33
vertex -138.92 61.39 30
vertex -139.95 60.99 33
endloop
endfacet
facet normal -0.485 0.873 -0.05
outer loop
vertex -139.95 60.99 33
vertex -138.92 61.39 30
vertex -140.83 60.33 30
endloop
endfacet
facet normal -0.657 0.754 0.027
outer loop
vertex -139.95 60.99 33
vertex -140.83 60.33 30
vertex -141.19 59.91 33
endloop
endfacet
facet normal -0.8 0.6 -0.012
outer loop
vertex -141.19 59.91 33
vertex -140.83 60.33 30
vertex -141.49 59.45 30
endloop
endfacet
facet normal -0.874 0.486 0.013
outer loop
vertex -141.19 59.91 33
vertex -141.49 59.45 30
vertex -141.73 58.94 33
endloop
endfacet
facet normal -0.985 0.164 -0.051
outer loop
vertex -141.73 58.94 33
vertex -141.49 59.45 30
vertex -142 57.32 33
endloop
endfacet
facet normal -0.973 0.233 0
outer loop
vertex -142 57.32 33
vertex -141.49 59.45 30
vertex -142 57.32 30
endloop
endfacet
facet normal -0.948 -0.319 -0
outer loop
vertex -142 57.32 33
vertex -142 57.32 30
vertex -141.3 55.24 33
endloop
endfacet
facet normal -0.948 -0.319 0
outer loop
vertex -141.3 55.24 33
vertex -142 57.32 30
vertex -141.3 55.24 30
endloop
endfacet
facet normal -0.64 -0.768 -0
outer loop
vertex -141.3 55.24 33
vertex -141.3 55.24 30
vertex -139.62 53.84 33
endloop
endfacet
facet normal -0.64 -0.768 0
outer loop
vertex -139.62 53.84 33
vertex -141.3 55.24 30
vertex -139.62 53.84 30
endloop
endfacet
facet normal -0.205 -0.979 -0
outer loop
vertex -139.62 53.84 33
vertex -139.62 53.84 30
vertex -138 53.5 33
endloop
endfacet
facet normal -0.205 -0.979 0
outer loop
vertex -138 53.5 33
vertex -139.62 53.84 30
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
facet normal 0.136 -0.991 0
outer loop
vertex 14 53.5 33
vertex 14 53.5 30
vertex 15.09 53.65 33
endloop
endfacet
facet normal 0.273 -0.961 -0.051
outer loop
vertex 15.09 53.65 33
vertex 14 53.5 30
vertex 16.11 54.1 30
endloop
endfacet
facet normal 0.526 -0.849 0.052
outer loop
vertex 15.09 53.65 33
vertex 16.11 54.1 30
vertex 16.96 54.81 33
endloop
endfacet
facet normal 0.692 -0.722 -0.025
outer loop
vertex 16.96 54.81 33
vertex 16.11 54.1 30
vertex 17.3 55.24 30
endloop
endfacet
facet normal 0.826 -0.563 0.013
outer loop
vertex 16.96 54.81 33
vertex 17.3 55.24 30
vertex 17.58 55.72 33
endloop
endfacet
facet normal 0.947 -0.319 -0.037
outer loop
vertex 17.58 55.72 33
vertex 17.3 55.24 30
vertex 18 57.32 30
endloop
endfacet
facet normal 0.967 -0.254 0
outer loop
vertex 17.58 55.72 33
vertex 18 57.32 30
vertex 18 57.32 33
endloop
endfacet
facet normal 0.995 0.1 0
outer loop
vertex 18 57.32 33
vertex 18 57.32 30
vertex 17.89 58.42 33
endloop
endfacet
facet normal 0.971 0.233 -0.05
outer loop
vertex 17.89 58.42 33
vertex 18 57.32 30
vertex 17.49 59.45 30
endloop
endfacet
facet normal 0.873 0.485 0.05
outer loop
vertex 17.89 58.42 33
vertex 17.49 59.45 30
vertex 16.83 60.33 33
endloop
endfacet
facet normal 0.706 0.706 -0.052
outer loop
vertex 16.83 60.33 33
vertex 17.49 59.45 30
vertex 15.95 60.99 30
endloop
endfacet
facet normal 0.6 0.8 -0
outer loop
vertex 16.83 60.33 33
vertex 15.95 60.99 30
vertex 15.95 60.99 33
endloop
endfacet
facet normal 0.296 0.955 0
outer loop
vertex 15.95 60.99 33
vertex 15.95 60.99 30
vertex 14.37 61.48 33
endloop
endfacet
facet normal 0.233 0.972 -0.036
outer loop
vertex 14.37 61.48 33
vertex 15.95 60.99 30
vertex 13.82 61.5 30
endloop
endfacet
facet normal -0.045 0.999 0.015
outer loop
vertex 14.37 61.48 33
vertex 13.82 61.5 30
vertex 13.27 61.43 33
endloop
endfacet
facet normal -0.254 0.967 -0.024
outer loop
vertex 13.27 61.43 33
vertex 13.82 61.5 30
vertex 12.22 61.08 30
endloop
endfacet
facet normal -0.381 0.924 0.025
outer loop
vertex 13.27 61.43 33
vertex 12.22 61.08 30
vertex 11.74 60.8 33
endloop
endfacet
facet normal -0.617 0.786 -0.025
outer loop
vertex 11.74 60.8 33
vertex 12.22 61.08 30
vertex 10.92 60.06 30
endloop
endfacet
facet normal -0.67 0.742 0
outer loop
vertex 11.74 60.8 33
vertex 10.92 60.06 30
vertex 10.92 60.06 33
endloop
endfacet
facet normal -0.851 0.525 0
outer loop
vertex 10.92 60.06 33
vertex 10.92 60.06 30
vertex 10.34 59.12 30
endloop
endfacet
facet normal -0.886 0.464 0.026
outer loop
vertex 10.92 60.06 33
vertex 10.34 59.12 30
vertex 10.15 58.59 33
endloop
endfacet
facet normal -0.978 0.205 -0.026
outer loop
vertex 10.15 58.59 33
vertex 10.34 59.12 30
vertex 10 57.5 30
endloop
endfacet
facet normal -0.991 0.136 0
outer loop
vertex 10.15 58.59 33
vertex 10 57.5 30
vertex 10 57.5 33
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -35.26 2.24 33
vertex -28.44 1.44 33
vertex -28.24 2.24 33
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -35.26 2.24 33
vertex -38.84 3.99 33
vertex -39.41 1.75 33
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -39.41 1.75 33
vertex -38.84 3.99 33
vertex -40.34 3.15 33
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -39.41 1.75 33
vertex -40.34 3.15 33
vertex -42.02 2.83 33
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -35.26 2.24 33
vertex -38.22 5.02 33
vertex -38.84 3.99 33
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -38.22 5.02 33
vertex -35.26 2.24 33
vertex -35.17 5.84 33
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -38.22 5.02 33
vertex -35.17 5.84 33
vertex -34.76 7.88 33
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -38.22 5.02 33
vertex -34.76 7.88 33
vertex -37.75 9.91 33
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -37.75 9.91 33
vertex -34.76 7.88 33
vertex -33.62 9.74 33
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex -37.75 9.91 33
vertex -33.62 9.74 33
vertex -38.21 12.96 33
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -38.21 12.96 33
vertex -33.62 9.74 33
vertex -32.44 10.72 33
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -38.21 12.96 33
vertex -32.44 10.72 33
vertex -30.31 11.75 33
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex -38.21 12.96 33
vertex -30.31 11.75 33
vertex -39.28 14.98 33
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -39.28 14.98 33
vertex -30.31 11.75 33
vertex -28.32 12.14 33
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex -39.28 14.98 33
vertex -28.32 12.14 33
vertex -42.15 16.75 33
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -42.15 16.75 33
vertex -28.32 12.14 33
vertex -25.89 12.19 33
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -25.89 12.19 33
vertex 10 57.5 33
vertex -42.15 16.75 33
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 10 57.5 33
vertex -25.89 12.19 33
vertex 14 53.5 33
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 14 53.5 33
vertex -25.89 12.19 33
vertex -22.79 11.68 33
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 14 53.5 33
vertex -22.79 11.68 33
vertex -20.22 10.15 33
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -20.22 10.15 33
vertex -19.28 8.94 33
vertex 14 53.5 33
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 14 53.5 33
vertex -19.28 8.94 33
vertex -18.56 5.94 33
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 14 53.5 33
vertex -18.56 5.94 33
vertex -18.38 -12.82 33
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 14 53.5 33
vertex -18.38 -12.82 33
vertex 14 -53.5 33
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
vertex -28.31 -13.02 33
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -28.31 -13.02 33
vertex -25.66 -12.82 33
vertex -26.45 -11.79 33
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -26.45 -11.79 33
vertex -25.66 -12.82 33
vertex -25.66 -10.64 33
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 10 -57.5 33
vertex -28.31 -13.02 33
vertex -31.9 -13 33
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 10 -57.5 33
vertex -31.9 -13 33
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
vertex -31.9 -13 33
vertex -33.83 -12.03 33
vertex -37.73 -12.82 33
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -37.73 -12.82 33
vertex -33.83 -12.03 33
vertex -34.85 -10.41 33
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -34.85 -10.41 33
vertex -35.26 -7.8 33
vertex -37.73 -12.82 33
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -37.73 -12.82 33
vertex -35.26 -7.8 33
vertex -35.04 -3 33
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -37.73 -12.82 33
vertex -35.04 -3 33
vertex -37.79 -1.72 33
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -37.79 -1.72 33
vertex -35.04 -3 33
vertex -34.39 -1.56 33
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -37.79 -1.72 33
vertex -34.39 -1.56 33
vertex -38.27 0.37 33
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -38.27 0.37 33
vertex -34.39 -1.56 33
vertex -33.38 -0.76 33
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex -38.27 0.37 33
vertex -33.38 -0.76 33
vertex -35.26 2.24 33
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -35.26 2.24 33
vertex -33.38 -0.76 33
vertex -28.44 1.44 33
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -28.24 2.24 33
vertex -28.44 1.44 33
vertex -26.24 2.58 33
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -28.24 2.24 33
vertex -26.24 2.58 33
vertex -25.9 3.75 33
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -28.24 2.24 33
vertex -25.9 3.75 33
vertex -26.16 7.26 33
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -28.24 2.24 33
vertex -26.16 7.26 33
vertex -28.19 6.48 33
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -28.19 6.48 33
vertex -26.16 7.26 33
vertex -27.88 7.62 33
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -26.16 7.26 33
vertex -26.95 7.85 33
vertex -27.88 7.62 33
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 14 53.5 33
vertex 14.4 55.23 33
vertex 13.6 55.23 33
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 14.4 55.23 33
vertex 14 53.5 33
vertex 15.09 53.65 33
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 14.4 55.23 33
vertex 15.09 53.65 33
vertex 16.96 54.81 33
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex 14.4 55.23 33
vertex 16.96 54.81 33
vertex 15.99 56.35 33
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 15.99 56.35 33
vertex 16.96 54.81 33
vertex 17.58 55.72 33
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex 15.99 56.35 33
vertex 17.58 55.72 33
vertex 16.3 57.5 33
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 16.3 57.5 33
vertex 17.58 55.72 33
vertex 18 57.32 33
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex 16.3 57.5 33
vertex 18 57.32 33
vertex 17.89 58.42 33
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 16.3 57.5 33
vertex 17.89 58.42 33
vertex 15.76 58.98 33
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex 15.76 58.98 33
vertex 17.89 58.42 33
vertex 16.83 60.33 33
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 15.76 58.98 33
vertex 16.83 60.33 33
vertex 14.4 59.77 33
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 14.4 59.77 33
vertex 16.83 60.33 33
vertex 15.95 60.99 33
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 14.4 59.77 33
vertex 15.95 60.99 33
vertex 14.37 61.48 33
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 14.4 59.77 33
vertex 14.37 61.48 33
vertex 13.21 59.66 33
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 13.21 59.66 33
vertex 14.37 61.48 33
vertex 13.27 61.43 33
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 13.21 59.66 33
vertex 13.27 61.43 33
vertex 11.74 60.8 33
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 13.21 59.66 33
vertex 11.74 60.8 33
vertex 12.24 58.98 33
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 12.24 58.98 33
vertex 11.74 60.8 33
vertex 10.92 60.06 33
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 12.24 58.98 33
vertex 10.92 60.06 33
vertex 11.73 57.9 33
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 11.73 57.9 33
vertex 10.92 60.06 33
vertex 10.15 58.59 33
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 11.73 57.9 33
vertex 10.15 58.59 33
vertex 10 57.5 33
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 11.73 57.9 33
vertex 10 57.5 33
vertex 11.84 56.71 33
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 11.84 56.71 33
vertex 10 57.5 33
vertex 12.24 56.02 33
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 12.24 56.02 33
vertex 10 57.5 33
vertex 14 53.5 33
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex 12.24 56.02 33
vertex 14 53.5 33
vertex 13.6 55.23 33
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
facet normal 0 -0 1
outer loop
vertex -135.73 57.1 33
vertex -134 57.5 33
vertex -136.01 58.65 33
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex -136.01 58.65 33
vertex -134 57.5 33
vertex -134.6 59.61 33
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -136.01 58.65 33
vertex -134.6 59.61 33
vertex -136.85 59.49 33
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -136.85 59.49 33
vertex -134.6 59.61 33
vertex -135.74 60.8 33
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -136.85 59.49 33
vertex -135.74 60.8 33
vertex -137.82 61.5 33
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -136.85 59.49 33
vertex -137.82 61.5 33
vertex -138.79 59.66 33
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -138.79 59.66 33
vertex -137.82 61.5 33
vertex -138.92 61.39 33
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -138.79 59.66 33
vertex -138.92 61.39 33
vertex -139.95 60.99 33
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -138.79 59.66 33
vertex -139.95 60.99 33
vertex -141.19 59.91 33
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -138.79 59.66 33
vertex -141.19 59.91 33
vertex -139.76 58.98 33
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -139.76 58.98 33
vertex -141.19 59.91 33
vertex -141.73 58.94 33
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -139.76 58.98 33
vertex -141.73 58.94 33
vertex -140.27 57.9 33
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -140.27 57.9 33
vertex -141.73 58.94 33
vertex -142 57.32 33
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -140.27 57.9 33
vertex -142 57.32 33
vertex -140.16 56.71 33
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -140.16 56.71 33
vertex -142 57.32 33
vertex -141.3 55.24 33
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -140.16 56.71 33
vertex -141.3 55.24 33
vertex -139.76 56.02 33
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -139.76 56.02 33
vertex -141.3 55.24 33
vertex -139.62 53.84 33
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -139.76 56.02 33
vertex -139.62 53.84 33
vertex -138.79 55.34 33
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -138.79 55.34 33
vertex -139.62 53.84 33
vertex -138 53.5 33
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -138.79 55.34 33
vertex -138 53.5 33
vertex -137.6 55.23 33
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -137.6 55.23 33
vertex -138 53.5 33
vertex -136.24 56.02 33
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -136.24 56.02 33
vertex -138 53.5 33
vertex -134 57.5 33
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -136.24 56.02 33
vertex -134 57.5 33
vertex -135.73 57.1 33
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -138 -53.5 33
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
vertex -87.31 17.81 33
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -87.31 17.81 33
vertex -98.26 17.18 33
vertex -90.47 17.45 33
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -90.47 17.45 33
vertex -98.26 17.18 33
vertex -93.38 16.13 33
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -93.38 16.13 33
vertex -98.26 17.18 33
vertex -94.91 14.41 33
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -94.91 14.41 33
vertex -98.26 17.18 33
vertex -95.56 12.36 33
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -95.56 12.36 33
vertex -98.26 17.18 33
vertex -95.69 7.7 33
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -95.69 7.7 33
vertex -98.26 17.18 33
vertex -98.26 -12.82 33
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -95.69 7.7 33
vertex -98.26 -12.82 33
vertex -95.54 -2.08 33
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -95.54 -2.08 33
vertex -98.26 -12.82 33
vertex -95.37 -7.03 33
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -95.37 -7.03 33
vertex -98.26 -12.82 33
vertex -94.66 -9.7 33
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -94.66 -9.7 33
vertex -98.26 -12.82 33
vertex -92.97 -11.64 33
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -92.97 -11.64 33
vertex -98.26 -12.82 33
vertex -90.17 -12.99 33
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -90.17 -12.99 33
vertex -98.26 -12.82 33
vertex -134 -57.5 33
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -90.17 -12.99 33
vertex -134 -57.5 33
vertex -86.61 -13.45 33
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -86.61 -13.45 33
vertex -134 -57.5 33
vertex -83.93 -13.2 33
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -83.93 -13.2 33
vertex -134 -57.5 33
vertex -75.51 -12.82 33
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -83.93 -13.2 33
vertex -75.51 -12.82 33
vertex -81.6 -12.44 33
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex -81.6 -12.44 33
vertex -75.51 -12.82 33
vertex -79.47 -10.95 33
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex -79.47 -10.95 33
vertex -75.51 -12.82 33
vertex -78.71 -9.88 33
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex -78.71 -9.88 33
vertex -75.51 -12.82 33
vertex -78.25 -8.5 33
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex -78.25 -8.5 33
vertex -75.51 -12.82 33
vertex -77.98 -4.09 33
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -77.98 -4.09 33
vertex -75.51 -12.82 33
vertex -75.51 17.18 33
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -77.98 -4.09 33
vertex -75.51 17.18 33
vertex -78.72 0.1 33
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -78.72 0.1 33
vertex -75.51 17.18 33
vertex -78.6 8.1 33
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -78.72 0.1 33
vertex -78.6 8.1 33
vertex -79.31 1.24 33
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -79.31 1.24 33
vertex -78.6 8.1 33
vertex -81.62 3.5 33
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -81.62 3.5 33
vertex -78.6 8.1 33
vertex -86.69 6.83 33
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -86.69 6.83 33
vertex -78.6 8.1 33
vertex -85.85 8.1 33
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -86.69 6.83 33
vertex -85.85 8.1 33
vertex -88.07 8.15 33
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex -88.07 8.15 33
vertex -85.85 8.1 33
vertex -85.96 11.82 33
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -88.07 8.15 33
vertex -85.96 11.82 33
vertex -88.46 10.96 33
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -88.46 10.96 33
vertex -85.96 11.82 33
vertex -88.28 11.83 33
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex -88.28 11.83 33
vertex -85.96 11.82 33
vertex -86.13 12.3 33
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -88.28 11.83 33
vertex -86.13 12.3 33
vertex -87.38 12.69 33
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -138 -53.5 33
vertex -138 -55.2 33
vertex -136.85 -55.51 33
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -138 -55.2 33
vertex -138 -53.5 33
vertex -138.79 -55.34 33
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -138.79 -55.34 33
vertex -138 -53.5 33
vertex -139.09 -53.65 33
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -138.79 -55.34 33
vertex -139.09 -53.65 33
vertex -140.96 -54.81 33
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -138.79 -55.34 33
vertex -140.96 -54.81 33
vertex -139.76 -56.02 33
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -139.76 -56.02 33
vertex -140.96 -54.81 33
vertex -141.93 -56.76 33
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -139.76 -56.02 33
vertex -141.93 -56.76 33
vertex -140.27 -57.1 33
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -140.27 -57.1 33
vertex -141.93 -56.76 33
vertex -141.73 -58.94 33
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -140.27 -57.1 33
vertex -141.73 -58.94 33
vertex -139.99 -58.65 33
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -139.99 -58.65 33
vertex -141.73 -58.94 33
vertex -140.41 -60.69 33
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -139.99 -58.65 33
vertex -140.41 -60.69 33
vertex -138.79 -59.66 33
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -138.79 -59.66 33
vertex -140.41 -60.69 33
vertex -138.92 -61.39 33
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -138.79 -59.66 33
vertex -138.92 -61.39 33
vertex -137.6 -59.77 33
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -137.6 -59.77 33
vertex -138.92 -61.39 33
vertex -137.82 -61.5 33
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -137.6 -59.77 33
vertex -137.82 -61.5 33
vertex -136.22 -61.08 33
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex -137.6 -59.77 33
vertex -136.22 -61.08 33
vertex -136.85 -59.49 33
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -136.85 -59.49 33
vertex -136.22 -61.08 33
vertex -134.6 -59.61 33
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex -136.85 -59.49 33
vertex -134.6 -59.61 33
vertex -136.01 -58.65 33
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -136.01 -58.65 33
vertex -134.6 -59.61 33
vertex -134 -57.5 33
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -136.01 -58.65 33
vertex -134 -57.5 33
vertex -135.73 -57.1 33
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex -135.73 -57.1 33
vertex -134 -57.5 33
vertex -136.24 -56.02 33
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex -136.24 -56.02 33
vertex -134 -57.5 33
vertex -136.85 -55.51 33
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex -136.85 -55.51 33
vertex -134 -57.5 33
vertex -138 -53.5 33
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 11.7 -57.5 33
vertex 10 -57.5 33
vertex 12.24 -58.98 33
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 12.24 -58.98 33
vertex 10 -57.5 33
vertex 10.6 -59.61 33
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 12.24 -58.98 33
vertex 10.6 -59.61 33
vertex 13.21 -59.66 33
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 13.21 -59.66 33
vertex 10.6 -59.61 33
vertex 12.22 -61.08 33
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 13.21 -59.66 33
vertex 12.22 -61.08 33
vertex 14.4 -59.77 33
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 14.4 -59.77 33
vertex 12.22 -61.08 33
vertex 14.92 -61.39 33
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 14.4 -59.77 33
vertex 14.92 -61.39 33
vertex 16.83 -60.33 33
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex 14.4 -59.77 33
vertex 16.83 -60.33 33
vertex 15.48 -59.26 33
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 15.48 -59.26 33
vertex 16.83 -60.33 33
vertex 17.73 -58.94 33
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 15.48 -59.26 33
vertex 17.73 -58.94 33
vertex 16.27 -57.9 33
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex 16.27 -57.9 33
vertex 17.73 -58.94 33
vertex 16.27 -57.1 33
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 16.27 -57.1 33
vertex 17.73 -58.94 33
vertex 18 -57.32 33
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex 16.27 -57.1 33
vertex 18 -57.32 33
vertex 17.58 -55.72 33
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 16.27 -57.1 33
vertex 17.58 -55.72 33
vertex 15.15 -55.51 33
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex 15.15 -55.51 33
vertex 17.58 -55.72 33
vertex 16.56 -54.42 33
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 15.15 -55.51 33
vertex 16.56 -54.42 33
vertex 14.4 -55.23 33
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 14.4 -55.23 33
vertex 16.56 -54.42 33
vertex 15.09 -53.65 33
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 14.4 -55.23 33
vertex 15.09 -53.65 33
vertex 14 -53.5 33
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 14.4 -55.23 33
vertex 14 -53.5 33
vertex 12.85 -55.51 33
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 12.85 -55.51 33
vertex 14 -53.5 33
vertex 12.24 -56.02 33
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 12.24 -56.02 33
vertex 14 -53.5 33
vertex 10 -57.5 33
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 12.24 -56.02 33
vertex 10 -57.5 33
vertex 11.7 -57.5 33
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex -87.38 12.69 33
vertex -86.13 12.3 33
vertex -86.5 12.62 33
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -88.29 -2.08 33
vertex -87.37 -1.4 33
vertex -95.54 -2.08 33
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -88.18 -7.37 33
vertex -85.55 -3.76 33
vertex -88.29 -2.08 33
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex -88.29 -2.08 33
vertex -85.55 -3.76 33
vertex -85.92 -2.72 33
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -88.18 -7.37 33
vertex -85.52 -7.22 33
vertex -85.55 -3.76 33
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -85.52 -7.22 33
vertex -88.18 -7.37 33
vertex -87.81 -8.11 33
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -85.52 -7.22 33
vertex -87.81 -8.11 33
vertex -86.54 -8.34 33
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex -88.29 -2.08 33
vertex -85.92 -2.72 33
vertex -87.37 -1.4 33
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -95.54 -2.08 33
vertex -87.37 -1.4 33
vertex -93.33 2.8 33
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -95.54 -2.08 33
vertex -93.33 2.8 33
vertex -94.26 3.78 33
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex -95.54 -2.08 33
vertex -94.26 3.78 33
vertex -95.69 7.7 33
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -134 57.5 33
vertex -87.31 17.81 33
vertex -83.26 17.25 33
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -134 57.5 33
vertex -83.26 17.25 33
vertex -75.51 17.18 33
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -83.26 17.25 33
vertex -81.16 16.3 33
vertex -75.51 17.18 33
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -81.16 16.3 33
vertex -80.03 15.39 33
vertex -75.51 17.18 33
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -75.51 17.18 33
vertex -80.03 15.39 33
vertex -79 13.47 33
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -75.51 17.18 33
vertex -79 13.47 33
vertex -78.7 11.67 33
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -78.7 11.67 33
vertex -78.6 8.1 33
vertex -75.51 17.18 33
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
vertex -47.08 17.15 33
vertex 10 57.5 33
endloop
endfacet
facet normal -0 0 1
outer loop
vertex -47.08 17.15 33
vertex -42.15 16.75 33
vertex 10 57.5 33
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -35.26 2.24 33
vertex -39.41 1.75 33
vertex -38.27 0.37 33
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
vertex -47.34 0.7 33
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex -47.34 0.7 33
vertex -44.97 -12.82 33
vertex -45 -1.77 33
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex -47.34 0.7 33
vertex -45 -1.77 33
vertex -45.31 0.05 33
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
vertex -138 -53.5 33
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 11.84 -58.29 30
vertex 10.15 -58.59 30
vertex 11.73 -57.1 30
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 11.73 -57.1 30
vertex 10.15 -58.59 30
vertex 10 -57.5 30
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 11.73 -57.1 30
vertex 10 -57.5 30
vertex 12.52 -55.74 30
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 12.52 -55.74 30
vertex 10 -57.5 30
vertex 14 -53.5 30
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 12.52 -55.74 30
vertex 14 -53.5 30
vertex 13.6 -55.23 30
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 13.6 -55.23 30
vertex 14 -53.5 30
vertex 14.79 -55.34 30
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 14.79 -55.34 30
vertex 14 -53.5 30
vertex 15.62 -53.84 30
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 10.15 -58.59 30
vertex 11.84 -58.29 30
vertex 10.92 -60.06 30
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 10.92 -60.06 30
vertex 11.84 -58.29 30
vertex 12.24 -58.98 30
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 10.92 -60.06 30
vertex 12.24 -58.98 30
vertex 13.6 -59.77 30
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 10.92 -60.06 30
vertex 13.6 -59.77 30
vertex 12.73 -61.29 30
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 12.73 -61.29 30
vertex 13.6 -59.77 30
vertex 14.92 -61.39 30
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 14.92 -61.39 30
vertex 13.6 -59.77 30
vertex 15.15 -59.49 30
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 14.92 -61.39 30
vertex 15.15 -59.49 30
vertex 16.41 -60.69 30
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 16.41 -60.69 30
vertex 15.15 -59.49 30
vertex 17.49 -59.45 30
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 17.49 -59.45 30
vertex 15.15 -59.49 30
vertex 15.99 -58.65 30
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 17.49 -59.45 30
vertex 15.99 -58.65 30
vertex 16.27 -57.1 30
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 17.49 -59.45 30
vertex 16.27 -57.1 30
vertex 17.93 -56.76 30
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 17.93 -56.76 30
vertex 16.27 -57.1 30
vertex 15.76 -56.02 30
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 17.93 -56.76 30
vertex 15.76 -56.02 30
vertex 17.3 -55.24 30
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 17.3 -55.24 30
vertex 15.76 -56.02 30
vertex 16.56 -54.42 30
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 16.56 -54.42 30
vertex 15.76 -56.02 30
vertex 15.62 -53.84 30
endloop
endfacet
facet normal -0 -0 -1
outer loop
vertex 15.62 -53.84 30
vertex 15.76 -56.02 30
vertex 14.79 -55.34 30
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 14.4 55.23 30
vertex 14 53.5 30
vertex 13.6 55.23 30
endloop
endfacet
facet normal -0 -0 -1
outer loop
vertex 13.6 55.23 30
vertex 14 53.5 30
vertex 12.85 55.51 30
endloop
endfacet
facet normal -0 -0 -1
outer loop
vertex 12.85 55.51 30
vertex 14 53.5 30
vertex 10 57.5 30
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 12.85 55.51 30
vertex 10 57.5 30
vertex 12.01 56.35 30
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 12.01 56.35 30
vertex 10 57.5 30
vertex 11.73 57.1 30
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 11.73 57.1 30
vertex 10 57.5 30
vertex 11.84 58.29 30
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 11.84 58.29 30
vertex 10 57.5 30
vertex 10.34 59.12 30
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 11.84 58.29 30
vertex 10.34 59.12 30
vertex 12.24 58.98 30
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 12.24 58.98 30
vertex 10.34 59.12 30
vertex 10.92 60.06 30
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 12.24 58.98 30
vertex 10.92 60.06 30
vertex 13.21 59.66 30
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 13.21 59.66 30
vertex 10.92 60.06 30
vertex 12.22 61.08 30
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 14.4 55.23 30
vertex 16.11 54.1 30
vertex 14 53.5 30
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 16.11 54.1 30
vertex 14.4 55.23 30
vertex 15.48 55.74 30
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 16.11 54.1 30
vertex 15.48 55.74 30
vertex 17.3 55.24 30
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 17.3 55.24 30
vertex 15.48 55.74 30
vertex 16.16 56.71 30
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 17.3 55.24 30
vertex 16.16 56.71 30
vertex 18 57.32 30
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 18 57.32 30
vertex 16.16 56.71 30
vertex 16.27 57.9 30
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 18 57.32 30
vertex 16.27 57.9 30
vertex 17.49 59.45 30
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 17.49 59.45 30
vertex 16.27 57.9 30
vertex 15.15 59.49 30
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 17.49 59.45 30
vertex 15.15 59.49 30
vertex 15.95 60.99 30
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 15.95 60.99 30
vertex 15.15 59.49 30
vertex 14 59.8 30
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 15.95 60.99 30
vertex 14 59.8 30
vertex 13.82 61.5 30
endloop
endfacet
facet normal -0 -0 -1
outer loop
vertex 13.82 61.5 30
vertex 14 59.8 30
vertex 12.22 61.08 30
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 12.22 61.08 30
vertex 14 59.8 30
vertex 13.21 59.66 30
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex -136.01 58.65 30
vertex -134 57.5 30
vertex -135.73 57.1 30
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex -135.73 57.1 30
vertex -134 57.5 30
vertex -136.24 56.02 30
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex -136.24 56.02 30
vertex -134 57.5 30
vertex -138 53.5 30
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex -136.24 56.02 30
vertex -138 53.5 30
vertex -137.6 55.23 30
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex -137.6 55.23 30
vertex -138 53.5 30
vertex -138.79 55.34 30
endloop
endfacet
facet normal -0 -0 -1
outer loop
vertex -138.79 55.34 30
vertex -138 53.5 30
vertex -139.62 53.84 30
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -134 57.5 30
vertex -136.01 58.65 30
vertex -134.34 59.12 30
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex -134.34 59.12 30
vertex -136.01 58.65 30
vertex -137.21 59.66 30
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -134.34 59.12 30
vertex -137.21 59.66 30
vertex -135.74 60.8 30
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex -135.74 60.8 30
vertex -137.21 59.66 30
vertex -137.82 61.5 30
endloop
endfacet
facet normal -0 -0 -1
outer loop
vertex -137.82 61.5 30
vertex -137.21 59.66 30
vertex -138.4 59.77 30
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex -137.82 61.5 30
vertex -138.4 59.77 30
vertex -138.92 61.39 30
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex -138.92 61.39 30
vertex -138.4 59.77 30
vertex -139.48 59.26 30
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex -138.92 61.39 30
vertex -139.48 59.26 30
vertex -140.83 60.33 30
endloop
endfacet
facet normal -0 -0 -1
outer loop
vertex -140.83 60.33 30
vertex -139.48 59.26 30
vertex -141.49 59.45 30
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex -141.49 59.45 30
vertex -139.48 59.26 30
vertex -139.99 58.65 30
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex -141.49 59.45 30
vertex -139.99 58.65 30
vertex -140.27 57.1 30
endloop
endfacet
facet normal -0 -0 -1
outer loop
vertex -141.49 59.45 30
vertex -140.27 57.1 30
vertex -142 57.32 30
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -142 57.32 30
vertex -140.27 57.1 30
vertex -139.99 56.35 30
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex -142 57.32 30
vertex -139.99 56.35 30
vertex -141.3 55.24 30
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -141.3 55.24 30
vertex -139.99 56.35 30
vertex -138.79 55.34 30
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex -141.3 55.24 30
vertex -138.79 55.34 30
vertex -139.62 53.84 30
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -138 -55.2 30
vertex -139.09 -53.65 30
vertex -138 -53.5 30
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -138 -55.2 30
vertex -138 -53.5 30
vertex -137.21 -55.34 30
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -137.21 -55.34 30
vertex -138 -53.5 30
vertex -136.24 -56.02 30
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -136.24 -56.02 30
vertex -138 -53.5 30
vertex -134 -57.5 30
endloop
endfacet
facet normal -0 -0 -1
outer loop
vertex -136.24 -56.02 30
vertex -134 -57.5 30
vertex -135.84 -56.71 30
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex -135.84 -56.71 30
vertex -134 -57.5 30
vertex -135.73 -57.9 30
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex -135.73 -57.9 30
vertex -134 -57.5 30
vertex -134.6 -59.61 30
endloop
endfacet
facet normal -0 -0 -1
outer loop
vertex -135.73 -57.9 30
vertex -134.6 -59.61 30
vertex -136.52 -59.26 30
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex -136.52 -59.26 30
vertex -134.6 -59.61 30
vertex -136.22 -61.08 30
endloop
endfacet
facet normal -0 -0 -1
outer loop
vertex -136.52 -59.26 30
vertex -136.22 -61.08 30
vertex -137.6 -59.77 30
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -139.15 -55.51 30
vertex -139.09 -53.65 30
vertex -138 -55.2 30
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex -139.09 -53.65 30
vertex -139.15 -55.51 30
vertex -140.96 -54.81 30
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex -140.96 -54.81 30
vertex -139.15 -55.51 30
vertex -140.16 -56.71 30
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex -140.96 -54.81 30
vertex -140.16 -56.71 30
vertex -141.93 -56.76 30
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -141.93 -56.76 30
vertex -140.16 -56.71 30
vertex -140.16 -58.29 30
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex -141.93 -56.76 30
vertex -140.16 -58.29 30
vertex -141.73 -58.94 30
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -141.73 -58.94 30
vertex -140.16 -58.29 30
vertex -139.48 -59.26 30
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex -141.73 -58.94 30
vertex -139.48 -59.26 30
vertex -140.41 -60.69 30
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -140.41 -60.69 30
vertex -139.48 -59.26 30
vertex -139.44 -61.23 30
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -139.44 -61.23 30
vertex -139.48 -59.26 30
vertex -138.79 -59.66 30
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -139.44 -61.23 30
vertex -138.79 -59.66 30
vertex -137.82 -61.5 30
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -137.82 -61.5 30
vertex -138.79 -59.66 30
vertex -137.6 -59.77 30
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -137.82 -61.5 30
vertex -137.6 -59.77 30
vertex -136.22 -61.08 30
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
facet normal 0.253 0.967 -0.016
outer loop
vertex 47.38 36.73 0
vertex 42.86 37.98 4
vertex 51.08 35.83 4
endloop
endfacet
facet normal 0.2 0.979 0.035
outer loop
vertex 47.38 36.73 0
vertex 51.08 35.83 4
vertex 56.71 34.82 0
endloop
endfacet
facet normal 0.154 0.988 -0.032
outer loop
vertex 56.71 34.82 0
vertex 51.08 35.83 4
vertex 60.5 34.36 4
endloop
endfacet
facet normal 0.108 0.994 0.012
outer loop
vertex 56.71 34.82 0
vertex 60.5 34.36 4
vertex 62.4 34.2 0
endloop
endfacet
facet normal 0.003 0.999 -0.039
outer loop
vertex 60.5 34.36 4
vertex 117.6 34.2 4
vertex 62.4 34.2 0
endloop
endfacet
facet normal 0.002 1 -0.028
outer loop
vertex 62.4 34.2 0
vertex 117.6 34.2 4
vertex 115.7 34.09 0
endloop
endfacet
facet normal -0.096 0.995 0.018
outer loop
vertex 115.7 34.09 0
vertex 117.6 34.2 4
vertex 123.29 34.82 0
endloop
endfacet
facet normal -0.119 0.993 -0.016
outer loop
vertex 123.29 34.82 0
vertex 117.6 34.2 4
vertex 125.17 35.11 4
endloop
endfacet
facet normal -0.189 0.982 0.018
outer loop
vertex 123.29 34.82 0
vertex 125.17 35.11 4
vertex 130.77 36.26 0
endloop
endfacet
facet normal -0.212 0.977 -0.017
outer loop
vertex 130.77 36.26 0
vertex 125.17 35.11 4
vertex 132.62 36.73 4
endloop
endfacet
facet normal -0.271 0.963 0.012
outer loop
vertex 130.77 36.26 0
vertex 132.62 36.73 4
vertex 136.28 37.81 0
endloop
endfacet
facet normal -0.279 0.96 0.004
outer loop
vertex 136.28 37.81 0
vertex 132.62 36.73 4
vertex 136.71 37.92 4
endloop
endfacet
facet normal -0.142 0.99 -0.012
outer loop
vertex 136.28 37.81 0
vertex 136.71 37.92 4
vertex 137.6 38 0
endloop
endfacet
facet normal 0.023 0.999 0.025
outer loop
vertex 137.6 38 0
vertex 136.71 37.92 4
vertex 138.48 37.88 4
endloop
endfacet
facet normal 0.244 0.97 -0.025
outer loop
vertex 137.6 38 0
vertex 138.48 37.88 4
vertex 139.31 37.57 0
endloop
endfacet
facet normal 0.454 0.891 0.025
outer loop
vertex 139.31 37.57 0
vertex 138.48 37.88 4
vertex 140.05 37.08 4
endloop
endfacet
facet normal 0.594 0.804 -0.011
outer loop
vertex 139.31 37.57 0
vertex 140.05 37.08 4
vertex 140.38 36.78 0
endloop
endfacet
facet normal 0.758 0.653 0.014
outer loop
vertex 140.38 36.78 0
vertex 140.05 37.08 4
vertex 140.92 36.07 4
endloop
endfacet
facet normal 0.883 0.469 -0.036
outer loop
vertex 140.38 36.78 0
vertex 140.92 36.07 4
vertex 141.41 34.84 0
endloop
endfacet
facet normal 0.929 0.37 0
outer loop
vertex 141.41 34.84 0
vertex 140.92 36.07 4
vertex 141.41 34.84 4
endloop
endfacet
facet normal 0.995 0.101 -0
outer loop
vertex 141.41 34.84 0
vertex 141.41 34.84 4
vertex 141.5 33.95 4
endloop
endfacet
facet normal 0.999 0.045 -0.012
outer loop
vertex 141.41 34.84 0
vertex 141.5 33.95 4
vertex 141.47 33.51 0
endloop
endfacet
facet normal 0.984 -0.18 0.012
outer loop
vertex 141.47 33.51 0
vertex 141.5 33.95 4
vertex 141.26 32.64 4
endloop
endfacet
facet normal 0.959 -0.285 -0.012
outer loop
vertex 141.47 33.51 0
vertex 141.26 32.64 4
vertex 141.09 32.23 0
endloop
endfacet
facet normal 0.872 -0.489 0.013
outer loop
vertex 141.09 32.23 0
vertex 141.26 32.64 4
vertex 140.61 31.48 4
endloop
endfacet
facet normal 0.811 -0.585 -0.012
outer loop
vertex 141.09 32.23 0
vertex 140.61 31.48 4
vertex 140.31 31.15 0
endloop
endfacet
facet normal 0.618 -0.786 0.019
outer loop
vertex 140.31 31.15 0
vertex 140.61 31.48 4
vertex 139.61 30.6 0
endloop
endfacet
facet normal 0.617 -0.787 0.019
outer loop
vertex 139.61 30.6 0
vertex 140.61 31.48 4
vertex 139.22 30.39 4
endloop
endfacet
facet normal 0.377 -0.926 -0.012
outer loop
vertex 139.61 30.6 0
vertex 139.22 30.39 4
vertex 138.38 30.1 0
endloop
endfacet
facet normal 0.221 -0.975 0.024
outer loop
vertex 138.38 30.1 0
vertex 139.22 30.39 4
vertex 137.5 30 4
endloop
endfacet
facet normal 0.113 -0.994 0
outer loop
vertex 138.38 30.1 0
vertex 137.5 30 4
vertex 137.5 30 0
endloop
endfacet
facet normal 0.113 0.994 -0
outer loop
vertex 137.5 -30 0
vertex 137.5 -30 4
vertex 138.38 -30.1 0
endloop
endfacet
facet normal 0.221 0.975 0.024
outer loop
vertex 138.38 -30.1 0
vertex 137.5 -30 4
vertex 139.22 -30.39 4
endloop
endfacet
facet normal 0.429 0.903 -0.025
outer loop
vertex 138.38 -30.1 0
vertex 139.22 -30.39 4
vertex 139.98 -30.86 0
endloop
endfacet
facet normal 0.526 0.851 0
outer loop
vertex 139.98 -30.86 0
vertex 139.22 -30.39 4
vertex 139.98 -30.86 4
endloop
endfacet
facet normal 0.777 0.63 -0
outer loop
vertex 139.98 -30.86 0
vertex 139.98 -30.86 4
vertex 141.09 -32.23 0
endloop
endfacet
facet normal 0.743 0.668 -0.023
outer loop
vertex 141.09 -32.23 0
vertex 139.98 -30.86 4
vertex 140.87 -31.85 4
endloop
endfacet
facet normal 0.94 0.34 0.019
outer loop
vertex 141.09 -32.23 0
vertex 140.87 -31.85 4
vertex 141.47 -33.51 4
endloop
endfacet
facet normal 0.942 0.336 0.018
outer loop
vertex 141.09 -32.23 0
vertex 141.47 -33.51 4
vertex 141.39 -33.07 0
endloop
endfacet
facet normal 0.998 0.068 -0.013
outer loop
vertex 141.39 -33.07 0
vertex 141.47 -33.51 4
vertex 141.48 -34.4 0
endloop
endfacet
facet normal 1 0.011 0
outer loop
vertex 141.48 -34.4 0
vertex 141.47 -33.51 4
vertex 141.48 -34.4 4
endloop
endfacet
facet normal 0.977 -0.213 0
outer loop
vertex 141.48 -34.4 0
vertex 141.48 -34.4 4
vertex 141.29 -35.27 0
endloop
endfacet
facet normal 0.948 -0.318 0.024
outer loop
vertex 141.29 -35.27 0
vertex 141.48 -34.4 4
vertex 140.92 -36.07 4
endloop
endfacet
facet normal 0.884 -0.468 -0.012
outer loop
vertex 141.29 -35.27 0
vertex 140.92 -36.07 4
vertex 140.67 -36.44 0
endloop
endfacet
facet normal 0.676 -0.736 0.026
outer loop
vertex 140.67 -36.44 0
vertex 140.92 -36.07 4
vertex 139.69 -37.34 0
endloop
endfacet
facet normal 0.718 -0.696 0
outer loop
vertex 139.69 -37.34 0
vertex 140.92 -36.07 4
vertex 139.69 -37.34 4
endloop
endfacet
facet normal 0.352 -0.936 0
outer loop
vertex 139.69 -37.34 0
vertex 139.69 -37.34 4
vertex 138.04 -37.96 0
endloop
endfacet
facet normal 0.407 -0.913 -0.027
outer loop
vertex 138.04 -37.96 0
vertex 139.69 -37.34 4
vertex 138.48 -37.88 4
endloop
endfacet
facet normal 0.075 -0.997 0.012
outer loop
vertex 138.04 -37.96 0
vertex 138.48 -37.88 4
vertex 137.15 -37.98 4
endloop
endfacet
facet normal -0.03 -0.999 -0.012
outer loop
vertex 138.04 -37.96 0
vertex 137.15 -37.98 4
vertex 136.71 -37.92 0
endloop
endfacet
facet normal -0.26 -0.965 0.014
outer loop
vertex 136.71 -37.92 0
vertex 137.15 -37.98 4
vertex 130.77 -36.26 4
endloop
endfacet
facet normal -0.248 -0.968 0.034
outer loop
vertex 136.71 -37.92 0
vertex 130.77 -36.26 4
vertex 127.05 -35.45 0
endloop
endfacet
facet normal -0.189 -0.982 -0.023
outer loop
vertex 127.05 -35.45 0
vertex 130.77 -36.26 4
vertex 123.29 -34.82 4
endloop
endfacet
facet normal -0.143 -0.99 0.022
outer loop
vertex 127.05 -35.45 0
vertex 123.29 -34.82 4
vertex 119.5 -34.36 0
endloop
endfacet
facet normal -0.108 -0.994 -0.012
outer loop
vertex 119.5 -34.36 0
vertex 123.29 -34.82 4
vertex 117.6 -34.2 4
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 137.5 30 4
vertex 137.5 -30 4
vertex 137.5 30 0
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 137.5 30 0
vertex 137.5 -30 4
vertex 137.5 -30 0
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex 138.78 -34.23 4
vertex 141.48 -34.4 4
vertex 141.47 -33.51 4
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 138.78 -34.23 4
vertex 141.47 -33.51 4
vertex 138.5 -33.16 4
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex 138.5 -33.16 4
vertex 141.47 -33.51 4
vertex 140.87 -31.85 4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 141.48 -34.4 4
vertex 138.78 -34.23 4
vertex 140.92 -36.07 4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 140.92 -36.07 4
vertex 138.78 -34.23 4
vertex 138.15 -35.13 4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 140.92 -36.07 4
vertex 138.15 -35.13 4
vertex 139.69 -37.34 4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 139.69 -37.34 4
vertex 138.15 -35.13 4
vertex 138.48 -37.88 4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 138.48 -37.88 4
vertex 138.15 -35.13 4
vertex 137.15 -37.98 4
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 137.15 -37.98 4
vertex 138.15 -35.13 4
vertex 130.77 -36.26 4
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 130.77 -36.26 4
vertex 138.15 -35.13 4
vertex 136.66 -35 4
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 130.77 -36.26 4
vertex 136.66 -35 4
vertex 136.28 -34.44 4
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 130.77 -36.26 4
vertex 136.28 -34.44 4
vertex 136.22 -33.77 4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 130.77 -36.26 4
vertex 136.22 -33.77 4
vertex 137.5 -30 4
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 137.5 -30 4
vertex 136.22 -33.77 4
vertex 136.85 -32.87 4
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 137.5 -30 4
vertex 136.85 -32.87 4
vertex 137.94 -32.78 4
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 137.94 -32.78 4
vertex 139.98 -30.86 4
vertex 139.22 -30.39 4
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 139.98 -30.86 4
vertex 137.94 -32.78 4
vertex 140.87 -31.85 4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 140.87 -31.85 4
vertex 137.94 -32.78 4
vertex 138.5 -33.16 4
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex 43.72 -34.44 4
vertex 45.54 -37.25 4
vertex 43.78 -33.77 4
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 43.78 -33.77 4
vertex 45.54 -37.25 4
vertex 51.08 -35.83 4
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex 43.78 -33.77 4
vertex 51.08 -35.83 4
vertex 43.15 -32.87 4
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex 43.15 -32.87 4
vertex 51.08 -35.83 4
vertex 41.05 -23.55 4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 43.15 -32.87 4
vertex 41.05 -23.55 4
vertex 39.77 -29.12 4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 45.54 -37.25 4
vertex 43.72 -34.44 4
vertex 43.15 -35.13 4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 45.54 -37.25 4
vertex 43.15 -35.13 4
vertex 42.42 -38 4
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 42.42 -38 4
vertex 43.15 -35.13 4
vertex 42.27 -35.28 4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 42.42 -38 4
vertex 42.27 -35.28 4
vertex 41.14 -37.76 4
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 41.14 -37.76 4
vertex 42.27 -35.28 4
vertex 40.35 -37.38 4
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 40.35 -37.38 4
vertex 42.27 -35.28 4
vertex 39.12 -36.15 4
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 39.12 -36.15 4
vertex 42.27 -35.28 4
vertex 41.28 -34.44 4
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 39.12 -36.15 4
vertex 41.28 -34.44 4
vertex 38.52 -33.64 4
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex 38.52 -33.64 4
vertex 41.28 -34.44 4
vertex 41.22 -33.77 4
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 38.52 -33.64 4
vertex 41.22 -33.77 4
vertex 41.5 -33.16 4
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 38.52 -33.64 4
vertex 41.5 -33.16 4
vertex 39.77 -29.12 4
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 39.77 -29.12 4
vertex 41.5 -33.16 4
vertex 42.27 -32.72 4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 39.77 -29.12 4
vertex 42.27 -32.72 4
vertex 43.15 -32.87 4
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 138.78 33.77 4
vertex 141.5 33.95 4
vertex 138.63 34.65 4
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex 138.63 34.65 4
vertex 141.5 33.95 4
vertex 141.41 34.84 4
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 138.63 34.65 4
vertex 141.41 34.84 4
vertex 140.92 36.07 4
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 138.63 34.65 4
vertex 140.92 36.07 4
vertex 138.15 35.13 4
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 138.15 35.13 4
vertex 140.92 36.07 4
vertex 140.05 37.08 4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 141.5 33.95 4
vertex 138.78 33.77 4
vertex 141.26 32.64 4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 141.26 32.64 4
vertex 138.78 33.77 4
vertex 138.34 33 4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 141.26 32.64 4
vertex 138.34 33 4
vertex 140.61 31.48 4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 140.61 31.48 4
vertex 138.34 33 4
vertex 137.5 32.7 4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 140.61 31.48 4
vertex 137.5 32.7 4
vertex 139.22 30.39 4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 139.22 30.39 4
vertex 137.5 32.7 4
vertex 137.5 30 4
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 137.5 30 4
vertex 137.5 32.7 4
vertex 136.5 33.16 4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 137.5 30 4
vertex 136.5 33.16 4
vertex 132.62 36.73 4
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex 132.62 36.73 4
vertex 136.5 33.16 4
vertex 136.22 33.77 4
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 132.62 36.73 4
vertex 136.22 33.77 4
vertex 136.66 35 4
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 132.62 36.73 4
vertex 136.66 35 4
vertex 136.71 37.92 4
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 136.71 37.92 4
vertex 136.66 35 4
vertex 137.27 35.28 4
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 136.71 37.92 4
vertex 137.27 35.28 4
vertex 138.48 37.88 4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 138.48 37.88 4
vertex 137.27 35.28 4
vertex 138.15 35.13 4
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 138.48 37.88 4
vertex 138.15 35.13 4
vertex 140.05 37.08 4
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 43.78 34.23 4
vertex 51.08 35.83 4
vertex 42.86 37.98 4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 43.78 34.23 4
vertex 42.86 37.98 4
vertex 43.5 34.84 4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 43.5 34.84 4
vertex 42.86 37.98 4
vertex 42.94 35.22 4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 42.94 35.22 4
vertex 42.86 37.98 4
vertex 42.27 35.28 4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 51.08 35.83 4
vertex 43.78 34.23 4
vertex 43.15 32.87 4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 51.08 35.83 4
vertex 43.15 32.87 4
vertex 40.24 27.27 4
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 40.24 27.27 4
vertex 43.15 32.87 4
vertex 42.27 32.72 4
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 40.24 27.27 4
vertex 42.27 32.72 4
vertex 38.5 34.07 4
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex 38.5 34.07 4
vertex 42.27 32.72 4
vertex 41.37 33.35 4
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex 38.5 34.07 4
vertex 41.37 33.35 4
vertex 41.2 34 4
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 38.5 34.07 4
vertex 41.2 34 4
vertex 41.5 34.84 4
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 38.5 34.07 4
vertex 41.5 34.84 4
vertex 38.74 35.36 4
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex 38.74 35.36 4
vertex 41.5 34.84 4
vertex 40 37.12 4
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 40 37.12 4
vertex 41.5 34.84 4
vertex 42.27 35.28 4
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex 40 37.12 4
vertex 42.27 35.28 4
vertex 41.14 37.76 4
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 41.14 37.76 4
vertex 42.27 35.28 4
vertex 42.86 37.98 4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 51.08 35.83 4
vertex 40.24 27.27 4
vertex 41.68 19.79 4
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 51.08 35.83 4
vertex 41.68 19.79 4
vertex 60.5 34.36 4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 60.5 34.36 4
vertex 41.68 19.79 4
vertex 42.48 10.29 4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 60.5 34.36 4
vertex 42.48 10.29 4
vertex 117.6 -34.2 4
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 60.5 34.36 4
vertex 117.6 -34.2 4
vertex 117.6 34.2 4
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 117.6 34.2 4
vertex 117.6 -34.2 4
vertex 137.5 -30 4
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 117.6 34.2 4
vertex 137.5 -30 4
vertex 137.5 30 4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 42.48 10.29 4
vertex 42.48 -10.29 4
vertex 117.6 -34.2 4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 117.6 -34.2 4
vertex 42.48 -10.29 4
vertex 66.21 -34.02 4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 42.48 -10.29 4
vertex 41.93 -17.9 4
vertex 66.21 -34.02 4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 66.21 -34.02 4
vertex 41.93 -17.9 4
vertex 58.6 -34.57 4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 58.6 -34.57 4
vertex 41.93 -17.9 4
vertex 41.05 -23.55 4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 58.6 -34.57 4
vertex 41.05 -23.55 4
vertex 51.08 -35.83 4
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 117.6 -34.2 4
vertex 123.29 -34.82 4
vertex 137.5 -30 4
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 123.29 -34.82 4
vertex 130.77 -36.26 4
vertex 137.5 -30 4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 139.22 -30.39 4
vertex 137.5 -30 4
vertex 137.94 -32.78 4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 132.62 36.73 4
vertex 125.17 35.11 4
vertex 137.5 30 4
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 125.17 35.11 4
vertex 117.6 34.2 4
vertex 137.5 30 4
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 137.5 -30 0
vertex 119.5 -34.36 0
vertex 137.5 30 0
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 137.5 30 0
vertex 119.5 -34.36 0
vertex 115.7 34.09 0
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 137.5 -30 0
vertex 137.5 -32.7 0
vertex 136.85 -32.87 0
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 137.5 -30 0
vertex 138.38 -30.1 0
vertex 137.5 -32.7 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 137.5 -32.7 0
vertex 138.38 -30.1 0
vertex 139.98 -30.86 0
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 137.5 -32.7 0
vertex 139.98 -30.86 0
vertex 138.34 -33 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 138.34 -33 0
vertex 139.98 -30.86 0
vertex 141.09 -32.23 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 138.34 -33 0
vertex 141.09 -32.23 0
vertex 141.39 -33.07 0
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 138.34 -33 0
vertex 141.39 -33.07 0
vertex 138.8 -34 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 138.8 -34 0
vertex 141.39 -33.07 0
vertex 141.48 -34.4 0
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 138.8 -34 0
vertex 141.48 -34.4 0
vertex 141.29 -35.27 0
endloop
endfacet
facet normal -0 -0 -1
outer loop
vertex 138.8 -34 0
vertex 141.29 -35.27 0
vertex 138.34 -35 0
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 138.34 -35 0
vertex 141.29 -35.27 0
vertex 140.67 -36.44 0
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 138.34 -35 0
vertex 140.67 -36.44 0
vertex 139.69 -37.34 0
endloop
endfacet
facet normal -0 -0 -1
outer loop
vertex 138.34 -35 0
vertex 139.69 -37.34 0
vertex 137.73 -35.28 0
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 137.73 -35.28 0
vertex 139.69 -37.34 0
vertex 138.04 -37.96 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 138.04 -37.96 0
vertex 136.71 -37.92 0
vertex 137.73 -35.28 0
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 137.73 -35.28 0
vertex 136.71 -37.92 0
vertex 136.85 -35.13 0
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 136.85 -35.13 0
vertex 136.71 -37.92 0
vertex 136.28 -34.44 0
endloop
endfacet
facet normal -0 -0 -1
outer loop
vertex 136.28 -34.44 0
vertex 136.71 -37.92 0
vertex 127.05 -35.45 0
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 136.28 -34.44 0
vertex 127.05 -35.45 0
vertex 136.37 -33.35 0
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 136.37 -33.35 0
vertex 127.05 -35.45 0
vertex 137.5 -30 0
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 136.37 -33.35 0
vertex 137.5 -30 0
vertex 136.85 -32.87 0
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 137.5 -30 0
vertex 127.05 -35.45 0
vertex 119.5 -34.36 0
endloop
endfacet
facet normal -0 -0 -1
outer loop
vertex 115.7 34.09 0
vertex 119.5 -34.36 0
vertex 62.4 34.2 0
endloop
endfacet
facet normal -0 -0 -1
outer loop
vertex 62.4 34.2 0
vertex 119.5 -34.36 0
vertex 42.41 12.2 0
endloop
endfacet
facet normal -0 -0 -1
outer loop
vertex 42.41 12.2 0
vertex 119.5 -34.36 0
vertex 42.48 -10.29 0
endloop
endfacet
facet normal -0 -0 -1
outer loop
vertex 42.48 -10.29 0
vertex 119.5 -34.36 0
vertex 64.3 -34.09 0
endloop
endfacet
facet normal -0 -0 -1
outer loop
vertex 42.48 -10.29 0
vertex 64.3 -34.09 0
vertex 41.68 -19.79 0
endloop
endfacet
facet normal -0 -0 -1
outer loop
vertex 41.68 -19.79 0
vertex 64.3 -34.09 0
vertex 40.67 -25.42 0
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 40.67 -25.42 0
vertex 64.3 -34.09 0
vertex 54.83 -35.11 0
endloop
endfacet
facet normal -0 -0 -1
outer loop
vertex 40.67 -25.42 0
vertex 54.83 -35.11 0
vertex 43.15 -32.87 0
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 43.15 -32.87 0
vertex 54.83 -35.11 0
vertex 49.22 -36.26 0
endloop
endfacet
facet normal -0 -0 -1
outer loop
vertex 43.15 -32.87 0
vertex 49.22 -36.26 0
vertex 43.78 -34.23 0
endloop
endfacet
facet normal -0 -0 -1
outer loop
vertex 43.78 -34.23 0
vertex 49.22 -36.26 0
vertex 43.5 -34.84 0
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 43.5 -34.84 0
vertex 49.22 -36.26 0
vertex 43.3 -37.92 0
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 43.5 -34.84 0
vertex 43.3 -37.92 0
vertex 42.73 -35.28 0
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 42.73 -35.28 0
vertex 43.3 -37.92 0
vertex 41.99 -37.97 0
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 42.73 -35.28 0
vertex 41.99 -37.97 0
vertex 40.74 -37.59 0
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 42.73 -35.28 0
vertex 40.74 -37.59 0
vertex 41.85 -35.13 0
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 41.85 -35.13 0
vertex 40.74 -37.59 0
vertex 40 -37.12 0
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 41.85 -35.13 0
vertex 40 -37.12 0
vertex 38.91 -35.76 0
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 41.85 -35.13 0
vertex 38.91 -35.76 0
vertex 41.37 -34.65 0
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 41.37 -34.65 0
vertex 38.91 -35.76 0
vertex 38.5 -34.07 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 41.37 -34.65 0
vertex 38.5 -34.07 0
vertex 41.37 -33.35 0
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 41.37 -33.35 0
vertex 38.5 -34.07 0
vertex 42.27 -32.72 0
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 42.27 -32.72 0
vertex 38.5 -34.07 0
vertex 39.25 -30.96 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 42.27 -32.72 0
vertex 39.25 -30.96 0
vertex 43.15 -32.87 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 43.15 -32.87 0
vertex 39.25 -30.96 0
vertex 40.67 -25.42 0
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 62.4 34.2 0
vertex 42.41 12.2 0
vertex 41.39 21.67 0
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 62.4 34.2 0
vertex 41.39 21.67 0
vertex 56.71 34.82 0
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 56.71 34.82 0
vertex 41.39 21.67 0
vertex 39.77 29.12 0
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 56.71 34.82 0
vertex 39.77 29.12 0
vertex 47.38 36.73 0
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 47.38 36.73 0
vertex 39.77 29.12 0
vertex 43.15 32.87 0
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 47.38 36.73 0
vertex 43.15 32.87 0
vertex 43.63 33.35 0
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 43.15 32.87 0
vertex 39.77 29.12 0
vertex 42.5 32.7 0
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 42.5 32.7 0
vertex 39.77 29.12 0
vertex 41.85 32.87 0
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 41.85 32.87 0
vertex 39.77 29.12 0
vertex 38.58 33.2 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 41.85 32.87 0
vertex 38.58 33.2 0
vertex 41.22 33.77 0
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 41.22 33.77 0
vertex 38.58 33.2 0
vertex 38.61 34.94 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 41.22 33.77 0
vertex 38.61 34.94 0
vertex 41.28 34.44 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 41.28 34.44 0
vertex 38.61 34.94 0
vertex 38.91 35.76 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 41.28 34.44 0
vertex 38.91 35.76 0
vertex 40 37.12 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 41.28 34.44 0
vertex 40 37.12 0
vertex 42.27 35.28 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 42.27 35.28 0
vertex 40 37.12 0
vertex 41.14 37.76 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 42.27 35.28 0
vertex 41.14 37.76 0
vertex 42.86 37.98 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 42.27 35.28 0
vertex 42.86 37.98 0
vertex 42.94 35.22 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 42.94 35.22 0
vertex 42.86 37.98 0
vertex 47.38 36.73 0
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 42.94 35.22 0
vertex 47.38 36.73 0
vertex 43.5 34.84 0
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 43.5 34.84 0
vertex 47.38 36.73 0
vertex 43.78 34.23 0
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 43.78 34.23 0
vertex 47.38 36.73 0
vertex 43.63 33.35 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 137.5 30 0
vertex 115.7 34.09 0
vertex 123.29 34.82 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 137.5 30 0
vertex 123.29 34.82 0
vertex 130.77 36.26 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 137.5 30 0
vertex 130.77 36.26 0
vertex 136.66 33 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 130.77 36.26 0
vertex 136.22 33.77 0
vertex 136.66 33 0
endloop
endfacet
facet normal -0 -0 -1
outer loop
vertex 136.28 37.81 0
vertex 136.5 34.84 0
vertex 130.77 36.26 0
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 130.77 36.26 0
vertex 136.5 34.84 0
vertex 136.22 33.77 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 136.5 34.84 0
vertex 136.28 37.81 0
vertex 137.5 35.3 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 137.5 35.3 0
vertex 136.28 37.81 0
vertex 137.6 38 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 137.5 35.3 0
vertex 137.6 38 0
vertex 139.31 37.57 0
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 137.5 35.3 0
vertex 139.31 37.57 0
vertex 138.15 35.13 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 138.15 35.13 0
vertex 139.31 37.57 0
vertex 140.38 36.78 0
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 138.15 35.13 0
vertex 140.38 36.78 0
vertex 138.63 34.65 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 138.63 34.65 0
vertex 140.38 36.78 0
vertex 141.41 34.84 0
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 138.63 34.65 0
vertex 141.41 34.84 0
vertex 138.8 34 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 138.8 34 0
vertex 141.41 34.84 0
vertex 141.47 33.51 0
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 138.8 34 0
vertex 141.47 33.51 0
vertex 138.63 33.35 0
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 138.63 33.35 0
vertex 141.47 33.51 0
vertex 141.09 32.23 0
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 138.63 33.35 0
vertex 141.09 32.23 0
vertex 140.31 31.15 0
endloop
endfacet
facet normal -0 -0 -1
outer loop
vertex 138.63 33.35 0
vertex 140.31 31.15 0
vertex 137.5 32.7 0
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 137.5 32.7 0
vertex 140.31 31.15 0
vertex 139.61 30.6 0
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 137.5 32.7 0
vertex 139.61 30.6 0
vertex 138.38 30.1 0
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 137.5 32.7 0
vertex 138.38 30.1 0
vertex 137.5 30 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 137.5 30 0
vertex 136.66 33 0
vertex 137.5 32.7 0
endloop
endfacet
facet normal 0.082 -0.996 -0.029
outer loop
vertex 137.5 -32.7 0
vertex 137.94 -32.78 4
vertex 136.85 -32.87 4
endloop
endfacet
facet normal 0.253 -0.967 0
outer loop
vertex 137.5 -32.7 0
vertex 136.85 -32.87 4
vertex 136.85 -32.87 0
endloop
endfacet
facet normal 0.707 -0.707 0
outer loop
vertex 136.85 -32.87 0
vertex 136.85 -32.87 4
vertex 136.37 -33.35 0
endloop
endfacet
facet normal 0.819 -0.573 -0.029
outer loop
vertex 136.37 -33.35 0
vertex 136.85 -32.87 4
vertex 136.22 -33.77 4
endloop
endfacet
facet normal 0.996 -0.082 0.029
outer loop
vertex 136.37 -33.35 0
vertex 136.22 -33.77 4
vertex 136.28 -34.44 0
endloop
endfacet
facet normal 0.996 0.089 0
outer loop
vertex 136.28 -34.44 0
vertex 136.22 -33.77 4
vertex 136.28 -34.44 4
endloop
endfacet
facet normal 0.827 0.562 -0
outer loop
vertex 136.28 -34.44 0
vertex 136.28 -34.44 4
vertex 136.66 -35 4
endloop
endfacet
facet normal 0.771 0.637 0.016
outer loop
vertex 136.28 -34.44 0
vertex 136.66 -35 4
vertex 136.85 -35.13 0
endloop
endfacet
facet normal 0.168 0.985 -0.024
outer loop
vertex 136.85 -35.13 0
vertex 136.66 -35 4
vertex 137.73 -35.28 0
endloop
endfacet
facet normal 0.087 0.995 -0.046
outer loop
vertex 137.73 -35.28 0
vertex 136.66 -35 4
vertex 138.15 -35.13 4
endloop
endfacet
facet normal -0.417 0.909 0.01
outer loop
vertex 137.73 -35.28 0
vertex 138.15 -35.13 4
vertex 138.34 -35 0
endloop
endfacet
facet normal -0.819 0.573 -0.02
outer loop
vertex 138.34 -35 0
vertex 138.15 -35.13 4
vertex 138.78 -34.23 4
endloop
endfacet
facet normal -0.908 0.418 0.019
outer loop
vertex 138.34 -35 0
vertex 138.78 -34.23 4
vertex 138.8 -34 0
endloop
endfacet
facet normal -0.967 -0.253 -0.019
outer loop
vertex 138.8 -34 0
vertex 138.78 -34.23 4
vertex 138.5 -33.16 4
endloop
endfacet
facet normal -0.908 -0.418 0.02
outer loop
vertex 138.8 -34 0
vertex 138.5 -33.16 4
vertex 138.34 -33 0
endloop
endfacet
facet normal -0.561 -0.827 -0.011
outer loop
vertex 138.34 -33 0
vertex 138.5 -33.16 4
vertex 137.94 -32.78 4
endloop
endfacet
facet normal -0.336 -0.942 0.018
outer loop
vertex 138.34 -33 0
vertex 137.94 -32.78 4
vertex 137.5 -32.7 0
endloop
endfacet
facet normal -0.168 -0.986 0
outer loop
vertex 42.27 -32.72 0
vertex 43.15 -32.87 4
vertex 42.27 -32.72 4
endloop
endfacet
facet normal 0.496 -0.868 0
outer loop
vertex 42.27 -32.72 0
vertex 42.27 -32.72 4
vertex 41.5 -33.16 4
endloop
endfacet
facet normal 0.573 -0.819 0.02
outer loop
vertex 42.27 -32.72 0
vertex 41.5 -33.16 4
vertex 41.37 -33.35 0
endloop
endfacet
facet normal 0.909 -0.417 -0.01
outer loop
vertex 41.37 -33.35 0
vertex 41.5 -33.16 4
vertex 41.22 -33.77 4
endloop
endfacet
facet normal 0.999 0 0.037
outer loop
vertex 41.37 -33.35 0
vertex 41.22 -33.77 4
vertex 41.37 -34.65 0
endloop
endfacet
facet normal 0.996 0.089 0.018
outer loop
vertex 41.37 -34.65 0
vertex 41.22 -33.77 4
vertex 41.28 -34.44 4
endloop
endfacet
facet normal 0.707 0.707 -0.021
outer loop
vertex 41.37 -34.65 0
vertex 41.28 -34.44 4
vertex 41.85 -35.13 0
endloop
endfacet
facet normal 0.646 0.762 -0.039
outer loop
vertex 41.85 -35.13 0
vertex 41.28 -34.44 4
vertex 42.27 -35.28 4
endloop
endfacet
facet normal 0.168 0.986 0.019
outer loop
vertex 41.85 -35.13 0
vertex 42.27 -35.28 4
vertex 42.73 -35.28 0
endloop
endfacet
facet normal -0.168 0.986 -0.019
outer loop
vertex 42.73 -35.28 0
vertex 42.27 -35.28 4
vertex 43.15 -35.13 4
endloop
endfacet
facet normal -0.496 0.868 0.02
outer loop
vertex 42.73 -35.28 0
vertex 43.15 -35.13 4
vertex 43.5 -34.84 0
endloop
endfacet
facet normal -0.771 0.637 -0.021
outer loop
vertex 43.5 -34.84 0
vertex 43.15 -35.13 4
vertex 43.72 -34.44 4
endloop
endfacet
facet normal -0.909 0.417 0.008
outer loop
vertex 43.5 -34.84 0
vertex 43.72 -34.44 4
vertex 43.78 -34.23 0
endloop
endfacet
facet normal -0.996 0.089 -0.01
outer loop
vertex 43.78 -34.23 0
vertex 43.72 -34.44 4
vertex 43.78 -33.77 4
endloop
endfacet
facet normal -0.906 -0.42 0.048
outer loop
vertex 43.78 -34.23 0
vertex 43.78 -33.77 4
vertex 43.15 -32.87 0
endloop
endfacet
facet normal -0.819 -0.573 0
outer loop
vertex 43.15 -32.87 0
vertex 43.78 -33.77 4
vertex 43.15 -32.87 4
endloop
endfacet
facet normal -0.168 -0.986 0
outer loop
vertex 43.15 -32.87 0
vertex 43.15 -32.87 4
vertex 42.27 -32.72 0
endloop
endfacet
facet normal -0.336 0.942 0
outer loop
vertex 137.5 32.7 0
vertex 137.5 32.7 4
vertex 138.34 33 4
endloop
endfacet
facet normal -0.498 0.866 0.04
outer loop
vertex 137.5 32.7 0
vertex 138.34 33 4
vertex 138.63 33.35 0
endloop
endfacet
facet normal -0.868 0.496 -0.02
outer loop
vertex 138.63 33.35 0
vertex 138.34 33 4
vertex 138.78 33.77 4
endloop
endfacet
facet normal -0.967 0.253 0.01
outer loop
vertex 138.63 33.35 0
vertex 138.78 33.77 4
vertex 138.8 34 0
endloop
endfacet
facet normal -0.986 -0.168 -0.015
outer loop
vertex 138.8 34 0
vertex 138.78 33.77 4
vertex 138.63 34.65 4
endloop
endfacet
facet normal -0.967 -0.253 -0
outer loop
vertex 138.8 34 0
vertex 138.63 34.65 4
vertex 138.63 34.65 0
endloop
endfacet
facet normal -0.707 -0.707 0
outer loop
vertex 138.63 34.65 0
vertex 138.63 34.65 4
vertex 138.15 35.13 0
endloop
endfacet
facet normal -0.707 -0.707 0
outer loop
vertex 138.15 35.13 0
vertex 138.63 34.65 4
vertex 138.15 35.13 4
endloop
endfacet
facet normal -0.253 -0.967 0
outer loop
vertex 138.15 35.13 0
vertex 138.15 35.13 4
vertex 137.5 35.3 0
endloop
endfacet
facet normal -0.168 -0.986 -0.015
outer loop
vertex 137.5 35.3 0
vertex 138.15 35.13 4
vertex 137.27 35.28 4
endloop
endfacet
facet normal 0.418 -0.908 0.019
outer loop
vertex 137.5 35.3 0
vertex 137.27 35.28 4
vertex 136.5 34.84 0
endloop
endfacet
facet normal 0.417 -0.909 0.02
outer loop
vertex 136.5 34.84 0
vertex 137.27 35.28 4
vertex 136.66 35 4
endloop
endfacet
facet normal 0.967 -0.253 -0.029
outer loop
vertex 136.5 34.84 0
vertex 136.66 35 4
vertex 136.22 33.77 0
endloop
endfacet
facet normal 0.942 -0.337 0
outer loop
vertex 136.22 33.77 0
vertex 136.66 35 4
vertex 136.22 33.77 4
endloop
endfacet
facet normal 0.909 0.417 -0
outer loop
vertex 136.22 33.77 0
vertex 136.22 33.77 4
vertex 136.5 33.16 4
endloop
endfacet
facet normal 0.868 0.496 0.015
outer loop
vertex 136.22 33.77 0
vertex 136.5 33.16 4
vertex 136.66 33 0
endloop
endfacet
facet normal 0.418 0.908 -0.02
outer loop
vertex 136.66 33 0
vertex 136.5 33.16 4
vertex 137.5 32.7 4
endloop
endfacet
facet normal 0.336 0.942 0
outer loop
vertex 136.66 33 0
vertex 137.5 32.7 4
vertex 137.5 32.7 0
endloop
endfacet
facet normal -0.909 -0.417 0
outer loop
vertex 43.78 34.23 0
vertex 43.78 34.23 4
vertex 43.5 34.84 0
endloop
endfacet
facet normal -0.909 -0.417 0
outer loop
vertex 43.5 34.84 0
vertex 43.78 34.23 4
vertex 43.5 34.84 4
endloop
endfacet
facet normal -0.562 -0.827 0
outer loop
vertex 43.5 34.84 0
vertex 43.5 34.84 4
vertex 42.94 35.22 0
endloop
endfacet
facet normal -0.562 -0.827 0
outer loop
vertex 42.94 35.22 0
vertex 43.5 34.84 4
vertex 42.94 35.22 4
endloop
endfacet
facet normal -0.089 -0.996 0
outer loop
vertex 42.94 35.22 0
vertex 42.94 35.22 4
vertex 42.27 35.28 0
endloop
endfacet
facet normal -0.089 -0.996 0
outer loop
vertex 42.27 35.28 0
vertex 42.94 35.22 4
vertex 42.27 35.28 4
endloop
endfacet
facet normal 0.647 -0.763 0
outer loop
vertex 42.27 35.28 0
vertex 42.27 35.28 4
vertex 41.28 34.44 0
endloop
endfacet
facet normal 0.495 -0.867 0.059
outer loop
vertex 41.28 34.44 0
vertex 42.27 35.28 4
vertex 41.5 34.84 4
endloop
endfacet
facet normal 0.942 -0.336 -0.018
outer loop
vertex 41.28 34.44 0
vertex 41.5 34.84 4
vertex 41.2 34 4
endloop
endfacet
facet normal 0.996 -0.089 0.01
outer loop
vertex 41.28 34.44 0
vertex 41.2 34 4
vertex 41.22 33.77 0
endloop
endfacet
facet normal 0.967 0.253 -0.01
outer loop
vertex 41.22 33.77 0
vertex 41.2 34 4
vertex 41.37 33.35 4
endloop
endfacet
facet normal 0.819 0.573 0.029
outer loop
vertex 41.22 33.77 0
vertex 41.37 33.35 4
vertex 41.85 32.87 0
endloop
endfacet
facet normal 0.573 0.819 -0.029
outer loop
vertex 41.85 32.87 0
vertex 41.37 33.35 4
vertex 42.27 32.72 4
endloop
endfacet
facet normal 0.253 0.967 0.01
outer loop
vertex 41.85 32.87 0
vertex 42.27 32.72 4
vertex 42.5 32.7 0
endloop
endfacet
facet normal -0.253 0.967 -0.019
outer loop
vertex 42.5 32.7 0
vertex 42.27 32.72 4
vertex 43.15 32.87 0
endloop
endfacet
facet normal -0.168 0.986 0
outer loop
vertex 43.15 32.87 0
vertex 42.27 32.72 4
vertex 43.15 32.87 4
endloop
endfacet
facet normal -0.707 0.707 0
outer loop
vertex 43.15 32.87 0
vertex 43.15 32.87 4
vertex 43.63 33.35 0
endloop
endfacet
facet normal -0.906 0.42 -0.058
outer loop
vertex 43.63 33.35 0
vertex 43.15 32.87 4
vertex 43.78 34.23 4
endloop
endfacet
facet normal -0.986 0.168 0
outer loop
vertex 43.63 33.35 0
vertex 43.78 34.23 4
vertex 43.78 34.23 0
endloop
endfacet
facet normal -1 0.017 -0.024
outer loop
vertex 38.58 33.2 0
vertex 38.5 34.07 4
vertex 38.61 34.94 0
endloop
endfacet
facet normal -0.983 0.183 0.013
outer loop
vertex 38.61 34.94 0
vertex 38.5 34.07 4
vertex 38.74 35.36 4
endloop
endfacet
facet normal -0.939 0.344 -0.006
outer loop
vertex 38.61 34.94 0
vertex 38.74 35.36 4
vertex 38.91 35.76 0
endloop
endfacet
facet normal -0.813 0.582 0.024
outer loop
vertex 38.91 35.76 0
vertex 38.74 35.36 4
vertex 40 37.12 4
endloop
endfacet
facet normal -0.78 0.625 0
outer loop
vertex 38.91 35.76 0
vertex 40 37.12 4
vertex 40 37.12 0
endloop
endfacet
facet normal -0.49 0.872 0
outer loop
vertex 40 37.12 0
vertex 40 37.12 4
vertex 41.14 37.76 0
endloop
endfacet
facet normal -0.49 0.872 0
outer loop
vertex 41.14 37.76 0
vertex 40 37.12 4
vertex 41.14 37.76 4
endloop
endfacet
facet normal -0.127 0.992 0
outer loop
vertex 41.14 37.76 0
vertex 41.14 37.76 4
vertex 42.86 37.98 0
endloop
endfacet
facet normal -0.127 0.992 0
outer loop
vertex 42.86 37.98 0
vertex 41.14 37.76 4
vertex 42.86 37.98 4
endloop
endfacet
facet normal 0.267 0.964 -0
outer loop
vertex 42.86 37.98 0
vertex 42.86 37.98 4
vertex 47.38 36.73 0
endloop
endfacet
facet normal -0.996 -0.084 -0.023
outer loop
vertex 42.41 12.2 0
vertex 42.48 10.29 4
vertex 41.68 19.79 4
endloop
endfacet
facet normal -0.994 -0.107 0.022
outer loop
vertex 42.41 12.2 0
vertex 41.68 19.79 4
vertex 41.39 21.67 0
endloop
endfacet
facet normal -0.977 -0.212 -0.029
outer loop
vertex 41.39 21.67 0
vertex 41.68 19.79 4
vertex 39.77 29.12 0
endloop
endfacet
facet normal -0.982 -0.189 0.028
outer loop
vertex 39.77 29.12 0
vertex 41.68 19.79 4
vertex 40.24 27.27 4
endloop
endfacet
facet normal -0.96 -0.28 -0.017
outer loop
vertex 39.77 29.12 0
vertex 40.24 27.27 4
vertex 38.58 33.2 0
endloop
endfacet
facet normal -0.968 -0.248 0.035
outer loop
vertex 38.58 33.2 0
vertex 40.24 27.27 4
vertex 38.5 34.07 4
endloop
endfacet
facet normal -1 0 -0
outer loop
vertex 42.48 -10.29 4
vertex 42.48 10.29 4
vertex 42.48 -10.29 0
endloop
endfacet
facet normal -1 -0.003 0.016
outer loop
vertex 42.48 -10.29 0
vertex 42.48 10.29 4
vertex 42.41 12.2 0
endloop
endfacet
facet normal -0.972 0.234 -0.02
outer loop
vertex 38.5 -34.07 0
vertex 38.52 -33.64 4
vertex 39.25 -30.96 0
endloop
endfacet
facet normal -0.964 0.267 0.003
outer loop
vertex 39.25 -30.96 0
vertex 38.52 -33.64 4
vertex 39.77 -29.12 4
endloop
endfacet
facet normal -0.969 0.248 0.012
outer loop
vertex 39.25 -30.96 0
vertex 39.77 -29.12 4
vertex 40.67 -25.42 0
endloop
endfacet
facet normal -0.975 0.224 -0.012
outer loop
vertex 40.67 -25.42 0
vertex 39.77 -29.12 4
vertex 41.05 -23.55 4
endloop
endfacet
facet normal -0.984 0.177 0.011
outer loop
vertex 40.67 -25.42 0
vertex 41.05 -23.55 4
vertex 41.68 -19.79 0
endloop
endfacet
facet normal -0.988 0.154 -0.011
outer loop
vertex 41.68 -19.79 0
vertex 41.05 -23.55 4
vertex 41.93 -17.9 4
endloop
endfacet
facet normal -0.996 0.084 0.023
outer loop
vertex 41.68 -19.79 0
vertex 41.93 -17.9 4
vertex 42.48 -10.29 0
endloop
endfacet
facet normal -0.997 0.072 0
outer loop
vertex 42.48 -10.29 0
vertex 41.93 -17.9 4
vertex 42.48 -10.29 4
endloop
endfacet
facet normal 0.038 -0.999 -0.012
outer loop
vertex 43.3 -37.92 0
vertex 42.42 -38 4
vertex 41.99 -37.97 0
endloop
endfacet
facet normal -0.184 -0.983 0.012
outer loop
vertex 41.99 -37.97 0
vertex 42.42 -38 4
vertex 41.14 -37.76 4
endloop
endfacet
facet normal -0.291 -0.957 -0.012
outer loop
vertex 41.99 -37.97 0
vertex 41.14 -37.76 4
vertex 40.74 -37.59 0
endloop
endfacet
facet normal -0.433 -0.901 0.005
outer loop
vertex 40.74 -37.59 0
vertex 41.14 -37.76 4
vertex 40.35 -37.38 4
endloop
endfacet
facet normal -0.536 -0.844 -0.008
outer loop
vertex 40.74 -37.59 0
vertex 40.35 -37.38 4
vertex 40 -37.12 0
endloop
endfacet
facet normal -0.78 -0.625 0.028
outer loop
vertex 40 -37.12 0
vertex 40.35 -37.38 4
vertex 38.91 -35.76 0
endloop
endfacet
facet normal -0.707 -0.707 -0.032
outer loop
vertex 38.91 -35.76 0
vertex 40.35 -37.38 4
vertex 39.12 -36.15 4
endloop
endfacet
facet normal -0.971 -0.236 0.028
outer loop
vertex 38.91 -35.76 0
vertex 39.12 -36.15 4
vertex 38.5 -34.07 0
endloop
endfacet
facet normal -0.972 -0.232 0.03
outer loop
vertex 38.5 -34.07 0
vertex 39.12 -36.15 4
vertex 38.52 -33.64 4
endloop
endfacet
facet normal 0.072 -0.997 -0.017
outer loop
vertex 64.3 -34.09 0
vertex 66.21 -34.02 4
vertex 58.6 -34.57 4
endloop
endfacet
facet normal 0.107 -0.994 0.033
outer loop
vertex 64.3 -34.09 0
vertex 58.6 -34.57 4
vertex 54.83 -35.11 0
endloop
endfacet
facet normal 0.165 -0.986 -0.023
outer loop
vertex 54.83 -35.11 0
vertex 58.6 -34.57 4
vertex 51.08 -35.83 4
endloop
endfacet
facet normal 0.201 -0.98 0.012
outer loop
vertex 54.83 -35.11 0
vertex 51.08 -35.83 4
vertex 49.22 -36.26 0
endloop
endfacet
facet normal 0.248 -0.969 -0.011
outer loop
vertex 49.22 -36.26 0
vertex 51.08 -35.83 4
vertex 45.54 -37.25 4
endloop
endfacet
facet normal 0.27 -0.963 0.01
outer loop
vertex 49.22 -36.26 0
vertex 45.54 -37.25 4
vertex 43.3 -37.92 0
endloop
endfacet
facet normal 0.234 -0.972 0.032
outer loop
vertex 43.3 -37.92 0
vertex 45.54 -37.25 4
vertex 42.42 -38 4
endloop
endfacet
facet normal -0.004 -0.999 0.038
outer loop
vertex 117.6 -34.2 4
vertex 66.21 -34.02 4
vertex 119.5 -34.36 0
endloop
endfacet
facet normal -0.005 -1 0.02
outer loop
vertex 119.5 -34.36 0
vertex 66.21 -34.02 4
vertex 64.3 -34.09 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 138.78 -34.23 4
vertex 141.39 -33.07 4
vertex 141.41 -34.84 4
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 138.78 -34.23 4
vertex 141.41 -34.84 4
vertex 140.92 -36.07 4
endloop
endfacet
facet normal -0 -0 -1
outer loop
vertex 138.78 -34.23 4
vertex 140.92 -36.07 4
vertex 138.15 -35.13 4
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 138.15 -35.13 4
vertex 140.92 -36.07 4
vertex 140.05 -37.08 4
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 141.39 -33.07 4
vertex 138.78 -34.23 4
vertex 138.72 -33.56 4
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 141.39 -33.07 4
vertex 138.72 -33.56 4
vertex 138.34 -33 4
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 141.39 -33.07 4
vertex 138.34 -33 4
vertex 140.61 -31.48 4
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 140.61 -31.48 4
vertex 138.34 -33 4
vertex 137.73 -32.72 4
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 140.61 -31.48 4
vertex 137.73 -32.72 4
vertex 139.22 -30.39 4
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 139.22 -30.39 4
vertex 137.73 -32.72 4
vertex 137.5 -30 4
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 137.5 -30 4
vertex 137.73 -32.72 4
vertex 136.85 -32.87 4
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 137.5 -30 4
vertex 136.85 -32.87 4
vertex 135.5 -30.54 4
endloop
endfacet
facet normal -0 -0 -1
outer loop
vertex 135.5 -30.54 4
vertex 136.85 -32.87 4
vertex 134.85 -31 4
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 136.85 -32.87 4
vertex 136.37 -33.35 4
vertex 134.85 -31 4
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 134.85 -31 4
vertex 136.37 -33.35 4
vertex 128.92 -35.83 4
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 136.37 -33.35 4
vertex 136.22 -34.23 4
vertex 128.92 -35.83 4
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 128.92 -35.83 4
vertex 136.22 -34.23 4
vertex 137.15 -37.98 4
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 137.15 -37.98 4
vertex 136.22 -34.23 4
vertex 136.85 -35.13 4
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 137.15 -37.98 4
vertex 136.85 -35.13 4
vertex 138.15 -35.13 4
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 137.15 -37.98 4
vertex 138.15 -35.13 4
vertex 138.9 -37.75 4
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 138.9 -37.75 4
vertex 138.15 -35.13 4
vertex 140.05 -37.08 4
endloop
endfacet
facet normal -0 -0 -1
outer loop
vertex 43.8 -34 4
vertex 51.08 -35.83 4
vertex 43.63 -34.65 4
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 43.63 -34.65 4
vertex 51.08 -35.83 4
vertex 42.86 -37.98 4
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 43.63 -34.65 4
vertex 42.86 -37.98 4
vertex 43.15 -35.13 4
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 43.15 -35.13 4
vertex 42.86 -37.98 4
vertex 42.27 -35.28 4
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 51.08 -35.83 4
vertex 43.8 -34 4
vertex 45.5 -31 4
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 43.8 -34 4
vertex 43.34 -33 4
vertex 45.5 -31 4
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 43.34 -33 4
vertex 42.73 -32.72 4
vertex 45.5 -31 4
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 45.5 -31 4
vertex 42.73 -32.72 4
vertex 40.24 -27.27 4
endloop
endfacet
facet normal -0 -0 -1
outer loop
vertex 40.24 -27.27 4
vertex 42.73 -32.72 4
vertex 42.27 -32.72 4
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 40.24 -27.27 4
vertex 42.27 -32.72 4
vertex 38.52 -33.64 4
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 38.52 -33.64 4
vertex 42.27 -32.72 4
vertex 41.37 -33.35 4
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 38.52 -33.64 4
vertex 41.37 -33.35 4
vertex 41.28 -34.44 4
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 38.52 -33.64 4
vertex 41.28 -34.44 4
vertex 38.53 -34.51 4
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 38.53 -34.51 4
vertex 41.28 -34.44 4
vertex 38.91 -35.76 4
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 38.91 -35.76 4
vertex 41.28 -34.44 4
vertex 40 -37.12 4
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 40 -37.12 4
vertex 41.28 -34.44 4
vertex 42.27 -35.28 4
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 40 -37.12 4
vertex 42.27 -35.28 4
vertex 41.99 -37.97 4
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 41.99 -37.97 4
vertex 42.27 -35.28 4
vertex 42.86 -37.98 4
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 138.78 33.77 4
vertex 141.41 34.84 4
vertex 141.39 33.07 4
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 138.78 33.77 4
vertex 141.39 33.07 4
vertex 138.34 33 4
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 138.34 33 4
vertex 141.39 33.07 4
vertex 141.09 32.23 4
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 141.41 34.84 4
vertex 138.78 33.77 4
vertex 138.34 35 4
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 141.41 34.84 4
vertex 138.34 35 4
vertex 140.38 36.78 4
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 140.38 36.78 4
vertex 138.34 35 4
vertex 138.9 37.75 4
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 138.9 37.75 4
vertex 138.34 35 4
vertex 137.5 35.3 4
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 138.9 37.75 4
vertex 137.5 35.3 4
vertex 137.15 37.98 4
endloop
endfacet
facet normal -0 -0 -1
outer loop
vertex 137.15 37.98 4
vertex 137.5 35.3 4
vertex 132.62 36.73 4
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 132.62 36.73 4
vertex 137.5 35.3 4
vertex 136.66 35 4
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 132.62 36.73 4
vertex 136.66 35 4
vertex 136.22 33.77 4
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 132.62 36.73 4
vertex 136.22 33.77 4
vertex 134.85 31 4
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 134.85 31 4
vertex 136.22 33.77 4
vertex 136.85 32.87 4
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 134.85 31 4
vertex 136.85 32.87 4
vertex 135.5 30.54 4
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 135.5 30.54 4
vertex 136.85 32.87 4
vertex 137.5 32.7 4
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 135.5 30.54 4
vertex 137.5 32.7 4
vertex 137.5 30 4
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 137.5 30 4
vertex 137.5 32.7 4
vertex 138.81 30.22 4
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 138.81 30.22 4
vertex 137.5 32.7 4
vertex 139.98 30.86 4
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 139.98 30.86 4
vertex 137.5 32.7 4
vertex 138.34 33 4
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 139.98 30.86 4
vertex 138.34 33 4
vertex 141.09 32.23 4
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 43.72 34.44 4
vertex 49.22 36.26 4
vertex 43.63 33.35 4
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 43.63 33.35 4
vertex 49.22 36.26 4
vertex 45.5 31 4
endloop
endfacet
facet normal -0 -0 -1
outer loop
vertex 43.63 33.35 4
vertex 45.5 31 4
vertex 43.15 32.87 4
endloop
endfacet
facet normal -0 -0 -1
outer loop
vertex 43.15 32.87 4
vertex 45.5 31 4
vertex 42.5 32.7 4
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 42.5 32.7 4
vertex 45.5 31 4
vertex 40.24 27.27 4
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 42.5 32.7 4
vertex 40.24 27.27 4
vertex 41.5 33.16 4
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 41.5 33.16 4
vertex 40.24 27.27 4
vertex 38.52 33.64 4
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 41.5 33.16 4
vertex 38.52 33.64 4
vertex 41.22 33.77 4
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 41.22 33.77 4
vertex 38.52 33.64 4
vertex 41.28 34.44 4
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 41.28 34.44 4
vertex 38.52 33.64 4
vertex 41.66 35 4
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 41.66 35 4
vertex 38.52 33.64 4
vertex 39.12 36.15 4
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 49.22 36.26 4
vertex 43.72 34.44 4
vertex 43.3 37.92 4
endloop
endfacet
facet normal -0 -0 -1
outer loop
vertex 43.3 37.92 4
vertex 43.72 34.44 4
vertex 43.15 35.13 4
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 43.3 37.92 4
vertex 43.15 35.13 4
vertex 42.5 35.3 4
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 43.3 37.92 4
vertex 42.5 35.3 4
vertex 41.56 37.89 4
endloop
endfacet
facet normal -0 -0 -1
outer loop
vertex 41.56 37.89 4
vertex 42.5 35.3 4
vertex 40.74 37.59 4
endloop
endfacet
facet normal -0 -0 -1
outer loop
vertex 40.74 37.59 4
vertex 42.5 35.3 4
vertex 39.67 36.83 4
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 39.67 36.83 4
vertex 42.5 35.3 4
vertex 41.66 35 4
endloop
endfacet
facet normal -0 -0 -1
outer loop
vertex 39.67 36.83 4
vertex 41.66 35 4
vertex 39.12 36.15 4
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 45.5 31 4
vertex 49.22 36.26 4
vertex 54.83 35.11 4
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 45.5 31 4
vertex 54.83 35.11 4
vertex 62.4 34.2 4
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 45.5 31 4
vertex 62.4 34.2 4
vertex 66.21 34.02 4
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 45.5 31 4
vertex 66.21 34.02 4
vertex 115.7 34.09 4
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 45.5 31 4
vertex 115.7 34.09 4
vertex 134.85 31 4
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 115.7 34.09 4
vertex 121.4 34.57 4
vertex 134.85 31 4
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 134.85 31 4
vertex 121.4 34.57 4
vertex 127.05 35.45 4
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 127.05 35.45 4
vertex 132.62 36.73 4
vertex 134.85 31 4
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
facet normal -0 0 -1
outer loop
vertex 134.85 -31 4
vertex 128.92 -35.83 4
vertex 123.29 -34.82 4
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 134.85 -31 4
vertex 123.29 -34.82 4
vertex 115.7 -34.09 4
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 134.85 -31 4
vertex 115.7 -34.09 4
vertex 45.5 -31 4
endloop
endfacet
facet normal -0 -0 -1
outer loop
vertex 45.5 -31 4
vertex 115.7 -34.09 4
vertex 66.21 -34.02 4
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 45.5 -31 4
vertex 66.21 -34.02 4
vertex 58.6 -34.57 4
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 58.6 -34.57 4
vertex 51.08 -35.83 4
vertex 45.5 -31 4
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 45.5 -31 4
vertex 40.24 -27.27 4
vertex 41.68 -19.79 4
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 45.5 -31 4
vertex 41.68 -19.79 4
vertex 42.48 -10.29 4
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 42.48 -10.29 4
vertex 42.48 10.29 4
vertex 45.5 -31 4
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 45.5 -31 4
vertex 42.48 10.29 4
vertex 45.5 31 4
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 42.48 10.29 4
vertex 42.14 16 4
vertex 45.5 31 4
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 45.5 31 4
vertex 42.14 16 4
vertex 41.68 19.79 4
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 41.68 19.79 4
vertex 40.24 27.27 4
vertex 45.5 31 4
endloop
endfacet
facet normal -0.096 -0.995 0.002
outer loop
vertex 117.6 -34.2 33.2
vertex 115.7 -34.09 4
vertex 123.29 -34.82 4
endloop
endfacet
facet normal -0.119 -0.993 -0.002
outer loop
vertex 117.6 -34.2 33.2
vertex 123.29 -34.82 4
vertex 125.17 -35.11 33.2
endloop
endfacet
facet normal -0.177 -0.984 0.002
outer loop
vertex 125.17 -35.11 33.2
vertex 123.29 -34.82 4
vertex 128.92 -35.83 4
endloop
endfacet
facet normal -0.237 -0.972 -0.006
outer loop
vertex 125.17 -35.11 33.2
vertex 128.92 -35.83 4
vertex 136.71 -37.92 33.2
endloop
endfacet
facet normal -0.253 -0.968 -0.002
outer loop
vertex 136.71 -37.92 33.2
vertex 128.92 -35.83 4
vertex 137.15 -37.98 4
endloop
endfacet
facet normal -0.03 -1 0.002
outer loop
vertex 136.71 -37.92 33.2
vertex 137.15 -37.98 4
vertex 138.04 -37.96 33.2
endloop
endfacet
facet normal 0.352 -0.936 0.004
outer loop
vertex 138.04 -37.96 33.2
vertex 138.9 -37.75 4
vertex 139.69 -37.34 33.2
endloop
endfacet
facet normal 0.63 -0.776 0.001
outer loop
vertex 139.69 -37.34 33.2
vertex 140.05 -37.08 4
vertex 140.38 -36.78 33.2
endloop
endfacet
facet normal 0.826 -0.563 0.002
outer loop
vertex 141.13 -35.68 33.2
vertex 140.38 -36.78 33.2
vertex 140.92 -36.07 4
endloop
endfacet
facet normal 0.965 -0.264 0.002
outer loop
vertex 141.48 -34.4 33.2
vertex 141.13 -35.68 33.2
vertex 141.41 -34.84 4
endloop
endfacet
facet normal 0.973 0.233 0.008
outer loop
vertex 140.87 -31.85 33.2
vertex 141.48 -34.4 33.2
vertex 141.39 -33.07 4
endloop
endfacet
facet normal 0.224 0.975 -0.003
outer loop
vertex 138.81 -30.22 33.2
vertex 137.5 -30 4
vertex 137.94 -30.02 33.2
endloop
endfacet
facet normal 0.045 0.999 0
outer loop
vertex 137.5 -30 33.2
vertex 137.94 -30.02 33.2
vertex 137.5 -30 30.2
endloop
endfacet
facet normal -0.207 0.978 0
outer loop
vertex 137.5 -30 30.2
vertex 137.5 -30 13
vertex 135.89 -30.34 30.2
endloop
endfacet
facet normal -0.536 0.844 0.002
outer loop
vertex 135.89 -30.34 30.2
vertex 135.5 -30.54 13
vertex 134.85 -31 30.2
endloop
endfacet
facet normal -0.578 0.816 0
outer loop
vertex 135.5 -30.54 4
vertex 134.85 -31 30.2
vertex 135.5 -30.54 13
endloop
endfacet
facet normal 0.13 -0.991 -0.003
outer loop
vertex 138.04 -37.96 33.2
vertex 137.15 -37.98 4
vertex 138.9 -37.75 4
endloop
endfacet
facet normal 0.503 -0.864 -0.001
outer loop
vertex 138.9 -37.75 4
vertex 140.05 -37.08 4
vertex 139.69 -37.34 33.2
endloop
endfacet
facet normal 0.758 -0.653 -0.002
outer loop
vertex 140.05 -37.08 4
vertex 140.92 -36.07 4
vertex 140.38 -36.78 33.2
endloop
endfacet
facet normal 0.929 -0.37 -0.002
outer loop
vertex 140.92 -36.07 4
vertex 141.41 -34.84 4
vertex 141.13 -35.68 33.2
endloop
endfacet
facet normal 1 0.011 -0.003
outer loop
vertex 141.41 -34.84 4
vertex 141.39 -33.07 4
vertex 141.48 -34.4 33.2
endloop
endfacet
facet normal 0.898 0.44 -0.002
outer loop
vertex 141.39 -33.07 4
vertex 140.61 -31.48 4
vertex 140.87 -31.85 33.2
endloop
endfacet
facet normal 0.704 0.71 0.003
outer loop
vertex 140.87 -31.85 33.2
vertex 140.61 -31.48 4
vertex 139.61 -30.6 33.2
endloop
endfacet
facet normal 0.617 0.787 -0.003
outer loop
vertex 140.61 -31.48 4
vertex 139.22 -30.39 4
vertex 139.61 -30.6 33.2
endloop
endfacet
facet normal 0.429 0.903 0.001
outer loop
vertex 139.61 -30.6 33.2
vertex 139.22 -30.39 4
vertex 138.81 -30.22 33.2
endloop
endfacet
facet normal 0.221 0.975 -0.003
outer loop
vertex 139.22 -30.39 4
vertex 137.5 -30 4
vertex 138.81 -30.22 33.2
endloop
endfacet
facet normal 0.045 0.999 -0
outer loop
vertex 137.94 -30.02 33.2
vertex 137.5 -30 13
vertex 137.5 -30 30.2
endloop
endfacet
facet normal 0.045 0.999 -0
outer loop
vertex 137.94 -30.02 33.2
vertex 137.5 -30 4
vertex 137.5 -30 13
endloop
endfacet
facet normal -0.578 0.816 0
outer loop
vertex 135.5 -30.54 4
vertex 134.85 -31 4
vertex 134.85 -31 30.2
endloop
endfacet
facet normal -0.261 0.965 -0.005
outer loop
vertex 135.5 -30.54 13
vertex 135.89 -30.34 30.2
vertex 137.5 -30 13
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
facet normal 0.045 -0.999 0
outer loop
vertex 137.5 30 13
vertex 137.5 30 4
vertex 137.94 30.02 33.2
endloop
endfacet
facet normal 0.166 -0.986 -0.002
outer loop
vertex 137.94 30.02 33.2
vertex 137.5 30 4
vertex 138.81 30.22 4
endloop
endfacet
facet normal 0.777 -0.63 -0.003
outer loop
vertex 140.61 31.48 33.2
vertex 139.98 30.86 4
vertex 141.09 32.23 4
endloop
endfacet
facet normal 0.942 -0.336 -0.001
outer loop
vertex 141.26 32.64 33.2
vertex 141.09 32.23 4
vertex 141.39 33.07 4
endloop
endfacet
facet normal 0.883 0.469 -0.003
outer loop
vertex 140.67 36.44 33.2
vertex 141.41 34.84 4
vertex 140.38 36.78 4
endloop
endfacet
facet normal 0.548 0.836 -0.003
outer loop
vertex 139.69 37.34 33.2
vertex 140.38 36.78 4
vertex 138.9 37.75 4
endloop
endfacet
facet normal 0.13 0.991 0
outer loop
vertex 137.15 37.98 33.2
vertex 138.9 37.75 4
vertex 137.15 37.98 4
endloop
endfacet
facet normal 0.075 0.997 -0.003
outer loop
vertex 138.9 37.75 4
vertex 137.15 37.98 33.2
vertex 138.48 37.88 33.2
endloop
endfacet
facet normal 0.408 0.913 0.002
outer loop
vertex 138.9 37.75 4
vertex 138.48 37.88 33.2
vertex 139.69 37.34 33.2
endloop
endfacet
facet normal 0.995 0.101 -0
outer loop
vertex 141.41 34.84 4
vertex 141.41 34.84 33.2
vertex 141.5 33.95 33.2
endloop
endfacet
facet normal 0.872 -0.489 0.002
outer loop
vertex 141.09 32.23 4
vertex 141.26 32.64 33.2
vertex 140.61 31.48 33.2
endloop
endfacet
facet normal 0.48 -0.877 -0.002
outer loop
vertex 139.98 30.86 4
vertex 139.61 30.6 33.2
vertex 138.81 30.22 4
endloop
endfacet
facet normal 0.328 -0.945 0.003
outer loop
vertex 138.81 30.22 4
vertex 139.61 30.6 33.2
vertex 137.94 30.02 33.2
endloop
endfacet
facet normal 0.045 -0.999 0
outer loop
vertex 137.94 30.02 33.2
vertex 137.5 30 30.2
vertex 137.5 30 13
endloop
endfacet
facet normal -0.255 -0.967 0
outer loop
vertex 137.5 30 13
vertex 137.5 30 30.2
vertex 135.53 30.52 30.2
endloop
endfacet
facet normal -0.577 -0.817 0
outer loop
vertex 135.5 30.54 13
vertex 135.53 30.52 30.2
vertex 134.85 31 30.2
endloop
endfacet
facet normal -0.578 -0.816 -0
outer loop
vertex 135.5 30.54 13
vertex 134.85 31 30.2
vertex 134.85 31 4
endloop
endfacet
facet normal 0.045 -0.999 0
outer loop
vertex 137.94 30.02 33.2
vertex 137.5 30 33.2
vertex 137.5 30 30.2
endloop
endfacet
facet normal -0.578 -0.816 0
outer loop
vertex 135.5 30.54 4
vertex 135.5 30.54 13
vertex 134.85 31 4
endloop
endfacet
facet normal -0.261 -0.965 -0.001
outer loop
vertex 135.5 30.54 13
vertex 137.5 30 13
vertex 135.53 30.52 30.2
endloop
endfacet
facet normal 0.661 -0.751 0.002
outer loop
vertex 139.61 30.6 33.2
vertex 139.98 30.86 4
vertex 140.61 31.48 33.2
endloop
endfacet
facet normal 0.984 -0.18 0.002
outer loop
vertex 141.26 32.64 33.2
vertex 141.39 33.07 4
vertex 141.5 33.95 33.2
endloop
endfacet
facet normal 1 -0.011 -0.003
outer loop
vertex 141.5 33.95 33.2
vertex 141.39 33.07 4
vertex 141.41 34.84 4
endloop
endfacet
facet normal 0.908 0.42 0
outer loop
vertex 141.41 34.84 33.2
vertex 141.41 34.84 4
vertex 140.67 36.44 33.2
endloop
endfacet
facet normal 0.676 0.737 0.002
outer loop
vertex 140.67 36.44 33.2
vertex 140.38 36.78 4
vertex 139.69 37.34 33.2
endloop
endfacet
facet normal -0.266 0.964 0
outer loop
vertex 137.15 37.98 33.2
vertex 137.15 37.98 4
vertex 132.62 36.73 4
endloop
endfacet
facet normal -0.266 0.964 0
outer loop
vertex 137.15 37.98 33.2
vertex 132.62 36.73 4
vertex 132.62 36.73 33.2
endloop
endfacet
facet normal -0.224 0.975 0
outer loop
vertex 132.62 36.73 33.2
vertex 132.62 36.73 4
vertex 127.05 35.45 33.2
endloop
endfacet
facet normal -0.224 0.975 0
outer loop
vertex 127.05 35.45 33.2
vertex 132.62 36.73 4
vertex 127.05 35.45 4
endloop
endfacet
facet normal -0.154 0.988 0
outer loop
vertex 127.05 35.45 33.2
vertex 127.05 35.45 4
vertex 121.4 34.57 33.2
endloop
endfacet
facet normal -0.154 0.988 0
outer loop
vertex 121.4 34.57 33.2
vertex 127.05 35.45 4
vertex 121.4 34.57 4
endloop
endfacet
facet normal -0.072 0.997 0
outer loop
vertex 121.4 34.57 33.2
vertex 121.4 34.57 4
vertex 113.79 34.02 33.2
endloop
endfacet
facet normal -0.084 0.996 -0.003
outer loop
vertex 113.79 34.02 33.2
vertex 121.4 34.57 4
vertex 115.7 34.09 4
endloop
endfacet
facet normal -0.001 1 0.002
outer loop
vertex 115.7 34.09 4
vertex 66.21 34.02 4
vertex 113.79 34.02 33.2
endloop
endfacet
facet normal 0 1 -0
outer loop
vertex 113.79 34.02 33.2
vertex 66.21 34.02 4
vertex 66.21 34.02 33.2
endloop
endfacet
facet normal 0.047 0.999 0
outer loop
vertex 66.21 34.02 33.2
vertex 66.21 34.02 4
vertex 62.4 34.2 33.2
endloop
endfacet
facet normal 0.047 0.999 0
outer loop
vertex 62.4 34.2 33.2
vertex 66.21 34.02 4
vertex 62.4 34.2 4
endloop
endfacet
facet normal 0.119 0.993 0
outer loop
vertex 62.4 34.2 33.2
vertex 62.4 34.2 4
vertex 54.83 35.11 4
endloop
endfacet
facet normal 0.108 0.994 0.003
outer loop
vertex 62.4 34.2 33.2
vertex 54.83 35.11 4
vertex 56.71 34.82 33.2
endloop
endfacet
facet normal 0.177 0.984 -0.002
outer loop
vertex 56.71 34.82 33.2
vertex 54.83 35.11 4
vertex 51.08 35.83 33.2
endloop
endfacet
facet normal 0.201 0.98 0.002
outer loop
vertex 51.08 35.83 33.2
vertex 54.83 35.11 4
vertex 49.22 36.26 4
endloop
endfacet
facet normal 0.27 0.963 -0.003
outer loop
vertex 51.08 35.83 33.2
vertex 49.22 36.26 4
vertex 43.3 37.92 4
endloop
endfacet
facet normal 0.259 0.966 -0
outer loop
vertex 51.08 35.83 33.2
vertex 43.3 37.92 4
vertex 43.3 37.92 33.2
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
vertex 64.44 -34.08 11
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 64.44 -34.08 11
vertex 111.5 -31 11
vertex 53.5 -31 11
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 64.44 -34.08 11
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
vertex 60.78 -34.34 20.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 60.78 -34.34 20.2
vertex 53.5 -31 20.2
vertex 64.44 -34.08 20.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 64.44 -34.08 20.2
vertex 53.5 -31 20.2
vertex 111.5 -31 20.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 64.44 -34.08 20.2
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
vertex 134.85 -31 4
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 111.5 -31 20.2
vertex 134.85 -31 4
vertex 111.5 -31 11
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 111.5 -31 11
vertex 134.85 -31 4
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
vertex 137.5 -30 13
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 135.5 30.54 13
vertex 137.5 -30 13
vertex 137.5 30 13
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
vertex 135.89 -30.34 30.2
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 106.95 -8 30.2
vertex 135.89 -30.34 30.2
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
vertex 135.53 30.52 30.2
vertex 106.95 -8 30.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 106.95 -8 30.2
vertex 135.53 30.52 30.2
vertex 137.5 30 30.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 106.95 31 30.2
vertex 134.85 31 30.2
vertex 135.53 30.52 30.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 43.8 34 33.2
vertex 51.08 35.83 33.2
vertex 43.34 35 33.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 43.34 35 33.2
vertex 51.08 35.83 33.2
vertex 43.3 37.92 33.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 43.34 35 33.2
vertex 43.3 37.92 33.2
vertex 42.5 35.3 33.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 43.8 34 33.2
vertex 43.63 33.35 33.2
vertex 51.08 35.83 33.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 51.08 35.83 33.2
vertex 43.63 33.35 33.2
vertex 53.5 31 33.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 51.08 35.83 33.2
vertex 53.5 31 33.2
vertex 56.71 34.82 33.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 56.71 34.82 33.2
vertex 53.5 31 33.2
vertex 62.4 34.2 33.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 62.4 34.2 33.2
vertex 53.5 31 33.2
vertex 66.21 34.02 33.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 66.21 34.02 33.2
vertex 53.5 31 33.2
vertex 106.95 31 33.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 66.21 34.02 33.2
vertex 106.95 31 33.2
vertex 113.79 34.02 33.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 113.79 34.02 33.2
vertex 106.95 31 33.2
vertex 137.5 30 33.2
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex 113.79 34.02 33.2
vertex 137.5 30 33.2
vertex 121.4 34.57 33.2
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex 121.4 34.57 33.2
vertex 137.5 30 33.2
vertex 127.05 35.45 33.2
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex 127.05 35.45 33.2
vertex 137.5 30 33.2
vertex 136.37 33.35 33.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 53.5 31 33.2
vertex 43.63 33.35 33.2
vertex 39.77 29.12 33.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 43.63 33.35 33.2
vertex 42.27 32.72 33.2
vertex 39.77 29.12 33.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 39.77 29.12 33.2
vertex 42.27 32.72 33.2
vertex 38.52 33.64 33.2
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex 38.52 33.64 33.2
vertex 42.27 32.72 33.2
vertex 41.22 33.77 33.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 38.52 33.64 33.2
vertex 41.22 33.77 33.2
vertex 41.28 34.44 33.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 38.52 33.64 33.2
vertex 41.28 34.44 33.2
vertex 38.61 34.94 33.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 38.61 34.94 33.2
vertex 41.28 34.44 33.2
vertex 41.66 35 33.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 38.61 34.94 33.2
vertex 41.66 35 33.2
vertex 39.38 36.5 33.2
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex 39.38 36.5 33.2
vertex 41.66 35 33.2
vertex 41.56 37.89 33.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 41.56 37.89 33.2
vertex 41.66 35 33.2
vertex 42.5 35.3 33.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 41.56 37.89 33.2
vertex 42.5 35.3 33.2
vertex 43.3 37.92 33.2
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex 138.8 34 33.2
vertex 141.5 33.95 33.2
vertex 141.41 34.84 33.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 138.8 34 33.2
vertex 141.41 34.84 33.2
vertex 138.5 34.84 33.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 138.5 34.84 33.2
vertex 141.41 34.84 33.2
vertex 140.67 36.44 33.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 138.5 34.84 33.2
vertex 140.67 36.44 33.2
vertex 137.5 35.3 33.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 137.5 35.3 33.2
vertex 140.67 36.44 33.2
vertex 139.69 37.34 33.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 141.5 33.95 33.2
vertex 138.8 34 33.2
vertex 141.26 32.64 33.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 141.26 32.64 33.2
vertex 138.8 34 33.2
vertex 138.63 33.35 33.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 141.26 32.64 33.2
vertex 138.63 33.35 33.2
vertex 140.61 31.48 33.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 140.61 31.48 33.2
vertex 138.63 33.35 33.2
vertex 138.15 32.87 33.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 140.61 31.48 33.2
vertex 138.15 32.87 33.2
vertex 139.61 30.6 33.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 139.61 30.6 33.2
vertex 138.15 32.87 33.2
vertex 137.94 30.02 33.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 137.94 30.02 33.2
vertex 138.15 32.87 33.2
vertex 137.5 32.7 33.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 137.94 30.02 33.2
vertex 137.5 32.7 33.2
vertex 137.5 30 33.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 137.5 30 33.2
vertex 137.5 32.7 33.2
vertex 136.37 33.35 33.2
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex 127.05 35.45 33.2
vertex 136.37 33.35 33.2
vertex 132.62 36.73 33.2
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex 132.62 36.73 33.2
vertex 136.37 33.35 33.2
vertex 136.22 33.77 33.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 132.62 36.73 33.2
vertex 136.22 33.77 33.2
vertex 136.28 34.44 33.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 132.62 36.73 33.2
vertex 136.28 34.44 33.2
vertex 137.15 37.98 33.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 137.15 37.98 33.2
vertex 136.28 34.44 33.2
vertex 136.66 35 33.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 137.15 37.98 33.2
vertex 136.66 35 33.2
vertex 137.5 35.3 33.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 137.15 37.98 33.2
vertex 137.5 35.3 33.2
vertex 138.48 37.88 33.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 138.48 37.88 33.2
vertex 137.5 35.3 33.2
vertex 139.69 37.34 33.2
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex 43.5 -34.84 33.2
vertex 49.22 -36.26 33.2
vertex 43.63 -33.35 33.2
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex 43.63 -33.35 33.2
vertex 49.22 -36.26 33.2
vertex 42.73 -32.72 33.2
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex 42.73 -32.72 33.2
vertex 49.22 -36.26 33.2
vertex 40.67 -25.42 33.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 49.22 -36.26 33.2
vertex 43.5 -34.84 33.2
vertex 42.86 -37.98 33.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 43.5 -34.84 33.2
vertex 42.73 -35.28 33.2
vertex 42.86 -37.98 33.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 42.86 -37.98 33.2
vertex 42.73 -35.28 33.2
vertex 41.99 -37.97 33.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 41.99 -37.97 33.2
vertex 42.73 -35.28 33.2
vertex 42.06 -35.22 33.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 41.99 -37.97 33.2
vertex 42.06 -35.22 33.2
vertex 40.74 -37.59 33.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 40.74 -37.59 33.2
vertex 42.06 -35.22 33.2
vertex 40 -37.12 33.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 40 -37.12 33.2
vertex 42.06 -35.22 33.2
vertex 41.37 -34.65 33.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 40 -37.12 33.2
vertex 41.37 -34.65 33.2
vertex 39.12 -36.15 33.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 39.12 -36.15 33.2
vertex 41.37 -34.65 33.2
vertex 38.61 -34.94 33.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 38.61 -34.94 33.2
vertex 41.37 -34.65 33.2
vertex 38.58 -33.2 33.2
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex 38.58 -33.2 33.2
vertex 41.37 -34.65 33.2
vertex 41.22 -34.23 33.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 38.58 -33.2 33.2
vertex 41.22 -34.23 33.2
vertex 41.37 -33.35 33.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 41.37 -33.35 33.2
vertex 41.85 -32.87 33.2
vertex 38.58 -33.2 33.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 41.85 -32.87 33.2
vertex 42.73 -32.72 33.2
vertex 38.58 -33.2 33.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 38.58 -33.2 33.2
vertex 42.73 -32.72 33.2
vertex 40.67 -25.42 33.2
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex 138.8 -34 33.2
vertex 141.48 -34.4 33.2
vertex 138.5 -33.16 33.2
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex 138.5 -33.16 33.2
vertex 141.48 -34.4 33.2
vertex 140.87 -31.85 33.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 141.48 -34.4 33.2
vertex 138.8 -34 33.2
vertex 141.13 -35.68 33.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 141.13 -35.68 33.2
vertex 138.8 -34 33.2
vertex 138.34 -35 33.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 141.13 -35.68 33.2
vertex 138.34 -35 33.2
vertex 140.38 -36.78 33.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 140.38 -36.78 33.2
vertex 138.34 -35 33.2
vertex 139.69 -37.34 33.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 139.69 -37.34 33.2
vertex 138.34 -35 33.2
vertex 137.5 -35.3 33.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 139.69 -37.34 33.2
vertex 137.5 -35.3 33.2
vertex 138.04 -37.96 33.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 138.04 -37.96 33.2
vertex 137.5 -35.3 33.2
vertex 136.71 -37.92 33.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 136.71 -37.92 33.2
vertex 137.5 -35.3 33.2
vertex 136.85 -35.13 33.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 136.85 -35.13 33.2
vertex 136.5 -34.84 33.2
vertex 136.71 -37.92 33.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 136.71 -37.92 33.2
vertex 136.5 -34.84 33.2
vertex 136.22 -34.23 33.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 136.71 -37.92 33.2
vertex 136.22 -34.23 33.2
vertex 125.17 -35.11 33.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 125.17 -35.11 33.2
vertex 136.22 -34.23 33.2
vertex 136.66 -33 33.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 125.17 -35.11 33.2
vertex 136.66 -33 33.2
vertex 137.5 -30 33.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 136.66 -33 33.2
vertex 137.27 -32.72 33.2
vertex 137.5 -30 33.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 137.27 -32.72 33.2
vertex 138.81 -30.22 33.2
vertex 137.94 -30.02 33.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 137.27 -32.72 33.2
vertex 137.94 -30.02 33.2
vertex 137.5 -30 33.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 138.15 -32.87 33.2
vertex 139.61 -30.6 33.2
vertex 137.27 -32.72 33.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 137.27 -32.72 33.2
vertex 139.61 -30.6 33.2
vertex 138.81 -30.22 33.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 139.61 -30.6 33.2
vertex 138.15 -32.87 33.2
vertex 140.87 -31.85 33.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 140.87 -31.85 33.2
vertex 138.15 -32.87 33.2
vertex 138.5 -33.16 33.2
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex 66.21 -34.02 33.2
vertex 117.6 -34.2 33.2
vertex 106.95 -8 33.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 106.95 -8 33.2
vertex 117.6 -34.2 33.2
vertex 137.5 -30 33.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 137.5 -30 33.2
vertex 117.6 -34.2 33.2
vertex 125.17 -35.11 33.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 137.5 -30 33.2
vertex 137.5 30 33.2
vertex 106.95 -8 33.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 106.95 -8 33.2
vertex 137.5 30 33.2
vertex 106.95 31 33.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 39.77 29.12 33.2
vertex 41.39 21.67 33.2
vertex 53.5 31 33.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 53.5 31 33.2
vertex 41.39 21.67 33.2
vertex 42.3 14.1 33.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 42.3 14.1 33.2
vertex 42.48 10.29 33.2
vertex 53.5 31 33.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 53.5 31 33.2
vertex 42.48 10.29 33.2
vertex 53.5 -8 33.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 53.5 -8 33.2
vertex 42.48 10.29 33.2
vertex 42.48 -10.29 33.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 53.5 -8 33.2
vertex 42.48 -10.29 33.2
vertex 42.14 -16 33.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 53.5 -8 33.2
vertex 42.14 -16 33.2
vertex 40.67 -25.42 33.2
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex 40.67 -25.42 33.2
vertex 60.5 -34.36 33.2
vertex 53.5 -8 33.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 53.5 -8 33.2
vertex 60.5 -34.36 33.2
vertex 66.21 -34.02 33.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 60.5 -34.36 33.2
vertex 40.67 -25.42 33.2
vertex 49.22 -36.26 33.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 53.5 -8 33.2
vertex 66.21 -34.02 33.2
vertex 106.95 -8 33.2
endloop
endfacet
facet normal 0.002 -1 -0.008
outer loop
vertex 64.44 -34.08 11
vertex 66.21 -34.02 4
vertex 111.5 -34 11
endloop
endfacet
facet normal -0.001 -1 0.012
outer loop
vertex 111.5 -34 11
vertex 66.21 -34.02 4
vertex 115.7 -34.09 4
endloop
endfacet
facet normal -0.021 -1 0
outer loop
vertex 111.5 -34 11
vertex 115.7 -34.09 4
vertex 111.5 -34 20.2
endloop
endfacet
facet normal -0.029 -1 -0.002
outer loop
vertex 111.5 -34 20.2
vertex 115.7 -34.09 4
vertex 117.6 -34.2 33.2
endloop
endfacet
facet normal -0.004 -1 -0.014
outer loop
vertex 111.5 -34 20.2
vertex 117.6 -34.2 33.2
vertex 66.21 -34.02 33.2
endloop
endfacet
facet normal 0.002 -1 0.004
outer loop
vertex 66.21 -34.02 33.2
vertex 64.44 -34.08 20.2
vertex 111.5 -34 20.2
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 42.48 10.29 4
vertex 42.48 -10.29 4
vertex 42.48 10.29 33.2
endloop
endfacet
facet normal -1 -0 0
outer loop
vertex 42.48 10.29 33.2
vertex 42.48 -10.29 4
vertex 42.48 -10.29 33.2
endloop
endfacet
facet normal 0.253 -0.967 0
outer loop
vertex 42.86 -37.98 33.2
vertex 42.86 -37.98 4
vertex 51.08 -35.83 4
endloop
endfacet
facet normal 0.261 -0.965 0.002
outer loop
vertex 42.86 -37.98 33.2
vertex 51.08 -35.83 4
vertex 49.22 -36.26 33.2
endloop
endfacet
facet normal 0.204 -0.979 -0.001
outer loop
vertex 49.22 -36.26 33.2
vertex 51.08 -35.83 4
vertex 53.5 -35.35 20.2
endloop
endfacet
facet normal 0.166 -0.986 -0.014
outer loop
vertex 49.22 -36.26 33.2
vertex 53.5 -35.35 20.2
vertex 60.5 -34.36 33.2
endloop
endfacet
facet normal 0.137 -0.991 0.001
outer loop
vertex 60.5 -34.36 33.2
vertex 53.5 -35.35 20.2
vertex 60.78 -34.34 20.2
endloop
endfacet
facet normal 0.071 -0.997 -0
outer loop
vertex 60.5 -34.36 33.2
vertex 60.78 -34.34 20.2
vertex 64.44 -34.08 20.2
endloop
endfacet
facet normal 0.059 -0.998 -0.003
outer loop
vertex 60.5 -34.36 33.2
vertex 64.44 -34.08 20.2
vertex 66.21 -34.02 33.2
endloop
endfacet
facet normal 0.195 -0.981 0
outer loop
vertex 53.5 -35.35 20.2
vertex 51.08 -35.83 4
vertex 53.5 -35.35 11
endloop
endfacet
facet normal 0.165 -0.986 0.01
outer loop
vertex 53.5 -35.35 11
vertex 51.08 -35.83 4
vertex 58.6 -34.57 4
endloop
endfacet
facet normal 0.115 -0.993 -0.027
outer loop
vertex 53.5 -35.35 11
vertex 58.6 -34.57 4
vertex 64.44 -34.08 11
endloop
endfacet
facet normal 0.072 -0.997 0.01
outer loop
vertex 64.44 -34.08 11
vertex 58.6 -34.57 4
vertex 66.21 -34.02 4
endloop
endfacet
facet normal -0.017 1 0
outer loop
vertex 41.56 37.89 33.2
vertex 43.3 37.92 33.2
vertex 41.56 37.89 4
endloop
endfacet
facet normal -0.538 0.843 0.006
outer loop
vertex 41.56 37.89 33.2
vertex 40.74 37.59 4
vertex 39.38 36.5 33.2
endloop
endfacet
facet normal -0.897 0.443 0.003
outer loop
vertex 39.38 36.5 33.2
vertex 39.12 36.15 4
vertex 38.61 34.94 33.2
endloop
endfacet
facet normal -0.998 0.069 0
outer loop
vertex 38.61 34.94 33.2
vertex 38.52 33.64 4
vertex 38.52 33.64 33.2
endloop
endfacet
facet normal -0.973 0.232 -0.007
outer loop
vertex 38.52 33.64 4
vertex 38.61 34.94 33.2
vertex 39.12 36.15 4
endloop
endfacet
facet normal -0.778 0.629 -0.001
outer loop
vertex 39.12 36.15 4
vertex 39.38 36.5 33.2
vertex 39.67 36.83 4
endloop
endfacet
facet normal -0.579 0.815 0.003
outer loop
vertex 39.67 36.83 4
vertex 39.38 36.5 33.2
vertex 40.74 37.59 4
endloop
endfacet
facet normal -0.344 0.939 0
outer loop
vertex 40.74 37.59 4
vertex 41.56 37.89 33.2
vertex 41.56 37.89 4
endloop
endfacet
facet normal -0.017 1 0
outer loop
vertex 43.3 37.92 4
vertex 41.56 37.89 4
vertex 43.3 37.92 33.2
endloop
endfacet
facet normal -0.964 -0.267 -0
outer loop
vertex 38.52 33.64 33.2
vertex 38.52 33.64 4
vertex 39.77 29.12 33.2
endloop
endfacet
facet normal -0.965 -0.261 0.001
outer loop
vertex 39.77 29.12 33.2
vertex 38.52 33.64 4
vertex 40.24 27.27 4
endloop
endfacet
facet normal -0.982 -0.189 -0.004
outer loop
vertex 39.77 29.12 33.2
vertex 40.24 27.27 4
vertex 41.68 19.79 4
endloop
endfacet
facet normal -0.977 -0.212 0.004
outer loop
vertex 39.77 29.12 33.2
vertex 41.68 19.79 4
vertex 41.39 21.67 33.2
endloop
endfacet
facet normal -0.993 -0.12 -0.002
outer loop
vertex 41.39 21.67 33.2
vertex 41.68 19.79 4
vertex 42.14 16 4
endloop
endfacet
facet normal -0.993 -0.119 -0.002
outer loop
vertex 41.39 21.67 33.2
vertex 42.14 16 4
vertex 42.3 14.1 33.2
endloop
endfacet
facet normal -0.998 -0.059 0.002
outer loop
vertex 42.3 14.1 33.2
vertex 42.14 16 4
vertex 42.48 10.29 4
endloop
endfacet
facet normal -0.999 -0.047 0
outer loop
vertex 42.3 14.1 33.2
vertex 42.48 10.29 4
vertex 42.48 10.29 33.2
endloop
endfacet
facet normal -1 -0.017 0.002
outer loop
vertex 38.58 -33.2 33.2
vertex 38.53 -34.51 4
vertex 38.61 -34.94 33.2
endloop
endfacet
facet normal -0.921 -0.388 0.001
outer loop
vertex 38.61 -34.94 33.2
vertex 38.91 -35.76 4
vertex 39.12 -36.15 33.2
endloop
endfacet
facet normal -0.741 -0.672 0
outer loop
vertex 39.12 -36.15 33.2
vertex 40 -37.12 4
vertex 40 -37.12 33.2
endloop
endfacet
facet normal -0.536 -0.844 -0
outer loop
vertex 40 -37.12 33.2
vertex 40 -37.12 4
vertex 40.74 -37.59 33.2
endloop
endfacet
facet normal -0.291 -0.957 0
outer loop
vertex 40.74 -37.59 33.2
vertex 41.99 -37.97 4
vertex 41.99 -37.97 33.2
endloop
endfacet
facet normal -0.011 -1 -0
outer loop
vertex 41.99 -37.97 33.2
vertex 41.99 -37.97 4
vertex 42.86 -37.98 33.2
endloop
endfacet
facet normal -0.011 -1 0
outer loop
vertex 42.86 -37.98 4
vertex 42.86 -37.98 33.2
vertex 41.99 -37.97 4
endloop
endfacet
facet normal -0.393 -0.92 -0.005
outer loop
vertex 41.99 -37.97 4
vertex 40.74 -37.59 33.2
vertex 40 -37.12 4
endloop
endfacet
facet normal -0.78 -0.625 -0.003
outer loop
vertex 40 -37.12 4
vertex 39.12 -36.15 33.2
vertex 38.91 -35.76 4
endloop
endfacet
facet normal -0.957 -0.291 -0.002
outer loop
vertex 38.91 -35.76 4
vertex 38.61 -34.94 33.2
vertex 38.53 -34.51 4
endloop
endfacet
facet normal -1 -0.011 0.002
outer loop
vertex 38.53 -34.51 4
vertex 38.58 -33.2 33.2
vertex 38.52 -33.64 4
endloop
endfacet
facet normal -0.998 0.059 0
outer loop
vertex 42.48 -10.29 33.2
vertex 42.48 -10.29 4
vertex 42.14 -16 33.2
endloop
endfacet
facet normal -0.996 0.084 0.005
outer loop
vertex 42.14 -16 33.2
vertex 42.48 -10.29 4
vertex 41.68 -19.79 4
endloop
endfacet
facet normal -0.988 0.154 -0.004
outer loop
vertex 42.14 -16 33.2
vertex 41.68 -19.79 4
vertex 40.67 -25.42 33.2
endloop
endfacet
facet normal -0.982 0.189 0.002
outer loop
vertex 40.67 -25.42 33.2
vertex 41.68 -19.79 4
vertex 40.24 -27.27 4
endloop
endfacet
facet normal -0.966 0.259 -0.002
outer loop
vertex 40.67 -25.42 33.2
vertex 40.24 -27.27 4
vertex 38.58 -33.2 33.2
endloop
endfacet
facet normal -0.965 0.261 -0.002
outer loop
vertex 38.58 -33.2 33.2
vertex 40.24 -27.27 4
vertex 38.52 -33.64 4
endloop
endfacet
facet normal 0.336 -0.942 0
outer loop
vertex 42.5 35.3 4
vertex 41.66 35 33.2
vertex 41.66 35 4
endloop
endfacet
facet normal -0.253 0.967 -0.003
outer loop
vertex 43.15 32.87 4
vertex 42.5 32.7 4
vertex 42.27 32.72 33.2
endloop
endfacet
facet normal 0.707 0.707 -0.008
outer loop
vertex 42.27 32.72 33.2
vertex 41.5 33.16 4
vertex 41.22 33.77 33.2
endloop
endfacet
facet normal -0.997 0.082 0.004
outer loop
vertex 43.63 33.35 4
vertex 43.8 34 33.2
vertex 43.72 34.44 4
endloop
endfacet
facet normal 0.418 0.908 0.003
outer loop
vertex 41.5 33.16 4
vertex 42.27 32.72 33.2
vertex 42.5 32.7 4
endloop
endfacet
facet normal -0.771 -0.637 0.002
outer loop
vertex 43.72 34.44 4
vertex 43.34 35 33.2
vertex 43.15 35.13 4
endloop
endfacet
facet normal 0.336 -0.942 0
outer loop
vertex 42.5 35.3 4
vertex 42.5 35.3 33.2
vertex 41.66 35 33.2
endloop
endfacet
facet normal 0.827 -0.562 0
outer loop
vertex 41.66 35 4
vertex 41.66 35 33.2
vertex 41.28 34.44 33.2
endloop
endfacet
facet normal 0.827 -0.562 0
outer loop
vertex 41.66 35 4
vertex 41.28 34.44 33.2
vertex 41.28 34.44 4
endloop
endfacet
facet normal 0.996 -0.089 0
outer loop
vertex 41.28 34.44 4
vertex 41.28 34.44 33.2
vertex 41.22 33.77 4
endloop
endfacet
facet normal 0.909 0.417 -0
outer loop
vertex 41.22 33.77 4
vertex 41.22 33.77 33.2
vertex 41.5 33.16 4
endloop
endfacet
facet normal -0.707 0.707 0
outer loop
vertex 43.15 32.87 4
vertex 43.63 33.35 33.2
vertex 43.63 33.35 4
endloop
endfacet
facet normal -0.908 -0.418 -0.004
outer loop
vertex 43.72 34.44 4
vertex 43.8 34 33.2
vertex 43.34 35 33.2
endloop
endfacet
facet normal -0.253 -0.967 -0.003
outer loop
vertex 43.15 35.13 4
vertex 43.34 35 33.2
vertex 42.5 35.3 4
endloop
endfacet
facet normal -0.336 -0.942 0
outer loop
vertex 42.5 35.3 4
vertex 43.34 35 33.2
vertex 42.5 35.3 33.2
endloop
endfacet
facet normal 0.996 -0.089 0
outer loop
vertex 41.22 33.77 4
vertex 41.28 34.44 33.2
vertex 41.22 33.77 33.2
endloop
endfacet
facet normal -0.42 0.907 -0.008
outer loop
vertex 43.15 32.87 4
vertex 42.27 32.72 33.2
vertex 43.63 33.35 33.2
endloop
endfacet
facet normal -0.967 0.253 0
outer loop
vertex 43.63 33.35 4
vertex 43.63 33.35 33.2
vertex 43.8 34 33.2
endloop
endfacet
facet normal -0.336 -0.942 -0
outer loop
vertex 138.34 35 4
vertex 137.5 35.3 33.2
vertex 137.5 35.3 4
endloop
endfacet
facet normal 0.336 -0.942 0
outer loop
vertex 137.5 35.3 4
vertex 137.5 35.3 33.2
vertex 136.66 35 4
endloop
endfacet
facet normal 0.819 0.573 0.004
outer loop
vertex 136.85 32.87 4
vertex 136.22 33.77 4
vertex 136.37 33.35 33.2
endloop
endfacet
facet normal -0.336 0.942 0
outer loop
vertex 137.5 32.7 4
vertex 137.5 32.7 33.2
vertex 138.34 33 4
endloop
endfacet
facet normal -0.868 0.496 0.003
outer loop
vertex 138.34 33 4
vertex 138.63 33.35 33.2
vertex 138.78 33.77 4
endloop
endfacet
facet normal -0.967 0.253 -0.001
outer loop
vertex 138.8 34 33.2
vertex 138.78 33.77 4
vertex 138.63 33.35 33.2
endloop
endfacet
facet normal -0.253 0.967 0.003
outer loop
vertex 138.15 32.87 33.2
vertex 138.34 33 4
vertex 137.5 32.7 33.2
endloop
endfacet
facet normal 0.499 0.867 -0.006
outer loop
vertex 137.5 32.7 33.2
vertex 136.85 32.87 4
vertex 136.37 33.35 33.2
endloop
endfacet
facet normal -0.942 -0.337 0.003
outer loop
vertex 138.78 33.77 4
vertex 138.8 34 33.2
vertex 138.34 35 4
endloop
endfacet
facet normal -0.942 -0.336 0.003
outer loop
vertex 138.34 35 4
vertex 138.8 34 33.2
vertex 138.5 34.84 33.2
endloop
endfacet
facet normal 0.942 -0.337 0.006
outer loop
vertex 136.66 35 4
vertex 136.28 34.44 33.2
vertex 136.22 33.77 4
endloop
endfacet
facet normal 0.827 -0.562 0
outer loop
vertex 136.66 35 4
vertex 136.66 35 33.2
vertex 136.28 34.44 33.2
endloop
endfacet
facet normal 0.253 0.967 0
outer loop
vertex 137.5 32.7 4
vertex 136.85 32.87 4
vertex 137.5 32.7 33.2
endloop
endfacet
facet normal -0.418 -0.908 -0.003
outer loop
vertex 138.34 35 4
vertex 138.5 34.84 33.2
vertex 137.5 35.3 33.2
endloop
endfacet
facet normal 0.336 -0.942 0
outer loop
vertex 136.66 35 4
vertex 137.5 35.3 33.2
vertex 136.66 35 33.2
endloop
endfacet
facet normal 0.996 -0.089 0
outer loop
vertex 136.22 33.77 4
vertex 136.28 34.44 33.2
vertex 136.22 33.77 33.2
endloop
endfacet
facet normal 0.942 0.336 -0
outer loop
vertex 136.37 33.35 33.2
vertex 136.22 33.77 4
vertex 136.22 33.77 33.2
endloop
endfacet
facet normal -0.707 0.707 -0.001
outer loop
vertex 138.34 33 4
vertex 138.15 32.87 33.2
vertex 138.63 33.35 33.2
endloop
endfacet
facet normal 0.573 -0.819 0.004
outer loop
vertex 42.27 -32.72 4
vertex 41.85 -32.87 33.2
vertex 41.37 -33.35 4
endloop
endfacet
facet normal 0.997 -0.082 0
outer loop
vertex 41.37 -33.35 4
vertex 41.37 -33.35 33.2
vertex 41.28 -34.44 4
endloop
endfacet
facet normal 0.647 0.763 0.003
outer loop
vertex 41.28 -34.44 4
vertex 41.37 -34.65 33.2
vertex 42.27 -35.28 4
endloop
endfacet
facet normal -0.707 0.707 0.001
outer loop
vertex 43.15 -35.13 4
vertex 43.5 -34.84 33.2
vertex 43.63 -34.65 4
endloop
endfacet
facet normal 0.942 0.336 -0
outer loop
vertex 41.37 -34.65 33.2
vertex 41.28 -34.44 4
vertex 41.22 -34.23 33.2
endloop
endfacet
facet normal -0.908 -0.418 0.004
outer loop
vertex 43.8 -34 4
vertex 43.63 -33.35 33.2
vertex 43.34 -33 4
endloop
endfacet
facet normal -0.417 -0.909 -0
outer loop
vertex 43.34 -33 4
vertex 42.73 -32.72 33.2
vertex 42.73 -32.72 4
endloop
endfacet
facet normal -0 -1 0
outer loop
vertex 42.73 -32.72 4
vertex 42.73 -32.72 33.2
vertex 42.27 -32.72 4
endloop
endfacet
facet normal -0.967 0.253 -0.003
outer loop
vertex 43.63 -34.65 4
vertex 43.5 -34.84 33.2
vertex 43.8 -34 4
endloop
endfacet
facet normal 0.707 -0.707 0
outer loop
vertex 41.37 -33.35 4
vertex 41.85 -32.87 33.2
vertex 41.37 -33.35 33.2
endloop
endfacet
facet normal -0.168 0.986 0.003
outer loop
vertex 43.15 -35.13 4
vertex 42.27 -35.28 4
vertex 42.73 -35.28 33.2
endloop
endfacet
facet normal -0.496 0.868 -0.003
outer loop
vertex 43.15 -35.13 4
vertex 42.73 -35.28 33.2
vertex 43.5 -34.84 33.2
endloop
endfacet
facet normal 0.986 -0.168 0.003
outer loop
vertex 41.28 -34.44 4
vertex 41.37 -33.35 33.2
vertex 41.22 -34.23 33.2
endloop
endfacet
facet normal -0.573 -0.819 -0.004
outer loop
vertex 43.34 -33 4
vertex 43.63 -33.35 33.2
vertex 42.73 -32.72 33.2
endloop
endfacet
facet normal 0.168 -0.986 -0.003
outer loop
vertex 42.27 -32.72 4
vertex 42.73 -32.72 33.2
vertex 41.85 -32.87 33.2
endloop
endfacet
facet normal 0.637 0.771 0.003
outer loop
vertex 42.27 -35.28 4
vertex 41.37 -34.65 33.2
vertex 42.06 -35.22 33.2
endloop
endfacet
facet normal 0.089 0.996 -0.001
outer loop
vertex 42.27 -35.28 4
vertex 42.06 -35.22 33.2
vertex 42.73 -35.28 33.2
endloop
endfacet
facet normal -0.996 0.087 -0.008
outer loop
vertex 43.8 -34 4
vertex 43.5 -34.84 33.2
vertex 43.63 -33.35 33.2
endloop
endfacet
facet normal -0.996 -0.089 0.001
outer loop
vertex 138.78 -34.23 4
vertex 138.8 -34 33.2
vertex 138.72 -33.56 4
endloop
endfacet
facet normal -0.417 -0.909 0.001
outer loop
vertex 138.34 -33 4
vertex 138.15 -32.87 33.2
vertex 137.73 -32.72 4
endloop
endfacet
facet normal 0.986 -0.168 0
outer loop
vertex 136.37 -33.35 4
vertex 136.22 -34.23 33.2
vertex 136.22 -34.23 4
endloop
endfacet
facet normal -0.819 0.573 0.003
outer loop
vertex 138.15 -35.13 4
vertex 138.34 -35 33.2
vertex 138.78 -34.23 4
endloop
endfacet
facet normal -0.908 0.418 -0.003
outer loop
vertex 138.8 -34 33.2
vertex 138.78 -34.23 4
vertex 138.34 -35 33.2
endloop
endfacet
facet normal 0.417 -0.909 -0.001
outer loop
vertex 136.66 -33 33.2
vertex 136.85 -32.87 4
vertex 137.27 -32.72 33.2
endloop
endfacet
facet normal -0.638 -0.77 -0.001
outer loop
vertex 138.5 -33.16 33.2
vertex 138.15 -32.87 33.2
vertex 138.34 -33 4
endloop
endfacet
facet normal 0.168 -0.986 0.003
outer loop
vertex 137.73 -32.72 4
vertex 137.27 -32.72 33.2
vertex 136.85 -32.87 4
endloop
endfacet
facet normal 0.819 0.573 0.004
outer loop
vertex 136.22 -34.23 4
vertex 136.5 -34.84 33.2
vertex 136.85 -35.13 4
endloop
endfacet
facet normal 0 1 0.006
outer loop
vertex 136.85 -35.13 4
vertex 137.5 -35.3 33.2
vertex 138.15 -35.13 4
endloop
endfacet
facet normal -0.336 0.942 -0.002
outer loop
vertex 138.15 -35.13 4
vertex 137.5 -35.3 33.2
vertex 138.34 -35 33.2
endloop
endfacet
facet normal -0.827 -0.562 0.001
outer loop
vertex 138.72 -33.56 4
vertex 138.5 -33.16 33.2
vertex 138.34 -33 4
endloop
endfacet
facet normal 0.707 -0.707 0.001
outer loop
vertex 136.37 -33.35 4
vertex 136.85 -32.87 4
vertex 136.66 -33 33.2
endloop
endfacet
facet normal 0.942 -0.337 -0.005
outer loop
vertex 136.37 -33.35 4
vertex 136.66 -33 33.2
vertex 136.22 -34.23 33.2
endloop
endfacet
facet normal 0.909 0.417 -0
outer loop
vertex 136.22 -34.23 4
vertex 136.22 -34.23 33.2
vertex 136.5 -34.84 33.2
endloop
endfacet
facet normal 0.638 0.77 0
outer loop
vertex 136.85 -35.13 4
vertex 136.5 -34.84 33.2
vertex 136.85 -35.13 33.2
endloop
endfacet
facet normal -0.942 -0.336 -0.002
outer loop
vertex 138.8 -34 33.2
vertex 138.5 -33.16 33.2
vertex 138.72 -33.56 4
endloop
endfacet
facet normal -0.168 -0.986 -0.003
outer loop
vertex 137.73 -32.72 4
vertex 138.15 -32.87 33.2
vertex 137.27 -32.72 33.2
endloop
endfacet
facet normal 0.253 0.967 -0
outer loop
vertex 136.85 -35.13 4
vertex 136.85 -35.13 33.2
vertex 137.5 -35.3 33.2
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
facet normal 0 -1 0
outer loop
vertex 106.95 31 30.2
vertex 134.85 31 4
vertex 134.85 31 30.2
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 137.5 30 33.2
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
facet normal -0.076 0.995 0.057
outer loop
vertex 135.5 14.25 40.29
vertex 137.5 14.33 41.55
vertex 137.5 14.45 39.47
endloop
endfacet
facet normal 0.027 0.954 0.3
outer loop
vertex 135.5 14.25 40.29
vertex 137.5 14.45 39.47
vertex 135.5 14.63 39.08
endloop
endfacet
facet normal -0.036 0.823 0.567
outer loop
vertex 135.5 14.63 39.08
vertex 137.5 14.45 39.47
vertex 137.5 15.4 38.09
endloop
endfacet
facet normal 0.041 0.747 0.663
outer loop
vertex 135.5 14.63 39.08
vertex 137.5 15.4 38.09
vertex 135.5 15.74 37.83
endloop
endfacet
facet normal -0.024 0.516 0.857
outer loop
vertex 135.5 15.74 37.83
vertex 137.5 15.4 38.09
vertex 137.5 16.48 37.44
endloop
endfacet
facet normal 0.025 0.412 0.911
outer loop
vertex 135.5 15.74 37.83
vertex 137.5 16.48 37.44
vertex 135.5 16.89 37.31
endloop
endfacet
facet normal -0.039 0.125 0.991
outer loop
vertex 135.5 16.89 37.31
vertex 137.5 16.48 37.44
vertex 137.5 18.15 37.23
endloop
endfacet
facet normal 0.04 0 0.999
outer loop
vertex 135.5 16.89 37.31
vertex 137.5 18.15 37.23
vertex 135.5 18.56 37.31
endloop
endfacet
facet normal -0.036 -0.359 0.933
outer loop
vertex 135.5 18.56 37.31
vertex 137.5 18.15 37.23
vertex 137.5 19.71 37.83
endloop
endfacet
facet normal 0.036 -0.463 0.885
outer loop
vertex 135.5 18.56 37.31
vertex 137.5 19.71 37.83
vertex 135.5 20.05 38.09
endloop
endfacet
facet normal -0.041 -0.747 0.663
outer loop
vertex 135.5 20.05 38.09
vertex 137.5 19.71 37.83
vertex 137.5 20.82 39.08
endloop
endfacet
facet normal 0 -0.789 0.614
outer loop
vertex 135.5 20.05 38.09
vertex 137.5 20.82 39.08
vertex 135.5 20.82 39.08
endloop
endfacet
facet normal 0 -0.954 0.3
outer loop
vertex 135.5 20.82 39.08
vertex 137.5 20.82 39.08
vertex 137.5 21.2 40.29
endloop
endfacet
facet normal 0.076 -0.98 0.182
outer loop
vertex 135.5 20.82 39.08
vertex 137.5 21.2 40.29
vertex 135.5 21.2 41.13
endloop
endfacet
facet normal -0.076 -0.98 -0.182
outer loop
vertex 135.5 21.2 41.13
vertex 137.5 21.2 40.29
vertex 137.5 20.82 42.34
endloop
endfacet
facet normal 0.076 -0.908 -0.411
outer loop
vertex 135.5 21.2 41.13
vertex 137.5 20.82 42.34
vertex 135.5 20.34 43.03
endloop
endfacet
facet normal -0.074 -0.705 -0.705
outer loop
vertex 135.5 20.34 43.03
vertex 137.5 20.82 42.34
vertex 137.5 19.35 43.81
endloop
endfacet
facet normal 0.038 -0.569 -0.821
outer loop
vertex 135.5 20.34 43.03
vertex 137.5 19.35 43.81
vertex 135.5 18.97 43.98
endloop
endfacet
facet normal -0.025 -0.295 -0.955
outer loop
vertex 135.5 18.97 43.98
vertex 137.5 19.35 43.81
vertex 137.5 18.15 44.18
endloop
endfacet
facet normal 0.1 0 -0.995
outer loop
vertex 135.5 18.97 43.98
vertex 137.5 18.15 44.18
vertex 135.5 16.48 43.98
endloop
endfacet
facet normal -0.05 0.177 -0.983
outer loop
vertex 135.5 16.48 43.98
vertex 137.5 18.15 44.18
vertex 137.5 16.1 43.81
endloop
endfacet
facet normal 0.013 0.466 -0.885
outer loop
vertex 135.5 16.48 43.98
vertex 137.5 16.1 43.81
vertex 135.5 15.74 43.59
endloop
endfacet
facet normal -0.025 0.619 -0.785
outer loop
vertex 135.5 15.74 43.59
vertex 137.5 16.1 43.81
vertex 137.5 15.11 43.03
endloop
endfacet
facet normal 0.074 0.784 -0.617
outer loop
vertex 135.5 15.74 43.59
vertex 137.5 15.11 43.03
vertex 135.5 14.45 41.95
endloop
endfacet
facet normal -0.04 0.884 -0.466
outer loop
vertex 135.5 14.45 41.95
vertex 137.5 15.11 43.03
vertex 137.5 14.33 41.55
endloop
endfacet
facet normal 0.036 0.992 -0.12
outer loop
vertex 135.5 14.45 41.95
vertex 137.5 14.33 41.55
vertex 135.5 14.25 40.29
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 43.8 34 48.2
vertex 49.22 36.26 48.2
vertex 43.5 34.84 48.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 43.5 34.84 48.2
vertex 49.22 36.26 48.2
vertex 43.3 37.92 48.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 43.5 34.84 48.2
vertex 43.3 37.92 48.2
vertex 42.73 35.28 48.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 42.73 35.28 48.2
vertex 43.3 37.92 48.2
vertex 41.99 37.97 48.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 49.22 36.26 48.2
vertex 43.8 34 48.2
vertex 45.15 31 48.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 45.15 31 48.2
vertex 43.8 34 48.2
vertex 43.63 33.35 48.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 43.63 33.35 48.2
vertex 42.94 32.78 48.2
vertex 45.15 31 48.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 45.15 31 48.2
vertex 42.94 32.78 48.2
vertex 44.5 30.54 48.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 44.5 30.54 48.2
vertex 42.94 32.78 48.2
vertex 41.85 32.87 48.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 44.5 30.54 48.2
vertex 41.85 32.87 48.2
vertex 38.58 33.2 48.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 44.5 30.54 48.2
vertex 38.58 33.2 48.2
vertex 40.24 27.27 48.2
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex 38.58 33.2 48.2
vertex 41.85 32.87 48.2
vertex 41.28 33.56 48.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 38.58 33.2 48.2
vertex 41.28 33.56 48.2
vertex 38.53 34.51 48.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 38.53 34.51 48.2
vertex 41.28 33.56 48.2
vertex 41.5 34.84 48.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 38.53 34.51 48.2
vertex 41.5 34.84 48.2
vertex 38.91 35.76 48.2
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex 38.91 35.76 48.2
vertex 41.5 34.84 48.2
vertex 39.38 36.5 48.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 39.38 36.5 48.2
vertex 41.5 34.84 48.2
vertex 42.06 35.22 48.2
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex 39.38 36.5 48.2
vertex 42.06 35.22 48.2
vertex 40.35 37.38 48.2
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex 40.35 37.38 48.2
vertex 42.06 35.22 48.2
vertex 41.99 37.97 48.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 41.99 37.97 48.2
vertex 42.06 35.22 48.2
vertex 42.73 35.28 48.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 138.78 33.77 48.2
vertex 141.26 32.64 48.2
vertex 141.29 35.27 48.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 138.78 33.77 48.2
vertex 141.29 35.27 48.2
vertex 138.63 34.65 48.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 138.63 34.65 48.2
vertex 141.29 35.27 48.2
vertex 140.67 36.44 48.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 138.63 34.65 48.2
vertex 140.67 36.44 48.2
vertex 137.73 35.28 48.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 137.73 35.28 48.2
vertex 140.67 36.44 48.2
vertex 139.69 37.34 48.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 141.26 32.64 48.2
vertex 138.78 33.77 48.2
vertex 138.63 33.35 48.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 141.26 32.64 48.2
vertex 138.63 33.35 48.2
vertex 140.31 31.15 48.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 140.31 31.15 48.2
vertex 138.63 33.35 48.2
vertex 137.94 32.78 48.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 140.31 31.15 48.2
vertex 137.94 32.78 48.2
vertex 139.22 30.39 48.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 139.22 30.39 48.2
vertex 137.94 32.78 48.2
vertex 137.5 30 48.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 137.5 30 48.2
vertex 137.94 32.78 48.2
vertex 135.5 30.54 48.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 135.5 30.54 48.2
vertex 137.94 32.78 48.2
vertex 136.85 32.87 48.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 135.5 30.54 48.2
vertex 136.85 32.87 48.2
vertex 134.85 31 48.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 134.85 31 48.2
vertex 136.85 32.87 48.2
vertex 136.28 33.56 48.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 134.85 31 48.2
vertex 136.28 33.56 48.2
vertex 132.62 36.73 48.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 134.85 31 48.2
vertex 132.62 36.73 48.2
vertex 127.05 35.45 48.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 136.28 33.56 48.2
vertex 136.28 34.44 48.2
vertex 132.62 36.73 48.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 132.62 36.73 48.2
vertex 136.28 34.44 48.2
vertex 136.71 37.92 48.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 136.71 37.92 48.2
vertex 136.28 34.44 48.2
vertex 136.5 34.84 48.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 136.71 37.92 48.2
vertex 136.5 34.84 48.2
vertex 137.73 35.28 48.2
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex 136.71 37.92 48.2
vertex 137.73 35.28 48.2
vertex 137.6 38 48.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 137.6 38 48.2
vertex 137.73 35.28 48.2
vertex 138.9 37.75 48.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 138.9 37.75 48.2
vertex 137.73 35.28 48.2
vertex 139.69 37.34 48.2
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex 43.72 -34.44 48.2
vertex 47.38 -36.73 48.2
vertex 43.72 -33.56 48.2
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex 43.72 -33.56 48.2
vertex 47.38 -36.73 48.2
vertex 45.15 -31 48.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 43.72 -33.56 48.2
vertex 45.15 -31 48.2
vertex 43.34 -33 48.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 43.34 -33 48.2
vertex 45.15 -31 48.2
vertex 42.73 -32.72 48.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 42.73 -32.72 48.2
vertex 45.15 -31 48.2
vertex 44.5 -30.54 48.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 47.38 -36.73 48.2
vertex 43.72 -34.44 48.2
vertex 43.3 -37.92 48.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 43.3 -37.92 48.2
vertex 43.72 -34.44 48.2
vertex 43.15 -35.13 48.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 43.3 -37.92 48.2
vertex 43.15 -35.13 48.2
vertex 42.27 -35.28 48.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 43.3 -37.92 48.2
vertex 42.27 -35.28 48.2
vertex 42.42 -38 48.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 42.42 -38 48.2
vertex 42.27 -35.28 48.2
vertex 41.14 -37.76 48.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 41.14 -37.76 48.2
vertex 42.27 -35.28 48.2
vertex 40 -37.12 48.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 40 -37.12 48.2
vertex 42.27 -35.28 48.2
vertex 41.66 -35 48.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 40 -37.12 48.2
vertex 41.66 -35 48.2
vertex 38.91 -35.76 48.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 38.91 -35.76 48.2
vertex 41.66 -35 48.2
vertex 41.22 -34.23 48.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 38.91 -35.76 48.2
vertex 41.22 -34.23 48.2
vertex 38.5 -34.07 48.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 38.5 -34.07 48.2
vertex 41.22 -34.23 48.2
vertex 41.22 -33.77 48.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 38.5 -34.07 48.2
vertex 41.22 -33.77 48.2
vertex 41.5 -33.16 48.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 38.5 -34.07 48.2
vertex 41.5 -33.16 48.2
vertex 39.77 -29.12 48.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 39.77 -29.12 48.2
vertex 41.5 -33.16 48.2
vertex 42.06 -32.78 48.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 39.77 -29.12 48.2
vertex 42.06 -32.78 48.2
vertex 44.5 -30.54 48.2
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex 39.77 -29.12 48.2
vertex 44.5 -30.54 48.2
vertex 41.39 -21.67 48.2
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex 41.39 -21.67 48.2
vertex 44.5 -30.54 48.2
vertex 42.3 -14.1 48.2
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex 42.3 -14.1 48.2
vertex 44.5 -30.54 48.2
vertex 42.48 10.29 48.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 42.48 10.29 48.2
vertex 44.5 -30.54 48.2
vertex 44.5 30.54 48.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 42.48 10.29 48.2
vertex 44.5 30.54 48.2
vertex 42.3 14.1 48.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 42.3 14.1 48.2
vertex 44.5 30.54 48.2
vertex 41.68 19.79 48.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 41.68 19.79 48.2
vertex 44.5 30.54 48.2
vertex 40.24 27.27 48.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 42.06 -32.78 48.2
vertex 42.73 -32.72 48.2
vertex 44.5 -30.54 48.2
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex 138.8 -34 48.2
vertex 141.41 -34.84 48.2
vertex 138.5 -33.16 48.2
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex 138.5 -33.16 48.2
vertex 141.41 -34.84 48.2
vertex 141.09 -32.23 48.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 141.41 -34.84 48.2
vertex 138.8 -34 48.2
vertex 138.63 -34.65 48.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 141.41 -34.84 48.2
vertex 138.63 -34.65 48.2
vertex 140.92 -36.07 48.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 140.92 -36.07 48.2
vertex 138.63 -34.65 48.2
vertex 137.73 -35.28 48.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 140.92 -36.07 48.2
vertex 137.73 -35.28 48.2
vertex 140.05 -37.08 48.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 140.05 -37.08 48.2
vertex 137.73 -35.28 48.2
vertex 139.31 -37.57 48.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 139.31 -37.57 48.2
vertex 137.73 -35.28 48.2
vertex 137.6 -38 48.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 137.6 -38 48.2
vertex 137.73 -35.28 48.2
vertex 136.71 -37.92 48.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 136.71 -37.92 48.2
vertex 137.73 -35.28 48.2
vertex 137.06 -35.22 48.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 136.71 -37.92 48.2
vertex 137.06 -35.22 48.2
vertex 136.37 -34.65 48.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 136.71 -37.92 48.2
vertex 136.37 -34.65 48.2
vertex 130.77 -36.26 48.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 136.37 -34.65 48.2
vertex 136.28 -33.56 48.2
vertex 130.77 -36.26 48.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 130.77 -36.26 48.2
vertex 136.28 -33.56 48.2
vertex 134.85 -31 48.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 134.85 -31 48.2
vertex 136.28 -33.56 48.2
vertex 136.85 -32.87 48.2
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex 134.85 -31 48.2
vertex 136.85 -32.87 48.2
vertex 135.5 -30.54 48.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 135.5 -30.54 48.2
vertex 136.85 -32.87 48.2
vertex 137.94 -32.78 48.2
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex 135.5 -30.54 48.2
vertex 137.94 -32.78 48.2
vertex 137.5 -30 48.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 137.5 -30 48.2
vertex 137.94 -32.78 48.2
vertex 138.81 -30.22 48.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 138.81 -30.22 48.2
vertex 137.94 -32.78 48.2
vertex 140.31 -31.15 48.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 140.31 -31.15 48.2
vertex 137.94 -32.78 48.2
vertex 138.5 -33.16 48.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 140.31 -31.15 48.2
vertex 138.5 -33.16 48.2
vertex 141.09 -32.23 48.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 45.15 -31 48.2
vertex 115.7 -34.09 48.2
vertex 134.85 -31 48.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 134.85 31 48.2
vertex 62.4 34.2 48.2
vertex 45.15 31 48.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 135.5 30.54 48.2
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
vertex 134.85 31 48.2
vertex 127.05 35.45 48.2
vertex 119.5 34.36 48.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 119.5 34.36 48.2
vertex 113.79 34.02 48.2
vertex 134.85 31 48.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 113.79 34.02 48.2
vertex 62.4 34.2 48.2
vertex 134.85 31 48.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 45.15 31 48.2
vertex 62.4 34.2 48.2
vertex 56.71 34.82 48.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 45.15 31 48.2
vertex 56.71 34.82 48.2
vertex 49.22 36.26 48.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 47.38 -36.73 48.2
vertex 52.95 -35.45 48.2
vertex 45.15 -31 48.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 52.95 -35.45 48.2
vertex 56.71 -34.82 48.2
vertex 45.15 -31 48.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 45.15 -31 48.2
vertex 56.71 -34.82 48.2
vertex 62.4 -34.2 48.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 45.15 -31 48.2
vertex 62.4 -34.2 48.2
vertex 66.21 -34.02 48.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 45.15 -31 48.2
vertex 66.21 -34.02 48.2
vertex 115.7 -34.09 48.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 134.85 -31 48.2
vertex 115.7 -34.09 48.2
vertex 121.4 -34.57 48.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 134.85 -31 48.2
vertex 121.4 -34.57 48.2
vertex 125.17 -35.11 48.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 125.17 -35.11 48.2
vertex 130.77 -36.26 48.2
vertex 134.85 -31 48.2
endloop
endfacet
facet normal -1 -0.017 -0.006
outer loop
vertex 38.5 -34.07 48.2
vertex 38.58 -33.2 33.2
vertex 38.61 -34.94 33.2
endloop
endfacet
facet normal -0.972 -0.236 0.007
outer loop
vertex 38.5 -34.07 48.2
vertex 38.61 -34.94 33.2
vertex 38.91 -35.76 48.2
endloop
endfacet
facet normal -0.939 -0.344 0
outer loop
vertex 38.91 -35.76 48.2
vertex 38.61 -34.94 33.2
vertex 38.91 -35.76 33.2
endloop
endfacet
facet normal -0.78 -0.625 -0
outer loop
vertex 38.91 -35.76 48.2
vertex 38.91 -35.76 33.2
vertex 40 -37.12 48.2
endloop
endfacet
facet normal -0.78 -0.625 0
outer loop
vertex 40 -37.12 48.2
vertex 38.91 -35.76 33.2
vertex 40 -37.12 33.2
endloop
endfacet
facet normal -0.536 -0.844 -0
outer loop
vertex 40 -37.12 48.2
vertex 40 -37.12 33.2
vertex 40.74 -37.59 33.2
endloop
endfacet
facet normal -0.49 -0.872 0.003
outer loop
vertex 40 -37.12 48.2
vertex 40.74 -37.59 33.2
vertex 41.14 -37.76 48.2
endloop
endfacet
facet normal -0.291 -0.957 -0.003
outer loop
vertex 41.14 -37.76 48.2
vertex 40.74 -37.59 33.2
vertex 41.99 -37.97 33.2
endloop
endfacet
facet normal -0.184 -0.983 0.003
outer loop
vertex 41.14 -37.76 48.2
vertex 41.99 -37.97 33.2
vertex 42.42 -38 48.2
endloop
endfacet
facet normal 0.038 -0.999 -0.003
outer loop
vertex 42.42 -38 48.2
vertex 41.99 -37.97 33.2
vertex 43.3 -37.92 33.2
endloop
endfacet
facet normal 0.091 -0.996 0
outer loop
vertex 42.42 -38 48.2
vertex 43.3 -37.92 33.2
vertex 43.3 -37.92 48.2
endloop
endfacet
facet normal -0.969 0.249 0.009
outer loop
vertex 38.58 -33.2 33.2
vertex 38.5 -34.07 48.2
vertex 39.77 -29.12 48.2
endloop
endfacet
facet normal -0.969 0.248 0.009
outer loop
vertex 38.58 -33.2 33.2
vertex 39.77 -29.12 48.2
vertex 41.05 -23.55 33.2
endloop
endfacet
facet normal -0.977 0.212 -0.004
outer loop
vertex 41.05 -23.55 33.2
vertex 39.77 -29.12 48.2
vertex 41.39 -21.67 48.2
endloop
endfacet
facet normal -0.99 0.143 0.005
outer loop
vertex 41.05 -23.55 33.2
vertex 41.39 -21.67 48.2
vertex 42.14 -16 33.2
endloop
endfacet
facet normal -0.993 0.119 -0.005
outer loop
vertex 42.14 -16 33.2
vertex 41.39 -21.67 48.2
vertex 42.3 -14.1 48.2
endloop
endfacet
facet normal -0.998 0.059 0.003
outer loop
vertex 42.14 -16 33.2
vertex 42.3 -14.1 48.2
vertex 42.48 -10.29 33.2
endloop
endfacet
facet normal -1 0.007 -0.01
outer loop
vertex 42.3 -14.1 48.2
vertex 42.48 10.29 48.2
vertex 42.48 -10.29 33.2
endloop
endfacet
facet normal -1 -0.003 0.004
outer loop
vertex 42.48 -10.29 33.2
vertex 42.48 10.29 48.2
vertex 42.41 12.2 33.2
endloop
endfacet
facet normal -0.999 -0.047 -0.001
outer loop
vertex 42.41 12.2 33.2
vertex 42.48 10.29 48.2
vertex 42.3 14.1 48.2
endloop
endfacet
facet normal -0.995 -0.096 0.005
outer loop
vertex 42.41 12.2 33.2
vertex 42.3 14.1 48.2
vertex 41.68 19.79 33.2
endloop
endfacet
facet normal -0.994 -0.108 0
outer loop
vertex 41.68 19.79 33.2
vertex 42.3 14.1 48.2
vertex 41.68 19.79 48.2
endloop
endfacet
facet normal -0.984 -0.177 0
outer loop
vertex 41.68 19.79 33.2
vertex 41.68 19.79 48.2
vertex 40.67 25.42 33.2
endloop
endfacet
facet normal -0.982 -0.189 -0.005
outer loop
vertex 40.67 25.42 33.2
vertex 41.68 19.79 48.2
vertex 40.24 27.27 48.2
endloop
endfacet
facet normal -0.966 -0.259 0.004
outer loop
vertex 40.67 25.42 33.2
vertex 40.24 27.27 48.2
vertex 38.58 33.2 33.2
endloop
endfacet
facet normal -0.963 -0.27 0
outer loop
vertex 38.58 33.2 33.2
vertex 40.24 27.27 48.2
vertex 38.58 33.2 48.2
endloop
endfacet
facet normal -0.672 0.741 0
outer loop
vertex 40.35 37.38 33.2
vertex 39.38 36.5 48.2
vertex 40.35 37.38 48.2
endloop
endfacet
facet normal -0.339 0.941 0
outer loop
vertex 40.35 37.38 33.2
vertex 40.35 37.38 48.2
vertex 41.99 37.97 48.2
endloop
endfacet
facet normal 0.267 0.964 -0.004
outer loop
vertex 43.3 37.92 48.2
vertex 47.38 36.73 33.2
vertex 42.86 37.98 33.2
endloop
endfacet
facet normal 0.038 0.999 0.003
outer loop
vertex 43.3 37.92 48.2
vertex 42.86 37.98 33.2
vertex 41.99 37.97 48.2
endloop
endfacet
facet normal -0.232 0.973 -0.013
outer loop
vertex 41.99 37.97 48.2
vertex 42.86 37.98 33.2
vertex 40.35 37.38 33.2
endloop
endfacet
facet normal -0.707 0.707 -0.004
outer loop
vertex 39.38 36.5 48.2
vertex 40.35 37.38 33.2
vertex 39.12 36.15 33.2
endloop
endfacet
facet normal -0.844 0.536 0.002
outer loop
vertex 39.38 36.5 48.2
vertex 39.12 36.15 33.2
vertex 38.91 35.76 48.2
endloop
endfacet
facet normal -0.901 0.433 -0.001
outer loop
vertex 38.91 35.76 48.2
vertex 39.12 36.15 33.2
vertex 38.74 35.36 33.2
endloop
endfacet
facet normal -0.957 0.291 0.003
outer loop
vertex 38.91 35.76 48.2
vertex 38.74 35.36 33.2
vertex 38.53 34.51 48.2
endloop
endfacet
facet normal -0.997 0.074 -0.01
outer loop
vertex 38.53 34.51 48.2
vertex 38.74 35.36 33.2
vertex 38.58 33.2 33.2
endloop
endfacet
facet normal -0.999 -0.038 0
outer loop
vertex 38.53 34.51 48.2
vertex 38.58 33.2 33.2
vertex 38.58 33.2 48.2
endloop
endfacet
facet normal 0.27 0.963 -0.003
outer loop
vertex 47.38 36.73 33.2
vertex 43.3 37.92 48.2
vertex 49.22 36.26 48.2
endloop
endfacet
facet normal 0.236 0.972 0.001
outer loop
vertex 47.38 36.73 33.2
vertex 49.22 36.26 48.2
vertex 51.08 35.83 33.2
endloop
endfacet
facet normal 0.165 0.986 -0.008
outer loop
vertex 51.08 35.83 33.2
vertex 49.22 36.26 48.2
vertex 58.6 34.57 33.2
endloop
endfacet
facet normal 0.189 0.982 0.007
outer loop
vertex 58.6 34.57 33.2
vertex 49.22 36.26 48.2
vertex 56.71 34.82 48.2
endloop
endfacet
facet normal 0.108 0.994 -0.003
outer loop
vertex 58.6 34.57 33.2
vertex 56.71 34.82 48.2
vertex 62.4 34.2 48.2
endloop
endfacet
facet normal 0.084 0.996 0.003
outer loop
vertex 58.6 34.57 33.2
vertex 62.4 34.2 48.2
vertex 64.3 34.09 33.2
endloop
endfacet
facet normal 0.004 1 -0.007
outer loop
vertex 62.4 34.2 48.2
vertex 113.79 34.02 48.2
vertex 64.3 34.09 33.2
endloop
endfacet
facet normal 0.002 1 -0.002
outer loop
vertex 64.3 34.09 33.2
vertex 113.79 34.02 48.2
vertex 111.89 34 33.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 45.15 31 33.2
vertex 111.89 34 33.2
vertex 134.85 31 33.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 134.85 31 33.2
vertex 111.89 34 33.2
vertex 117.6 34.2 33.2
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 45.15 31 33.2
vertex 44.5 30.54 33.2
vertex 42.94 32.78 33.2
endloop
endfacet
facet normal -0 -0 -1
outer loop
vertex 42.94 32.78 33.2
vertex 44.5 30.54 33.2
vertex 42.06 32.78 33.2
endloop
endfacet
facet normal -0 -0 -1
outer loop
vertex 42.06 32.78 33.2
vertex 44.5 30.54 33.2
vertex 38.58 33.2 33.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 42.06 32.78 33.2
vertex 38.58 33.2 33.2
vertex 41.37 33.35 33.2
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 41.37 33.35 33.2
vertex 38.58 33.2 33.2
vertex 41.22 34.23 33.2
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 41.22 34.23 33.2
vertex 38.58 33.2 33.2
vertex 38.74 35.36 33.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 41.22 34.23 33.2
vertex 38.74 35.36 33.2
vertex 41.5 34.84 33.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 41.5 34.84 33.2
vertex 38.74 35.36 33.2
vertex 39.12 36.15 33.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 44.5 -30.54 33.2
vertex 42.41 12.2 33.2
vertex 44.5 30.54 33.2
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 44.5 -30.54 33.2
vertex 43.15 -32.87 33.2
vertex 42.5 -32.7 33.2
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 44.5 -30.54 33.2
vertex 45.15 -31 33.2
vertex 43.15 -32.87 33.2
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 43.15 -32.87 33.2
vertex 45.15 -31 33.2
vertex 43.72 -33.56 33.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 43.72 -33.56 33.2
vertex 45.15 -31 33.2
vertex 47.38 -36.73 33.2
endloop
endfacet
facet normal -0 -0 -1
outer loop
vertex 43.72 -33.56 33.2
vertex 47.38 -36.73 33.2
vertex 43.72 -34.44 33.2
endloop
endfacet
facet normal -0 -0 -1
outer loop
vertex 43.72 -34.44 33.2
vertex 47.38 -36.73 33.2
vertex 43.15 -35.13 33.2
endloop
endfacet
facet normal -0 -0 -1
outer loop
vertex 43.15 -35.13 33.2
vertex 47.38 -36.73 33.2
vertex 42.73 -35.28 33.2
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 42.73 -35.28 33.2
vertex 47.38 -36.73 33.2
vertex 43.3 -37.92 33.2
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 134.85 -31 33.2
vertex 64.3 -34.09 33.2
vertex 45.15 -31 33.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 134.85 -31 33.2
vertex 135.5 -30.54 33.2
vertex 136.85 -32.87 33.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 136.85 -32.87 33.2
vertex 135.5 -30.54 33.2
vertex 137.5 -32.7 33.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 137.5 -32.7 33.2
vertex 135.5 -30.54 33.2
vertex 137.5 -30 33.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 137.5 -32.7 33.2
vertex 137.5 -30 33.2
vertex 138.81 -30.22 33.2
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
vertex 135.5 30.54 33.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 137.5 30 33.2
vertex 135.5 30.54 33.2
vertex 136.85 32.87 33.2
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 136.85 32.87 33.2
vertex 135.5 30.54 33.2
vertex 134.85 31 33.2
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 136.85 32.87 33.2
vertex 134.85 31 33.2
vertex 136.22 34.23 33.2
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 136.22 34.23 33.2
vertex 134.85 31 33.2
vertex 128.92 35.83 33.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 136.22 34.23 33.2
vertex 128.92 35.83 33.2
vertex 137.15 37.98 33.2
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 136.22 34.23 33.2
vertex 137.15 37.98 33.2
vertex 136.85 35.13 33.2
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 43.78 34.23 33.2
vertex 47.38 36.73 33.2
vertex 43.72 33.56 33.2
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 43.72 33.56 33.2
vertex 47.38 36.73 33.2
vertex 45.15 31 33.2
endloop
endfacet
facet normal -0 -0 -1
outer loop
vertex 43.72 33.56 33.2
vertex 45.15 31 33.2
vertex 42.94 32.78 33.2
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 47.38 36.73 33.2
vertex 43.78 34.23 33.2
vertex 43.34 35 33.2
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 47.38 36.73 33.2
vertex 43.34 35 33.2
vertex 42.73 35.28 33.2
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 47.38 36.73 33.2
vertex 42.73 35.28 33.2
vertex 42.86 37.98 33.2
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 42.86 37.98 33.2
vertex 42.73 35.28 33.2
vertex 40.35 37.38 33.2
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 40.35 37.38 33.2
vertex 42.73 35.28 33.2
vertex 41.85 35.13 33.2
endloop
endfacet
facet normal -0 -0 -1
outer loop
vertex 40.35 37.38 33.2
vertex 41.85 35.13 33.2
vertex 39.12 36.15 33.2
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 39.12 36.15 33.2
vertex 41.85 35.13 33.2
vertex 41.5 34.84 33.2
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 138.72 33.56 33.2
vertex 141.5 33.95 33.2
vertex 141.26 32.64 33.2
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 138.72 33.56 33.2
vertex 141.26 32.64 33.2
vertex 140.61 31.48 33.2
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 141.5 33.95 33.2
vertex 138.72 33.56 33.2
vertex 138.72 34.44 33.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 141.5 33.95 33.2
vertex 138.72 34.44 33.2
vertex 140.67 36.44 33.2
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 140.67 36.44 33.2
vertex 138.72 34.44 33.2
vertex 137.94 35.22 33.2
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 140.67 36.44 33.2
vertex 137.94 35.22 33.2
vertex 139.69 37.34 33.2
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 139.69 37.34 33.2
vertex 137.94 35.22 33.2
vertex 138.9 37.75 33.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 138.9 37.75 33.2
vertex 137.94 35.22 33.2
vertex 136.85 35.13 33.2
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 138.9 37.75 33.2
vertex 136.85 35.13 33.2
vertex 137.15 37.98 33.2
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 136.85 32.87 33.2
vertex 137.94 32.78 33.2
vertex 137.5 30 33.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 137.5 30 33.2
vertex 137.94 32.78 33.2
vertex 139.22 30.39 33.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 139.22 30.39 33.2
vertex 137.94 32.78 33.2
vertex 140.61 31.48 33.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 140.61 31.48 33.2
vertex 137.94 32.78 33.2
vertex 138.72 33.56 33.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 44.5 -30.54 33.2
vertex 42.5 -32.7 33.2
vertex 38.58 -33.2 33.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 42.5 -32.7 33.2
vertex 41.85 -32.87 33.2
vertex 38.58 -33.2 33.2
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 38.58 -33.2 33.2
vertex 41.85 -32.87 33.2
vertex 41.22 -33.77 33.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 38.58 -33.2 33.2
vertex 41.22 -33.77 33.2
vertex 41.37 -34.65 33.2
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 38.58 -33.2 33.2
vertex 41.37 -34.65 33.2
vertex 38.61 -34.94 33.2
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 38.61 -34.94 33.2
vertex 41.37 -34.65 33.2
vertex 38.91 -35.76 33.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 38.91 -35.76 33.2
vertex 41.37 -34.65 33.2
vertex 41.85 -35.13 33.2
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 38.91 -35.76 33.2
vertex 41.85 -35.13 33.2
vertex 40 -37.12 33.2
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 40 -37.12 33.2
vertex 41.85 -35.13 33.2
vertex 40.74 -37.59 33.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 40.74 -37.59 33.2
vertex 41.85 -35.13 33.2
vertex 42.73 -35.28 33.2
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 40.74 -37.59 33.2
vertex 42.73 -35.28 33.2
vertex 41.99 -37.97 33.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 41.99 -37.97 33.2
vertex 42.73 -35.28 33.2
vertex 43.3 -37.92 33.2
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 138.78 -33.77 33.2
vertex 141.48 -34.4 33.2
vertex 138.5 -34.84 33.2
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 138.5 -34.84 33.2
vertex 141.48 -34.4 33.2
vertex 141.13 -35.68 33.2
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 138.5 -34.84 33.2
vertex 141.13 -35.68 33.2
vertex 140.38 -36.78 33.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 141.48 -34.4 33.2
vertex 138.78 -33.77 33.2
vertex 141.39 -33.07 33.2
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 141.39 -33.07 33.2
vertex 138.78 -33.77 33.2
vertex 138.15 -32.87 33.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 141.39 -33.07 33.2
vertex 138.15 -32.87 33.2
vertex 141.09 -32.23 33.2
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 141.09 -32.23 33.2
vertex 138.15 -32.87 33.2
vertex 140.31 -31.15 33.2
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 140.31 -31.15 33.2
vertex 138.15 -32.87 33.2
vertex 137.5 -32.7 33.2
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 140.31 -31.15 33.2
vertex 137.5 -32.7 33.2
vertex 138.81 -30.22 33.2
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 136.85 -32.87 33.2
vertex 136.5 -33.16 33.2
vertex 134.85 -31 33.2
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 136.5 -33.16 33.2
vertex 136.22 -33.77 33.2
vertex 134.85 -31 33.2
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 134.85 -31 33.2
vertex 136.22 -33.77 33.2
vertex 132.62 -36.73 33.2
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 134.85 -31 33.2
vertex 132.62 -36.73 33.2
vertex 127.05 -35.45 33.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 132.62 -36.73 33.2
vertex 136.22 -33.77 33.2
vertex 136.71 -37.92 33.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 136.71 -37.92 33.2
vertex 136.22 -33.77 33.2
vertex 136.5 -34.84 33.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 136.71 -37.92 33.2
vertex 136.5 -34.84 33.2
vertex 137.73 -35.28 33.2
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 136.71 -37.92 33.2
vertex 137.73 -35.28 33.2
vertex 137.6 -38 33.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 137.6 -38 33.2
vertex 137.73 -35.28 33.2
vertex 138.9 -37.75 33.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 138.9 -37.75 33.2
vertex 137.73 -35.28 33.2
vertex 140.38 -36.78 33.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 140.38 -36.78 33.2
vertex 137.73 -35.28 33.2
vertex 138.5 -34.84 33.2
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 134.85 -31 33.2
vertex 127.05 -35.45 33.2
vertex 119.5 -34.36 33.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 119.5 -34.36 33.2
vertex 113.79 -34.02 33.2
vertex 134.85 -31 33.2
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 113.79 -34.02 33.2
vertex 64.3 -34.09 33.2
vertex 134.85 -31 33.2
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 45.15 -31 33.2
vertex 64.3 -34.09 33.2
vertex 58.6 -34.57 33.2
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 45.15 -31 33.2
vertex 58.6 -34.57 33.2
vertex 54.83 -35.11 33.2
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 54.83 -35.11 33.2
vertex 47.38 -36.73 33.2
vertex 45.15 -31 33.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 38.58 -33.2 33.2
vertex 41.05 -23.55 33.2
vertex 44.5 -30.54 33.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 44.5 -30.54 33.2
vertex 41.05 -23.55 33.2
vertex 42.14 -16 33.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 44.5 -30.54 33.2
vertex 42.14 -16 33.2
vertex 42.48 -10.29 33.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 44.5 -30.54 33.2
vertex 42.48 -10.29 33.2
vertex 42.41 12.2 33.2
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 44.5 30.54 33.2
vertex 42.41 12.2 33.2
vertex 41.68 19.79 33.2
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 44.5 30.54 33.2
vertex 41.68 19.79 33.2
vertex 40.67 25.42 33.2
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 44.5 30.54 33.2
vertex 40.67 25.42 33.2
vertex 38.58 33.2 33.2
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 47.38 36.73 33.2
vertex 51.08 35.83 33.2
vertex 45.15 31 33.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 45.15 31 33.2
vertex 51.08 35.83 33.2
vertex 58.6 34.57 33.2
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 58.6 34.57 33.2
vertex 64.3 34.09 33.2
vertex 45.15 31 33.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 45.15 31 33.2
vertex 64.3 34.09 33.2
vertex 111.89 34 33.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 134.85 31 33.2
vertex 117.6 34.2 33.2
vertex 121.4 34.57 33.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 134.85 31 33.2
vertex 121.4 34.57 33.2
vertex 128.92 35.83 33.2
endloop
endfacet
facet normal 0.047 -0.999 -0.001
outer loop
vertex 64.3 -34.09 33.2
vertex 66.21 -34.02 48.2
vertex 62.4 -34.2 48.2
endloop
endfacet
facet normal 0.084 -0.996 0.003
outer loop
vertex 64.3 -34.09 33.2
vertex 62.4 -34.2 48.2
vertex 58.6 -34.57 33.2
endloop
endfacet
facet normal 0.108 -0.994 -0.003
outer loop
vertex 58.6 -34.57 33.2
vertex 62.4 -34.2 48.2
vertex 56.71 -34.82 48.2
endloop
endfacet
facet normal 0.142 -0.99 0.001
outer loop
vertex 58.6 -34.57 33.2
vertex 56.71 -34.82 48.2
vertex 54.83 -35.11 33.2
endloop
endfacet
facet normal 0.165 -0.986 -0.002
outer loop
vertex 54.83 -35.11 33.2
vertex 56.71 -34.82 48.2
vertex 52.95 -35.45 48.2
endloop
endfacet
facet normal 0.212 -0.977 0.004
outer loop
vertex 54.83 -35.11 33.2
vertex 52.95 -35.45 48.2
vertex 47.38 -36.73 33.2
endloop
endfacet
facet normal 0.224 -0.975 0
outer loop
vertex 47.38 -36.73 33.2
vertex 52.95 -35.45 48.2
vertex 47.38 -36.73 48.2
endloop
endfacet
facet normal 0.28 -0.96 0
outer loop
vertex 47.38 -36.73 33.2
vertex 47.38 -36.73 48.2
vertex 43.3 -37.92 48.2
endloop
endfacet
facet normal 0.28 -0.96 0
outer loop
vertex 47.38 -36.73 33.2
vertex 43.3 -37.92 48.2
vertex 43.3 -37.92 33.2
endloop
endfacet
facet normal -0.001 -1 -0.004
outer loop
vertex 115.7 -34.09 48.2
vertex 66.21 -34.02 48.2
vertex 113.79 -34.02 33.2
endloop
endfacet
facet normal 0.001 -1 0.004
outer loop
vertex 113.79 -34.02 33.2
vertex 66.21 -34.02 48.2
vertex 64.3 -34.09 33.2
endloop
endfacet
facet normal -0.035 0.999 0.003
outer loop
vertex 111.89 34 33.2
vertex 113.79 34.02 48.2
vertex 117.6 34.2 33.2
endloop
endfacet
facet normal -0.059 0.998 -0.003
outer loop
vertex 117.6 34.2 33.2
vertex 113.79 34.02 48.2
vertex 119.5 34.36 48.2
endloop
endfacet
facet normal -0.097 0.995 0.002
outer loop
vertex 117.6 34.2 33.2
vertex 119.5 34.36 48.2
vertex 121.4 34.57 33.2
endloop
endfacet
facet normal -0.165 0.986 -0.007
outer loop
vertex 121.4 34.57 33.2
vertex 119.5 34.36 48.2
vertex 128.92 35.83 33.2
endloop
endfacet
facet normal -0.143 0.99 0.007
outer loop
vertex 128.92 35.83 33.2
vertex 119.5 34.36 48.2
vertex 127.05 35.45 48.2
endloop
endfacet
facet normal -0.224 0.975 -0.003
outer loop
vertex 128.92 35.83 33.2
vertex 127.05 35.45 48.2
vertex 132.62 36.73 48.2
endloop
endfacet
facet normal -0.253 0.968 0.004
outer loop
vertex 128.92 35.83 33.2
vertex 132.62 36.73 48.2
vertex 137.15 37.98 33.2
endloop
endfacet
facet normal -0.279 0.96 -0.004
outer loop
vertex 137.15 37.98 33.2
vertex 132.62 36.73 48.2
vertex 136.71 37.92 48.2
endloop
endfacet
facet normal 0.189 0.982 0
outer loop
vertex 137.6 38 48.2
vertex 138.9 37.75 48.2
vertex 138.9 37.75 33.2
endloop
endfacet
facet normal 0.884 0.468 -0
outer loop
vertex 140.67 36.44 33.2
vertex 140.67 36.44 48.2
vertex 141.29 35.27 48.2
endloop
endfacet
facet normal 1 -0.011 0.015
outer loop
vertex 141.5 33.95 33.2
vertex 141.29 35.27 48.2
vertex 141.26 32.64 48.2
endloop
endfacet
facet normal 0.572 -0.82 0
outer loop
vertex 139.22 30.39 33.2
vertex 140.31 31.15 48.2
vertex 139.22 30.39 48.2
endloop
endfacet
facet normal 0.221 -0.975 0
outer loop
vertex 137.5 30 48.2
vertex 137.5 30 33.2
vertex 139.22 30.39 48.2
endloop
endfacet
facet normal 0.221 -0.975 0
outer loop
vertex 139.22 30.39 48.2
vertex 137.5 30 33.2
vertex 139.22 30.39 33.2
endloop
endfacet
facet normal 0.617 -0.787 -0.005
outer loop
vertex 140.31 31.15 48.2
vertex 139.22 30.39 33.2
vertex 140.61 31.48 33.2
endloop
endfacet
facet normal 0.843 -0.538 0.005
outer loop
vertex 140.31 31.15 48.2
vertex 140.61 31.48 33.2
vertex 141.26 32.64 48.2
endloop
endfacet
facet normal 0.872 -0.489 0
outer loop
vertex 141.26 32.64 48.2
vertex 140.61 31.48 33.2
vertex 141.26 32.64 33.2
endloop
endfacet
facet normal 0.984 -0.18 0
outer loop
vertex 141.26 32.64 48.2
vertex 141.26 32.64 33.2
vertex 141.5 33.95 33.2
endloop
endfacet
facet normal 0.949 0.316 -0.015
outer loop
vertex 141.29 35.27 48.2
vertex 141.5 33.95 33.2
vertex 140.67 36.44 33.2
endloop
endfacet
facet normal 0.676 0.737 0
outer loop
vertex 140.67 36.44 48.2
vertex 140.67 36.44 33.2
vertex 139.69 37.34 48.2
endloop
endfacet
facet normal 0.676 0.737 0
outer loop
vertex 139.69 37.34 48.2
vertex 140.67 36.44 33.2
vertex 139.69 37.34 33.2
endloop
endfacet
facet normal 0.461 0.888 0
outer loop
vertex 139.69 37.34 48.2
vertex 139.69 37.34 33.2
vertex 138.9 37.75 48.2
endloop
endfacet
facet normal 0.461 0.888 0
outer loop
vertex 138.9 37.75 48.2
vertex 139.69 37.34 33.2
vertex 138.9 37.75 33.2
endloop
endfacet
facet normal 0.13 0.991 -0.005
outer loop
vertex 137.6 38 48.2
vertex 138.9 37.75 33.2
vertex 137.15 37.98 33.2
endloop
endfacet
facet normal -0.09 0.996 0.001
outer loop
vertex 137.6 38 48.2
vertex 137.15 37.98 33.2
vertex 136.71 37.92 48.2
endloop
endfacet
facet normal -0.279 -0.96 0
outer loop
vertex 136.71 -37.92 33.2
vertex 136.71 -37.92 48.2
vertex 132.62 -36.73 33.2
endloop
endfacet
facet normal -0.269 -0.963 -0.003
outer loop
vertex 132.62 -36.73 33.2
vertex 136.71 -37.92 48.2
vertex 130.77 -36.26 48.2
endloop
endfacet
facet normal -0.224 -0.975 0.003
outer loop
vertex 132.62 -36.73 33.2
vertex 130.77 -36.26 48.2
vertex 127.05 -35.45 33.2
endloop
endfacet
facet normal -0.201 -0.98 -0.003
outer loop
vertex 127.05 -35.45 33.2
vertex 130.77 -36.26 48.2
vertex 125.17 -35.11 48.2
endloop
endfacet
facet normal -0.143 -0.99 0.005
outer loop
vertex 127.05 -35.45 33.2
vertex 125.17 -35.11 48.2
vertex 119.5 -34.36 33.2
endloop
endfacet
facet normal -0.142 -0.99 0.004
outer loop
vertex 119.5 -34.36 33.2
vertex 125.17 -35.11 48.2
vertex 121.4 -34.57 48.2
endloop
endfacet
facet normal -0.084 -0.996 -0.003
outer loop
vertex 119.5 -34.36 33.2
vertex 121.4 -34.57 48.2
vertex 115.7 -34.09 48.2
endloop
endfacet
facet normal -0.059 -0.998 0.003
outer loop
vertex 119.5 -34.36 33.2
vertex 115.7 -34.09 48.2
vertex 113.79 -34.02 33.2
endloop
endfacet
facet normal 0.527 0.85 0
outer loop
vertex 140.31 -31.15 33.2
vertex 138.81 -30.22 48.2
vertex 140.31 -31.15 48.2
endloop
endfacet
facet normal 0.811 0.585 0
outer loop
vertex 141.09 -32.23 33.2
vertex 140.31 -31.15 48.2
vertex 141.09 -32.23 48.2
endloop
endfacet
facet normal 0.992 0.122 0.013
outer loop
vertex 141.39 -33.07 33.2
vertex 141.09 -32.23 48.2
vertex 141.41 -34.84 48.2
endloop
endfacet
facet normal 0.929 -0.37 0.003
outer loop
vertex 141.13 -35.68 33.2
vertex 141.41 -34.84 48.2
vertex 140.92 -36.07 48.2
endloop
endfacet
facet normal 0.826 -0.563 -0.003
outer loop
vertex 141.13 -35.68 33.2
vertex 140.92 -36.07 48.2
vertex 140.38 -36.78 33.2
endloop
endfacet
facet normal 0.758 -0.653 0.004
outer loop
vertex 140.38 -36.78 33.2
vertex 140.92 -36.07 48.2
vertex 140.05 -37.08 48.2
endloop
endfacet
facet normal -0.09 -0.996 -0
outer loop
vertex 136.71 -37.92 48.2
vertex 136.71 -37.92 33.2
vertex 137.6 -38 48.2
endloop
endfacet
facet normal -0.09 -0.996 0
outer loop
vertex 137.6 -38 48.2
vertex 136.71 -37.92 33.2
vertex 137.6 -38 33.2
endloop
endfacet
facet normal 0.244 -0.97 0
outer loop
vertex 137.6 -38 48.2
vertex 137.6 -38 33.2
vertex 139.31 -37.57 48.2
endloop
endfacet
facet normal 0.189 -0.982 0.007
outer loop
vertex 139.31 -37.57 48.2
vertex 137.6 -38 33.2
vertex 138.9 -37.75 33.2
endloop
endfacet
facet normal 0.552 -0.834 -0.005
outer loop
vertex 139.31 -37.57 48.2
vertex 138.9 -37.75 33.2
vertex 140.05 -37.08 48.2
endloop
endfacet
facet normal 0.548 -0.836 -0.005
outer loop
vertex 140.05 -37.08 48.2
vertex 138.9 -37.75 33.2
vertex 140.38 -36.78 33.2
endloop
endfacet
facet normal 0.965 -0.264 -0.003
outer loop
vertex 141.41 -34.84 48.2
vertex 141.13 -35.68 33.2
vertex 141.48 -34.4 33.2
endloop
endfacet
facet normal 0.998 0.068 0.007
outer loop
vertex 141.41 -34.84 48.2
vertex 141.48 -34.4 33.2
vertex 141.39 -33.07 33.2
endloop
endfacet
facet normal 0.942 0.336 0
outer loop
vertex 141.09 -32.23 48.2
vertex 141.39 -33.07 33.2
vertex 141.09 -32.23 33.2
endloop
endfacet
facet normal 0.811 0.585 0
outer loop
vertex 140.31 -31.15 48.2
vertex 141.09 -32.23 33.2
vertex 140.31 -31.15 33.2
endloop
endfacet
facet normal 0.527 0.85 0
outer loop
vertex 138.81 -30.22 48.2
vertex 140.31 -31.15 33.2
vertex 138.81 -30.22 33.2
endloop
endfacet
facet normal 0.166 0.986 0
outer loop
vertex 138.81 -30.22 48.2
vertex 138.81 -30.22 33.2
vertex 137.5 -30 48.2
endloop
endfacet
facet normal 0.166 0.986 0
outer loop
vertex 137.5 -30 48.2
vertex 138.81 -30.22 33.2
vertex 137.5 -30 33.2
endloop
endfacet
facet normal 0 1 -0
outer loop
vertex 134.85 -31 33.2
vertex 45.15 -31 33.2
vertex 134.85 -31 48.2
endloop
endfacet
facet normal 0 1 -0
outer loop
vertex 134.85 -31 48.2
vertex 45.15 -31 33.2
vertex 45.15 -31 48.2
endloop
endfacet
facet normal 0.578 0.816 0
outer loop
vertex 45.15 -31 48.2
vertex 45.15 -31 33.2
vertex 44.5 -30.54 48.2
endloop
endfacet
facet normal 0.578 0.816 0
outer loop
vertex 44.5 -30.54 48.2
vertex 45.15 -31 33.2
vertex 44.5 -30.54 33.2
endloop
endfacet
facet normal -0.578 0.816 0
outer loop
vertex 134.85 -31 33.2
vertex 134.85 -31 48.2
vertex 135.5 -30.54 33.2
endloop
endfacet
facet normal -0.578 0.816 0
outer loop
vertex 135.5 -30.54 33.2
vertex 134.85 -31 48.2
vertex 135.5 -30.54 48.2
endloop
endfacet
facet normal -1 -0 0
outer loop
vertex 135.5 14.25 40.29
vertex 135.5 -30.54 33.2
vertex 135.5 -30.54 48.2
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 135.5 14.25 40.29
vertex 135.5 -30.54 48.2
vertex 135.5 14.45 41.95
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 135.5 14.45 41.95
vertex 135.5 -30.54 48.2
vertex 135.5 15.74 43.59
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 135.5 15.74 43.59
vertex 135.5 -30.54 48.2
vertex 135.5 16.48 43.98
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 135.5 16.48 43.98
vertex 135.5 -30.54 48.2
vertex 135.5 30.54 48.2
endloop
endfacet
facet normal -1 0 -0
outer loop
vertex 135.5 16.48 43.98
vertex 135.5 30.54 48.2
vertex 135.5 18.97 43.98
endloop
endfacet
facet normal -1 0 -0
outer loop
vertex 135.5 18.97 43.98
vertex 135.5 30.54 48.2
vertex 135.5 20.34 43.03
endloop
endfacet
facet normal -1 0 -0
outer loop
vertex 135.5 20.34 43.03
vertex 135.5 30.54 48.2
vertex 135.5 21.2 41.13
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 135.5 21.2 41.13
vertex 135.5 30.54 48.2
vertex 135.5 30.54 33.2
endloop
endfacet
facet normal -1 -0 -0
outer loop
vertex 135.5 21.2 41.13
vertex 135.5 30.54 33.2
vertex 135.5 20.82 39.08
endloop
endfacet
facet normal -1 -0 -0
outer loop
vertex 135.5 20.82 39.08
vertex 135.5 30.54 33.2
vertex 135.5 20.05 38.09
endloop
endfacet
facet normal -1 -0 -0
outer loop
vertex 135.5 20.05 38.09
vertex 135.5 30.54 33.2
vertex 135.5 18.56 37.31
endloop
endfacet
facet normal -1 -0 -0
outer loop
vertex 135.5 18.56 37.31
vertex 135.5 30.54 33.2
vertex 135.5 16.89 37.31
endloop
endfacet
facet normal -1 -0 -0
outer loop
vertex 135.5 16.89 37.31
vertex 135.5 30.54 33.2
vertex 135.5 -30.54 33.2
endloop
endfacet
facet normal -1 -0 0
outer loop
vertex 135.5 16.89 37.31
vertex 135.5 -30.54 33.2
vertex 135.5 15.74 37.83
endloop
endfacet
facet normal -1 -0 0
outer loop
vertex 135.5 15.74 37.83
vertex 135.5 -30.54 33.2
vertex 135.5 14.63 39.08
endloop
endfacet
facet normal -1 -0 0
outer loop
vertex 135.5 14.63 39.08
vertex 135.5 -30.54 33.2
vertex 135.5 14.25 40.29
endloop
endfacet
facet normal 1 0 -0
outer loop
vertex 44.5 -30.54 33.2
vertex 44.5 30.54 33.2
vertex 44.5 -30.54 48.2
endloop
endfacet
facet normal 1 -0 0
outer loop
vertex 44.5 -30.54 48.2
vertex 44.5 30.54 33.2
vertex 44.5 30.54 48.2
endloop
endfacet
facet normal 0.578 -0.816 0
outer loop
vertex 45.15 31 48.2
vertex 44.5 30.54 48.2
vertex 45.15 31 33.2
endloop
endfacet
facet normal 0.578 -0.816 0
outer loop
vertex 44.5 30.54 48.2
vertex 44.5 30.54 33.2
vertex 45.15 31 33.2
endloop
endfacet
facet normal -0.578 -0.816 0
outer loop
vertex 135.5 30.54 33.2
vertex 135.5 30.54 48.2
vertex 134.85 31 33.2
endloop
endfacet
facet normal -0.578 -0.816 0
outer loop
vertex 134.85 31 33.2
vertex 135.5 30.54 48.2
vertex 134.85 31 48.2
endloop
endfacet
facet normal -0.967 0.253 0.005
outer loop
vertex 138.63 -34.65 48.2
vertex 138.8 -34 48.2
vertex 138.5 -34.84 33.2
endloop
endfacet
facet normal -0.573 0.819 -0.005
outer loop
vertex 138.63 -34.65 48.2
vertex 138.5 -34.84 33.2
vertex 137.73 -35.28 48.2
endloop
endfacet
facet normal 0.637 0.771 -0.004
outer loop
vertex 136.37 -34.65 48.2
vertex 137.06 -35.22 48.2
vertex 136.5 -34.84 33.2
endloop
endfacet
facet normal -0.942 -0.336 -0.004
outer loop
vertex 138.8 -34 48.2
vertex 138.5 -33.16 48.2
vertex 138.78 -33.77 33.2
endloop
endfacet
facet normal -0.967 0.253 0.005
outer loop
vertex 138.78 -33.77 33.2
vertex 138.5 -34.84 33.2
vertex 138.8 -34 48.2
endloop
endfacet
facet normal -0.819 -0.573 0.008
outer loop
vertex 138.78 -33.77 33.2
vertex 138.5 -33.16 48.2
vertex 138.15 -32.87 33.2
endloop
endfacet
facet normal 0.638 -0.77 0
outer loop
vertex 136.85 -32.87 33.2
vertex 136.85 -32.87 48.2
vertex 136.5 -33.16 33.2
endloop
endfacet
facet normal 0.967 0.253 0.005
outer loop
vertex 136.22 -33.77 33.2
vertex 136.37 -34.65 48.2
vertex 136.5 -34.84 33.2
endloop
endfacet
facet normal -0.496 0.868 0
outer loop
vertex 138.5 -34.84 33.2
vertex 137.73 -35.28 33.2
vertex 137.73 -35.28 48.2
endloop
endfacet
facet normal 0.089 0.996 0
outer loop
vertex 137.73 -35.28 48.2
vertex 137.73 -35.28 33.2
vertex 137.06 -35.22 48.2
endloop
endfacet
facet normal 0.337 0.942 0.011
outer loop
vertex 137.06 -35.22 48.2
vertex 137.73 -35.28 33.2
vertex 136.5 -34.84 33.2
endloop
endfacet
facet normal 0.997 0.082 -0.005
outer loop
vertex 136.37 -34.65 48.2
vertex 136.22 -33.77 33.2
vertex 136.28 -33.56 48.2
endloop
endfacet
facet normal 0.909 -0.417 0.002
outer loop
vertex 136.28 -33.56 48.2
vertex 136.22 -33.77 33.2
vertex 136.5 -33.16 33.2
endloop
endfacet
facet normal 0.771 -0.637 -0.006
outer loop
vertex 136.28 -33.56 48.2
vertex 136.5 -33.16 33.2
vertex 136.85 -32.87 48.2
endloop
endfacet
facet normal 0.082 -0.997 0
outer loop
vertex 136.85 -32.87 48.2
vertex 136.85 -32.87 33.2
vertex 137.94 -32.78 48.2
endloop
endfacet
facet normal 0.253 -0.967 -0.013
outer loop
vertex 137.94 -32.78 48.2
vertex 136.85 -32.87 33.2
vertex 137.5 -32.7 33.2
endloop
endfacet
facet normal -0.253 -0.967 0.002
outer loop
vertex 137.94 -32.78 48.2
vertex 137.5 -32.7 33.2
vertex 138.15 -32.87 33.2
endloop
endfacet
facet normal -0.561 -0.827 -0.003
outer loop
vertex 137.94 -32.78 48.2
vertex 138.15 -32.87 33.2
vertex 138.5 -33.16 48.2
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 137.5 14.33 41.55
vertex 137.5 -30 48.2
vertex 137.5 -30 33.2
endloop
endfacet
facet normal 1 -0 0
outer loop
vertex 137.5 14.33 41.55
vertex 137.5 -30 33.2
vertex 137.5 14.45 39.47
endloop
endfacet
facet normal 1 -0 0
outer loop
vertex 137.5 14.45 39.47
vertex 137.5 -30 33.2
vertex 137.5 15.4 38.09
endloop
endfacet
facet normal 1 -0 0
outer loop
vertex 137.5 15.4 38.09
vertex 137.5 -30 33.2
vertex 137.5 16.48 37.44
endloop
endfacet
facet normal 1 -0 0
outer loop
vertex 137.5 16.48 37.44
vertex 137.5 -30 33.2
vertex 137.5 30 33.2
endloop
endfacet
facet normal 1 -0 -0
outer loop
vertex 137.5 16.48 37.44
vertex 137.5 30 33.2
vertex 137.5 18.15 37.23
endloop
endfacet
facet normal 1 -0 -0
outer loop
vertex 137.5 18.15 37.23
vertex 137.5 30 33.2
vertex 137.5 19.71 37.83
endloop
endfacet
facet normal 1 -0 -0
outer loop
vertex 137.5 19.71 37.83
vertex 137.5 30 33.2
vertex 137.5 20.82 39.08
endloop
endfacet
facet normal 1 -0 -0
outer loop
vertex 137.5 20.82 39.08
vertex 137.5 30 33.2
vertex 137.5 21.2 40.29
endloop
endfacet
facet normal 1 -0 0
outer loop
vertex 137.5 21.2 40.29
vertex 137.5 30 33.2
vertex 137.5 30 48.2
endloop
endfacet
facet normal 1 0 -0
outer loop
vertex 137.5 21.2 40.29
vertex 137.5 30 48.2
vertex 137.5 20.82 42.34
endloop
endfacet
facet normal 1 0 -0
outer loop
vertex 137.5 20.82 42.34
vertex 137.5 30 48.2
vertex 137.5 19.35 43.81
endloop
endfacet
facet normal 1 0 -0
outer loop
vertex 137.5 19.35 43.81
vertex 137.5 30 48.2
vertex 137.5 18.15 44.18
endloop
endfacet
facet normal 1 0 -0
outer loop
vertex 137.5 18.15 44.18
vertex 137.5 30 48.2
vertex 137.5 -30 48.2
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 137.5 18.15 44.18
vertex 137.5 -30 48.2
vertex 137.5 16.1 43.81
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 137.5 16.1 43.81
vertex 137.5 -30 48.2
vertex 137.5 15.11 43.03
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 137.5 15.11 43.03
vertex 137.5 -30 48.2
vertex 137.5 14.33 41.55
endloop
endfacet
facet normal -1 -0 -0
outer loop
vertex 43.72 -34.44 48.2
vertex 43.72 -33.56 33.2
vertex 43.72 -34.44 33.2
endloop
endfacet
facet normal -0.771 0.637 0
outer loop
vertex 43.72 -34.44 48.2
vertex 43.72 -34.44 33.2
vertex 43.15 -35.13 48.2
endloop
endfacet
facet normal -0.771 0.637 0
outer loop
vertex 43.15 -35.13 48.2
vertex 43.72 -34.44 33.2
vertex 43.15 -35.13 33.2
endloop
endfacet
facet normal -0.336 0.942 0
outer loop
vertex 43.15 -35.13 48.2
vertex 43.15 -35.13 33.2
vertex 42.73 -35.28 33.2
endloop
endfacet
facet normal -0.168 0.986 -0.005
outer loop
vertex 43.15 -35.13 48.2
vertex 42.73 -35.28 33.2
vertex 42.27 -35.28 48.2
endloop
endfacet
facet normal 0.168 0.986 0.005
outer loop
vertex 42.27 -35.28 48.2
vertex 42.73 -35.28 33.2
vertex 41.85 -35.13 33.2
endloop
endfacet
facet normal 0.417 0.909 -0.003
outer loop
vertex 42.27 -35.28 48.2
vertex 41.85 -35.13 33.2
vertex 41.66 -35 48.2
endloop
endfacet
facet normal 0.707 0.707 0.003
outer loop
vertex 41.66 -35 48.2
vertex 41.85 -35.13 33.2
vertex 41.37 -34.65 33.2
endloop
endfacet
facet normal 0.868 0.496 -0.005
outer loop
vertex 41.66 -35 48.2
vertex 41.37 -34.65 33.2
vertex 41.22 -34.23 48.2
endloop
endfacet
facet normal 0.986 0.168 0.005
outer loop
vertex 41.22 -34.23 48.2
vertex 41.37 -34.65 33.2
vertex 41.22 -33.77 33.2
endloop
endfacet
facet normal 1 -0 0
outer loop
vertex 41.22 -34.23 48.2
vertex 41.22 -33.77 33.2
vertex 41.22 -33.77 48.2
endloop
endfacet
facet normal 0.909 -0.417 0
outer loop
vertex 41.22 -33.77 48.2
vertex 41.22 -33.77 33.2
vertex 41.5 -33.16 48.2
endloop
endfacet
facet normal 0.819 -0.573 0.008
outer loop
vertex 41.5 -33.16 48.2
vertex 41.22 -33.77 33.2
vertex 41.85 -32.87 33.2
endloop
endfacet
facet normal 0.561 -0.827 -0.003
outer loop
vertex 41.5 -33.16 48.2
vertex 41.85 -32.87 33.2
vertex 42.06 -32.78 48.2
endloop
endfacet
facet normal 0.253 -0.967 0.002
outer loop
vertex 42.06 -32.78 48.2
vertex 41.85 -32.87 33.2
vertex 42.5 -32.7 33.2
endloop
endfacet
facet normal 0.089 -0.996 -0.003
outer loop
vertex 42.06 -32.78 48.2
vertex 42.5 -32.7 33.2
vertex 42.73 -32.72 48.2
endloop
endfacet
facet normal -0.253 -0.967 0.003
outer loop
vertex 42.73 -32.72 48.2
vertex 42.5 -32.7 33.2
vertex 43.15 -32.87 33.2
endloop
endfacet
facet normal -0.417 -0.909 -0.003
outer loop
vertex 42.73 -32.72 48.2
vertex 43.15 -32.87 33.2
vertex 43.34 -33 48.2
endloop
endfacet
facet normal -0.827 -0.561 0.006
outer loop
vertex 43.34 -33 48.2
vertex 43.15 -32.87 33.2
vertex 43.72 -33.56 48.2
endloop
endfacet
facet normal -0.771 -0.637 0
outer loop
vertex 43.72 -33.56 48.2
vertex 43.15 -32.87 33.2
vertex 43.72 -33.56 33.2
endloop
endfacet
facet normal -1 -0 -0
outer loop
vertex 43.72 -33.56 48.2
vertex 43.72 -33.56 33.2
vertex 43.72 -34.44 48.2
endloop
endfacet
facet normal -0.942 0.336 -0.001
outer loop
vertex 138.78 33.77 48.2
vertex 138.72 33.56 33.2
vertex 138.63 33.35 48.2
endloop
endfacet
facet normal 0.771 0.637 0
outer loop
vertex 136.85 32.87 48.2
vertex 136.85 32.87 33.2
vertex 136.28 33.56 48.2
endloop
endfacet
facet normal 1 0 -0.004
outer loop
vertex 136.28 33.56 48.2
vertex 136.22 34.23 33.2
vertex 136.28 34.44 48.2
endloop
endfacet
facet normal 0.876 -0.482 0.003
outer loop
vertex 136.28 34.44 48.2
vertex 136.22 34.23 33.2
vertex 136.5 34.84 48.2
endloop
endfacet
facet normal -0.707 -0.707 0.006
outer loop
vertex 138.72 34.44 33.2
vertex 138.63 34.65 48.2
vertex 137.94 35.22 33.2
endloop
endfacet
facet normal 0.819 -0.573 0.008
outer loop
vertex 136.22 34.23 33.2
vertex 136.85 35.13 33.2
vertex 136.5 34.84 48.2
endloop
endfacet
facet normal 0.907 0.42 0.015
outer loop
vertex 136.22 34.23 33.2
vertex 136.28 33.56 48.2
vertex 136.85 32.87 33.2
endloop
endfacet
facet normal 0.082 0.997 -0
outer loop
vertex 136.85 32.87 33.2
vertex 136.85 32.87 48.2
vertex 137.94 32.78 33.2
endloop
endfacet
facet normal 0.082 0.997 0
outer loop
vertex 137.94 32.78 33.2
vertex 136.85 32.87 48.2
vertex 137.94 32.78 48.2
endloop
endfacet
facet normal -0.707 0.707 0
outer loop
vertex 137.94 32.78 33.2
vertex 137.94 32.78 48.2
vertex 138.72 33.56 33.2
endloop
endfacet
facet normal -0.637 0.771 0.007
outer loop
vertex 138.63 33.35 48.2
vertex 138.72 33.56 33.2
vertex 137.94 32.78 48.2
endloop
endfacet
facet normal 0.337 -0.942 -0.01
outer loop
vertex 136.5 34.84 48.2
vertex 136.85 35.13 33.2
vertex 137.73 35.28 48.2
endloop
endfacet
facet normal 0.082 -0.997 0.005
outer loop
vertex 137.73 35.28 48.2
vertex 136.85 35.13 33.2
vertex 137.94 35.22 33.2
endloop
endfacet
facet normal -0.573 -0.819 -0.005
outer loop
vertex 137.73 35.28 48.2
vertex 137.94 35.22 33.2
vertex 138.63 34.65 48.2
endloop
endfacet
facet normal -0.986 -0.168 -0.004
outer loop
vertex 138.63 34.65 48.2
vertex 138.72 34.44 33.2
vertex 138.78 33.77 48.2
endloop
endfacet
facet normal -1 0 0.004
outer loop
vertex 138.78 33.77 48.2
vertex 138.72 34.44 33.2
vertex 138.72 33.56 33.2
endloop
endfacet
facet normal 0.082 0.997 -0.005
outer loop
vertex 41.85 32.87 48.2
vertex 42.94 32.78 48.2
vertex 42.06 32.78 33.2
endloop
endfacet
facet normal 0.771 0.637 -0.004
outer loop
vertex 41.85 32.87 48.2
vertex 41.37 33.35 33.2
vertex 41.28 33.56 48.2
endloop
endfacet
facet normal -0.868 -0.496 0.004
outer loop
vertex 43.34 35 33.2
vertex 43.78 34.23 33.2
vertex 43.5 34.84 48.2
endloop
endfacet
facet normal 0.168 -0.986 0
outer loop
vertex 42.73 35.28 33.2
vertex 42.73 35.28 48.2
vertex 41.85 35.13 33.2
endloop
endfacet
facet normal 0.637 0.771 0.004
outer loop
vertex 42.06 32.78 33.2
vertex 41.37 33.35 33.2
vertex 41.85 32.87 48.2
endloop
endfacet
facet normal 0 1 -0
outer loop
vertex 42.94 32.78 33.2
vertex 42.06 32.78 33.2
vertex 42.94 32.78 48.2
endloop
endfacet
facet normal -0.707 0.707 0.006
outer loop
vertex 42.94 32.78 33.2
vertex 43.63 33.35 48.2
vertex 43.72 33.56 33.2
endloop
endfacet
facet normal -0.967 0.253 -0.002
outer loop
vertex 43.8 34 48.2
vertex 43.72 33.56 33.2
vertex 43.63 33.35 48.2
endloop
endfacet
facet normal -0.637 0.771 0
outer loop
vertex 42.94 32.78 48.2
vertex 43.63 33.35 48.2
vertex 42.94 32.78 33.2
endloop
endfacet
facet normal 0.986 0.168 0.004
outer loop
vertex 41.28 33.56 48.2
vertex 41.37 33.35 33.2
vertex 41.22 34.23 33.2
endloop
endfacet
facet normal 0.985 -0.169 -0.012
outer loop
vertex 41.28 33.56 48.2
vertex 41.22 34.23 33.2
vertex 41.5 34.84 48.2
endloop
endfacet
facet normal 0.909 -0.417 0
outer loop
vertex 41.5 34.84 48.2
vertex 41.22 34.23 33.2
vertex 41.5 34.84 33.2
endloop
endfacet
facet normal 0.638 -0.77 0
outer loop
vertex 41.5 34.84 48.2
vertex 41.5 34.84 33.2
vertex 41.85 35.13 33.2
endloop
endfacet
facet normal 0.561 -0.827 -0.003
outer loop
vertex 41.5 34.84 48.2
vertex 41.85 35.13 33.2
vertex 42.06 35.22 48.2
endloop
endfacet
facet normal 0.089 -0.996 0.005
outer loop
vertex 42.06 35.22 48.2
vertex 41.85 35.13 33.2
vertex 42.73 35.28 48.2
endloop
endfacet
facet normal -0.417 -0.909 -0
outer loop
vertex 42.73 35.28 48.2
vertex 42.73 35.28 33.2
vertex 43.34 35 33.2
endloop
endfacet
facet normal -0.496 -0.868 -0.004
outer loop
vertex 42.73 35.28 48.2
vertex 43.34 35 33.2
vertex 43.5 34.84 48.2
endloop
endfacet
facet normal -0.942 -0.336 -0.004
outer loop
vertex 43.8 34 48.2
vertex 43.5 34.84 48.2
vertex 43.78 34.23 33.2
endloop
endfacet
facet normal -0.996 0.089 0.003
outer loop
vertex 43.8 34 48.2
vertex 43.78 34.23 33.2
vertex 43.72 33.56 33.2
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 45.15 31 33.2
vertex 134.85 31 33.2
vertex 45.15 31 48.2
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 45.15 31 48.2
vertex 134.85 31 33.2
vertex 134.85 31 48.2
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
facet normal -0.001 1 0
outer loop
vertex 115.7 34.09 48.2
vertex 66.21 34.02 48.2
vertex 115.7 34.09 53.2
endloop
endfacet
facet normal 0 1 -0.014
outer loop
vertex 115.7 34.09 53.2
vertex 66.21 34.02 48.2
vertex 64.3 34.09 53.2
endloop
endfacet
facet normal 0.096 0.995 0.023
outer loop
vertex 64.3 34.09 53.2
vertex 66.21 34.02 48.2
vertex 56.71 34.82 53.2
endloop
endfacet
facet normal 0.095 0.995 0.022
outer loop
vertex 56.71 34.82 53.2
vertex 66.21 34.02 48.2
vertex 54.83 35.11 48.2
endloop
endfacet
facet normal 0.189 0.982 -0.014
outer loop
vertex 56.71 34.82 53.2
vertex 54.83 35.11 48.2
vertex 49.22 36.26 53.2
endloop
endfacet
facet normal 0.201 0.98 0
outer loop
vertex 49.22 36.26 53.2
vertex 54.83 35.11 48.2
vertex 49.22 36.26 48.2
endloop
endfacet
facet normal 0.261 0.965 0
outer loop
vertex 49.22 36.26 53.2
vertex 49.22 36.26 48.2
vertex 42.86 37.98 48.2
endloop
endfacet
facet normal 0.271 0.962 -0.014
outer loop
vertex 49.22 36.26 53.2
vertex 42.86 37.98 48.2
vertex 43.72 37.81 53.2
endloop
endfacet
facet normal -1 -0.011 0.005
outer loop
vertex 38.52 -33.64 53.2
vertex 38.5 -34.07 48.2
vertex 38.53 -34.51 53.2
endloop
endfacet
facet normal -0.957 -0.291 -0.02
outer loop
vertex 38.53 -34.51 53.2
vertex 38.5 -34.07 48.2
vertex 38.91 -35.76 53.2
endloop
endfacet
facet normal -0.972 -0.236 0
outer loop
vertex 38.91 -35.76 53.2
vertex 38.5 -34.07 48.2
vertex 38.91 -35.76 48.2
endloop
endfacet
facet normal -0.78 -0.625 -0
outer loop
vertex 38.91 -35.76 53.2
vertex 38.91 -35.76 48.2
vertex 40 -37.12 53.2
endloop
endfacet
facet normal -0.78 -0.625 0
outer loop
vertex 40 -37.12 53.2
vertex 38.91 -35.76 48.2
vertex 40 -37.12 48.2
endloop
endfacet
facet normal -0.536 -0.844 -0
outer loop
vertex 40 -37.12 53.2
vertex 40 -37.12 48.2
vertex 40.74 -37.59 48.2
endloop
endfacet
facet normal -0.49 -0.872 0.01
outer loop
vertex 40 -37.12 53.2
vertex 40.74 -37.59 48.2
vertex 41.14 -37.76 53.2
endloop
endfacet
facet normal -0.291 -0.957 -0.009
outer loop
vertex 41.14 -37.76 53.2
vertex 40.74 -37.59 48.2
vertex 41.99 -37.97 48.2
endloop
endfacet
facet normal -0.24 -0.971 0
outer loop
vertex 41.14 -37.76 53.2
vertex 41.99 -37.97 48.2
vertex 41.99 -37.97 53.2
endloop
endfacet
facet normal 0.038 -0.999 0
outer loop
vertex 41.99 -37.97 53.2
vertex 41.99 -37.97 48.2
vertex 43.3 -37.92 53.2
endloop
endfacet
facet normal 0.038 -0.999 0
outer loop
vertex 43.3 -37.92 53.2
vertex 41.99 -37.97 48.2
vertex 43.3 -37.92 48.2
endloop
endfacet
facet normal -0.998 0.059 0
outer loop
vertex 42.48 -10.29 53.2
vertex 42.48 -10.29 48.2
vertex 42.14 -16 53.2
endloop
endfacet
facet normal -0.995 0.095 0.041
outer loop
vertex 42.14 -16 53.2
vertex 42.48 -10.29 48.2
vertex 41.39 -21.67 48.2
endloop
endfacet
facet normal -0.991 0.131 0
outer loop
vertex 42.14 -16 53.2
vertex 41.39 -21.67 48.2
vertex 41.39 -21.67 53.2
endloop
endfacet
facet normal -0.977 0.212 0
outer loop
vertex 41.39 -21.67 53.2
vertex 41.39 -21.67 48.2
vertex 39.77 -29.12 53.2
endloop
endfacet
facet normal -0.977 0.212 0
outer loop
vertex 39.77 -29.12 53.2
vertex 41.39 -21.67 48.2
vertex 39.77 -29.12 48.2
endloop
endfacet
facet normal -0.964 0.267 0
outer loop
vertex 39.77 -29.12 53.2
vertex 39.77 -29.12 48.2
vertex 38.52 -33.64 53.2
endloop
endfacet
facet normal -0.968 0.248 -0.017
outer loop
vertex 38.52 -33.64 53.2
vertex 39.77 -29.12 48.2
vertex 38.5 -34.07 48.2
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 42.48 10.29 48.2
vertex 42.48 -10.29 48.2
vertex 42.48 10.29 53.2
endloop
endfacet
facet normal -1 -0 0
outer loop
vertex 42.48 10.29 53.2
vertex 42.48 -10.29 48.2
vertex 42.48 -10.29 53.2
endloop
endfacet
facet normal -0.968 -0.248 0.028
outer loop
vertex 38.5 34.07 53.2
vertex 38.58 33.2 48.2
vertex 40.24 27.27 53.2
endloop
endfacet
facet normal -0.966 -0.259 0.013
outer loop
vertex 40.24 27.27 53.2
vertex 38.58 33.2 48.2
vertex 40.67 25.42 48.2
endloop
endfacet
facet normal -0.982 -0.189 -0.015
outer loop
vertex 40.24 27.27 53.2
vertex 40.67 25.42 48.2
vertex 41.68 19.79 53.2
endloop
endfacet
facet normal -0.986 -0.165 0.013
outer loop
vertex 41.68 19.79 53.2
vertex 40.67 25.42 48.2
vertex 41.93 17.9 48.2
endloop
endfacet
facet normal -0.996 -0.084 -0.018
outer loop
vertex 41.68 19.79 53.2
vertex 41.93 17.9 48.2
vertex 42.48 10.29 53.2
endloop
endfacet
facet normal -0.997 -0.072 0
outer loop
vertex 42.48 10.29 53.2
vertex 41.93 17.9 48.2
vertex 42.48 10.29 48.2
endloop
endfacet
facet normal 0.145 0.989 0.009
outer loop
vertex 43.72 37.81 53.2
vertex 42.86 37.98 48.2
vertex 42.42 38 53.2
endloop
endfacet
facet normal -0.184 0.983 -0.02
outer loop
vertex 42.42 38 53.2
vertex 42.86 37.98 48.2
vertex 41.14 37.76 53.2
endloop
endfacet
facet normal -0.127 0.992 0
outer loop
vertex 41.14 37.76 53.2
vertex 42.86 37.98 48.2
vertex 41.14 37.76 48.2
endloop
endfacet
facet normal -0.433 0.901 0
outer loop
vertex 41.14 37.76 53.2
vertex 41.14 37.76 48.2
vertex 40.35 37.38 48.2
endloop
endfacet
facet normal -0.49 0.872 0.011
outer loop
vertex 41.14 37.76 53.2
vertex 40.35 37.38 48.2
vertex 40 37.12 53.2
endloop
endfacet
facet normal -0.78 0.625 -0.022
outer loop
vertex 40 37.12 53.2
vertex 40.35 37.38 48.2
vertex 38.91 35.76 53.2
endloop
endfacet
facet normal -0.707 0.707 0.025
outer loop
vertex 38.91 35.76 53.2
vertex 40.35 37.38 48.2
vertex 39.12 36.15 48.2
endloop
endfacet
facet normal -0.921 0.388 -0.008
outer loop
vertex 38.91 35.76 53.2
vertex 39.12 36.15 48.2
vertex 38.61 34.94 48.2
endloop
endfacet
facet normal -0.972 0.236 0.02
outer loop
vertex 38.91 35.76 53.2
vertex 38.61 34.94 48.2
vertex 38.5 34.07 53.2
endloop
endfacet
facet normal -1 0.017 -0.019
outer loop
vertex 38.5 34.07 53.2
vertex 38.61 34.94 48.2
vertex 38.58 33.2 48.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 56.5 3 53.2
vertex 42.48 -10.29 53.2
vertex 56.5 -29 53.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 56.5 -29 53.2
vertex 42.48 -10.29 53.2
vertex 42.14 -16 53.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 123.5 3 53.2
vertex 90.61 14.88 53.2
vertex 56.5 3 53.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 56.5 3 53.2
vertex 90.61 14.88 53.2
vertex 87.92 14.88 53.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 56.5 3 53.2
vertex 87.92 14.88 53.2
vertex 86.87 14.87 53.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 86.87 14.87 53.2
vertex 87.92 14.88 53.2
vertex 86.86 19.16 53.2
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex 123.5 -29 53.2
vertex 137.5 -30 53.2
vertex 123.5 3 53.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 123.5 3 53.2
vertex 137.5 -30 53.2
vertex 137.5 30 53.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 123.5 3 53.2
vertex 137.5 30 53.2
vertex 103.31 14.92 53.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 103.31 14.92 53.2
vertex 137.5 30 53.2
vertex 103.12 21.87 53.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 103.12 21.87 53.2
vertex 137.5 30 53.2
vertex 115.7 34.09 53.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 103.12 21.87 53.2
vertex 115.7 34.09 53.2
vertex 102.39 22.81 53.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 102.39 22.81 53.2
vertex 115.7 34.09 53.2
vertex 101.34 23.19 53.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 101.34 23.19 53.2
vertex 115.7 34.09 53.2
vertex 95.52 24.71 53.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 101.34 23.19 53.2
vertex 95.52 24.71 53.2
vertex 96.52 23.87 53.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 101.34 23.19 53.2
vertex 96.52 23.87 53.2
vertex 99.12 23.03 53.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 99.12 23.03 53.2
vertex 96.52 23.87 53.2
vertex 96.84 22.48 53.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 99.12 23.03 53.2
vertex 96.84 22.48 53.2
vertex 97.95 22.07 53.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 97.95 22.07 53.2
vertex 96.84 22.48 53.2
vertex 96.78 21.19 53.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 56.5 -29 53.2
vertex 115.7 -34.09 53.2
vertex 123.5 -29 53.2
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex 138.8 -34 53.2
vertex 141.41 -34.84 53.2
vertex 141.39 -33.07 53.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 138.8 -34 53.2
vertex 141.39 -33.07 53.2
vertex 138.63 -33.35 53.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 138.63 -33.35 53.2
vertex 141.39 -33.07 53.2
vertex 140.61 -31.48 53.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 141.41 -34.84 53.2
vertex 138.8 -34 53.2
vertex 138.63 -34.65 53.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 141.41 -34.84 53.2
vertex 138.63 -34.65 53.2
vertex 140.67 -36.44 53.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 140.67 -36.44 53.2
vertex 138.63 -34.65 53.2
vertex 138.15 -35.13 53.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 140.67 -36.44 53.2
vertex 138.15 -35.13 53.2
vertex 140.05 -37.08 53.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 140.05 -37.08 53.2
vertex 138.15 -35.13 53.2
vertex 138.9 -37.75 53.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 138.9 -37.75 53.2
vertex 138.15 -35.13 53.2
vertex 137.27 -35.28 53.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 138.9 -37.75 53.2
vertex 137.27 -35.28 53.2
vertex 137.15 -37.98 53.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 137.15 -37.98 53.2
vertex 137.27 -35.28 53.2
vertex 132.62 -36.73 53.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 132.62 -36.73 53.2
vertex 137.27 -35.28 53.2
vertex 136.85 -35.13 53.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 132.62 -36.73 53.2
vertex 136.85 -35.13 53.2
vertex 136.22 -34.23 53.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 132.62 -36.73 53.2
vertex 136.22 -34.23 53.2
vertex 136.28 -33.56 53.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 132.62 -36.73 53.2
vertex 136.28 -33.56 53.2
vertex 127.05 -35.45 53.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 136.85 -32.87 53.2
vertex 137.5 -30 53.2
vertex 136.28 -33.56 53.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 136.28 -33.56 53.2
vertex 137.5 -30 53.2
vertex 123.5 -29 53.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 136.28 -33.56 53.2
vertex 123.5 -29 53.2
vertex 127.05 -35.45 53.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 127.05 -35.45 53.2
vertex 123.5 -29 53.2
vertex 115.7 -34.09 53.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 137.5 -30 53.2
vertex 136.85 -32.87 53.2
vertex 137.5 -32.7 53.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 137.5 -30 53.2
vertex 137.5 -32.7 53.2
vertex 138.81 -30.22 53.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 138.81 -30.22 53.2
vertex 137.5 -32.7 53.2
vertex 139.98 -30.86 53.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 139.98 -30.86 53.2
vertex 137.5 -32.7 53.2
vertex 140.61 -31.48 53.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 140.61 -31.48 53.2
vertex 137.5 -32.7 53.2
vertex 138.63 -33.35 53.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 43.78 33.77 53.2
vertex 49.22 36.26 53.2
vertex 43.63 34.65 53.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 43.63 34.65 53.2
vertex 49.22 36.26 53.2
vertex 43.15 35.13 53.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 43.15 35.13 53.2
vertex 49.22 36.26 53.2
vertex 43.72 37.81 53.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 43.15 35.13 53.2
vertex 43.72 37.81 53.2
vertex 42.06 35.22 53.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 42.06 35.22 53.2
vertex 43.72 37.81 53.2
vertex 42.42 38 53.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 49.22 36.26 53.2
vertex 43.78 33.77 53.2
vertex 43.34 33 53.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 49.22 36.26 53.2
vertex 43.34 33 53.2
vertex 40.24 27.27 53.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 40.24 27.27 53.2
vertex 43.34 33 53.2
vertex 42.73 32.72 53.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 40.24 27.27 53.2
vertex 42.73 32.72 53.2
vertex 42.06 32.78 53.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 40.24 27.27 53.2
vertex 42.06 32.78 53.2
vertex 38.5 34.07 53.2
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex 38.5 34.07 53.2
vertex 42.06 32.78 53.2
vertex 41.5 33.16 53.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 41.5 33.16 53.2
vertex 41.2 34 53.2
vertex 38.5 34.07 53.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 38.5 34.07 53.2
vertex 41.2 34 53.2
vertex 41.5 34.84 53.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 38.5 34.07 53.2
vertex 41.5 34.84 53.2
vertex 38.91 35.76 53.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 38.91 35.76 53.2
vertex 41.5 34.84 53.2
vertex 42.06 35.22 53.2
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex 38.91 35.76 53.2
vertex 42.06 35.22 53.2
vertex 40 37.12 53.2
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex 40 37.12 53.2
vertex 42.06 35.22 53.2
vertex 41.14 37.76 53.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 41.14 37.76 53.2
vertex 42.06 35.22 53.2
vertex 42.42 38 53.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 138.63 33.35 53.2
vertex 141.48 34.4 53.2
vertex 138.63 34.65 53.2
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex 138.63 34.65 53.2
vertex 141.48 34.4 53.2
vertex 140.92 36.07 53.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 138.63 34.65 53.2
vertex 140.92 36.07 53.2
vertex 138.15 35.13 53.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 138.15 35.13 53.2
vertex 140.92 36.07 53.2
vertex 139.69 37.34 53.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 141.48 34.4 53.2
vertex 138.63 33.35 53.2
vertex 141.39 33.07 53.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 141.39 33.07 53.2
vertex 138.63 33.35 53.2
vertex 140.61 31.48 53.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 140.61 31.48 53.2
vertex 138.63 33.35 53.2
vertex 138.15 32.87 53.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 140.61 31.48 53.2
vertex 138.15 32.87 53.2
vertex 139.22 30.39 53.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 139.22 30.39 53.2
vertex 138.15 32.87 53.2
vertex 137.5 30 53.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 137.5 30 53.2
vertex 138.15 32.87 53.2
vertex 137.27 32.72 53.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 137.27 32.72 53.2
vertex 136.66 33 53.2
vertex 137.5 30 53.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 137.5 30 53.2
vertex 136.66 33 53.2
vertex 127.05 35.45 53.2
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex 127.05 35.45 53.2
vertex 136.66 33 53.2
vertex 136.22 33.77 53.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 127.05 35.45 53.2
vertex 136.22 33.77 53.2
vertex 136.71 37.92 53.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 136.71 37.92 53.2
vertex 136.22 33.77 53.2
vertex 136.37 34.65 53.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 136.71 37.92 53.2
vertex 136.37 34.65 53.2
vertex 136.85 35.13 53.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 136.71 37.92 53.2
vertex 136.85 35.13 53.2
vertex 137.5 35.3 53.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 136.71 37.92 53.2
vertex 137.5 35.3 53.2
vertex 137.6 38 53.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 137.6 38 53.2
vertex 137.5 35.3 53.2
vertex 138.9 37.75 53.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 138.9 37.75 53.2
vertex 137.5 35.3 53.2
vertex 139.69 37.34 53.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 139.69 37.34 53.2
vertex 137.5 35.3 53.2
vertex 138.15 35.13 53.2
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex 43.72 -34.44 53.2
vertex 45.54 -37.25 53.2
vertex 43.63 -33.35 53.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 43.63 -33.35 53.2
vertex 45.54 -37.25 53.2
vertex 52.95 -35.45 53.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 43.63 -33.35 53.2
vertex 52.95 -35.45 53.2
vertex 56.5 -29 53.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 43.63 -33.35 53.2
vertex 56.5 -29 53.2
vertex 42.27 -32.72 53.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 42.27 -32.72 53.2
vertex 56.5 -29 53.2
vertex 39.77 -29.12 53.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 42.27 -32.72 53.2
vertex 39.77 -29.12 53.2
vertex 41.5 -33.16 53.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 41.5 -33.16 53.2
vertex 39.77 -29.12 53.2
vertex 38.52 -33.64 53.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 41.5 -33.16 53.2
vertex 38.52 -33.64 53.2
vertex 41.22 -33.77 53.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 41.22 -33.77 53.2
vertex 38.52 -33.64 53.2
vertex 38.53 -34.51 53.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 41.22 -33.77 53.2
vertex 38.53 -34.51 53.2
vertex 41.37 -34.65 53.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 41.37 -34.65 53.2
vertex 38.53 -34.51 53.2
vertex 38.91 -35.76 53.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 45.54 -37.25 53.2
vertex 43.72 -34.44 53.2
vertex 43.15 -35.13 53.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 45.54 -37.25 53.2
vertex 43.15 -35.13 53.2
vertex 43.3 -37.92 53.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 43.3 -37.92 53.2
vertex 43.15 -35.13 53.2
vertex 42.27 -35.28 53.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 43.3 -37.92 53.2
vertex 42.27 -35.28 53.2
vertex 41.99 -37.97 53.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 41.99 -37.97 53.2
vertex 42.27 -35.28 53.2
vertex 41.14 -37.76 53.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 41.14 -37.76 53.2
vertex 42.27 -35.28 53.2
vertex 40 -37.12 53.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 40 -37.12 53.2
vertex 42.27 -35.28 53.2
vertex 41.37 -34.65 53.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 40 -37.12 53.2
vertex 41.37 -34.65 53.2
vertex 38.91 -35.76 53.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 56.5 -29 53.2
vertex 66.21 -34.02 53.2
vertex 115.7 -34.09 53.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 127.05 35.45 53.2
vertex 115.7 34.09 53.2
vertex 137.5 30 53.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 64.3 34.09 53.2
vertex 90.44 24.88 53.2
vertex 115.7 34.09 53.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 115.7 34.09 53.2
vertex 90.44 24.88 53.2
vertex 91.03 24.89 53.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 64.3 34.09 53.2
vertex 74.06 24.84 53.2
vertex 76.66 24.85 53.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 64.3 34.09 53.2
vertex 76.66 24.85 53.2
vertex 79.86 25.05 53.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 79.86 25.05 53.2
vertex 76.66 24.85 53.2
vertex 78.42 24.6 53.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 78.42 24.6 53.2
vertex 76.66 24.85 53.2
vertex 77.78 23.93 53.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 77.78 23.93 53.2
vertex 76.66 24.85 53.2
vertex 77.53 23.02 53.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 77.53 23.02 53.2
vertex 76.66 24.85 53.2
vertex 77.55 21.52 53.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 77.55 21.52 53.2
vertex 76.66 24.85 53.2
vertex 76.69 14.85 53.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 77.55 21.52 53.2
vertex 76.69 14.85 53.2
vertex 77.58 18.43 53.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 77.58 18.43 53.2
vertex 76.69 14.85 53.2
vertex 77.82 16.04 53.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 77.82 16.04 53.2
vertex 76.69 14.85 53.2
vertex 78.45 15.25 53.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 78.45 15.25 53.2
vertex 76.69 14.85 53.2
vertex 79.38 14.8 53.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 79.38 14.8 53.2
vertex 76.69 14.85 53.2
vertex 56.5 3 53.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 79.38 14.8 53.2
vertex 56.5 3 53.2
vertex 82.24 14.99 53.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 82.24 14.99 53.2
vertex 56.5 3 53.2
vertex 84.27 14.87 53.2
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex 82.24 14.99 53.2
vertex 84.27 14.87 53.2
vertex 82.95 15.49 53.2
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex 82.95 15.49 53.2
vertex 84.27 14.87 53.2
vertex 83.26 15.98 53.2
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex 83.26 15.98 53.2
vertex 84.27 14.87 53.2
vertex 83.45 17.42 53.2
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex 83.45 17.42 53.2
vertex 84.27 14.87 53.2
vertex 83.19 19.17 53.2
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex 83.19 19.17 53.2
vertex 84.27 14.87 53.2
vertex 84.24 24.87 53.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 83.19 19.17 53.2
vertex 84.24 24.87 53.2
vertex 83.22 21.84 53.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 83.19 19.17 53.2
vertex 83.22 21.84 53.2
vertex 80.1 21.78 53.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 80.1 21.78 53.2
vertex 83.22 21.84 53.2
vertex 80.81 21.83 53.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 80.1 21.78 53.2
vertex 80.81 21.83 53.2
vertex 79.96 22.16 53.2
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex 79.96 22.16 53.2
vertex 80.81 21.83 53.2
vertex 79.99 23.07 53.2
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex 79.99 23.07 53.2
vertex 80.81 21.83 53.2
vertex 80.68 23.27 53.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 79.99 23.07 53.2
vertex 80.68 23.27 53.2
vertex 80.24 23.35 53.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 74.06 24.84 53.2
vertex 64.3 34.09 53.2
vertex 56.71 34.82 53.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 74.06 24.84 53.2
vertex 56.71 34.82 53.2
vertex 41.68 19.79 53.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 41.68 19.79 53.2
vertex 56.71 34.82 53.2
vertex 40.24 27.27 53.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 40.24 27.27 53.2
vertex 56.71 34.82 53.2
vertex 49.22 36.26 53.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 74.06 24.84 53.2
vertex 41.68 19.79 53.2
vertex 74.09 14.84 53.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 74.09 14.84 53.2
vertex 41.68 19.79 53.2
vertex 56.5 3 53.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 56.5 3 53.2
vertex 41.68 19.79 53.2
vertex 42.48 10.29 53.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 56.5 3 53.2
vertex 42.48 10.29 53.2
vertex 42.48 -10.29 53.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 56.5 -29 53.2
vertex 42.14 -16 53.2
vertex 41.39 -21.67 53.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 56.5 -29 53.2
vertex 41.39 -21.67 53.2
vertex 39.77 -29.12 53.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 56.5 -29 53.2
vertex 52.95 -35.45 53.2
vertex 60.5 -34.36 53.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 60.5 -34.36 53.2
vertex 66.21 -34.02 53.2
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
vertex 100.01 19.93 53.2
vertex 100.49 21.79 53.2
vertex 100.22 21.78 53.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 100.49 21.79 53.2
vertex 100.01 19.93 53.2
vertex 100.72 20.09 53.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 100.72 20.09 53.2
vertex 100.01 19.93 53.2
vertex 100.49 19.92 53.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 97.67 19.92 53.2
vertex 100.49 19.92 53.2
vertex 100.01 19.93 53.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 97.67 19.92 53.2
vertex 96.38 20.42 53.2
vertex 96.29 19.76 53.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 96.29 19.76 53.2
vertex 96.38 20.42 53.2
vertex 95.42 20.12 53.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 97.95 22.07 53.2
vertex 96.38 20.42 53.2
vertex 97.67 19.92 53.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 96.38 20.42 53.2
vertex 97.95 22.07 53.2
vertex 96.78 21.19 53.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 123.5 3 53.2
vertex 103.31 14.92 53.2
vertex 100.1 14.88 53.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 103.31 14.92 53.2
vertex 100.89 14.91 53.2
vertex 100.1 14.88 53.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 100.1 14.88 53.2
vertex 100.89 14.91 53.2
vertex 100.88 15.64 53.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 100.1 14.88 53.2
vertex 98.81 14.85 53.2
vertex 123.5 3 53.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 123.5 3 53.2
vertex 98.81 14.85 53.2
vertex 96.86 14.9 53.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 123.5 3 53.2
vertex 96.86 14.9 53.2
vertex 94.45 14.89 53.2
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex 96.86 14.9 53.2
vertex 98.81 14.85 53.2
vertex 97.99 15.36 53.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 96.86 14.9 53.2
vertex 97.99 15.36 53.2
vertex 97.82 15.71 53.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 97.82 15.71 53.2
vertex 97.9 18.57 53.2
vertex 96.86 14.9 53.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 96.86 14.9 53.2
vertex 97.9 18.57 53.2
vertex 96.8 18.93 53.2
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex 96.8 18.93 53.2
vertex 97.9 18.57 53.2
vertex 97.67 19.92 53.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 96.8 18.93 53.2
vertex 97.67 19.92 53.2
vertex 96.29 19.76 53.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 97.67 19.92 53.2
vertex 97.9 18.57 53.2
vertex 100.49 19.92 53.2
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex 91.06 14.89 53.2
vertex 123.5 3 53.2
vertex 93.66 14.89 53.2
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex 93.66 14.89 53.2
vertex 123.5 3 53.2
vertex 94.45 14.89 53.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 93.66 14.89 53.2
vertex 94.45 14.89 53.2
vertex 94.32 19.19 53.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 91.03 24.89 53.2
vertex 88.96 20.36 53.2
vertex 91.06 14.89 53.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 91.06 14.89 53.2
vertex 88.96 20.36 53.2
vertex 90.61 14.88 53.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 91.06 14.89 53.2
vertex 90.61 14.88 53.2
vertex 123.5 3 53.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 115.7 34.09 53.2
vertex 91.03 24.89 53.2
vertex 95.52 24.71 53.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 93.66 14.89 53.2
vertex 94.32 19.19 53.2
vertex 93.65 19.4 53.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 86.85 20.99 53.2
vertex 88 24.88 53.2
vertex 86.84 24.87 53.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 86.84 24.87 53.2
vertex 88 24.88 53.2
vertex 64.3 34.09 53.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 86.84 24.87 53.2
vertex 64.3 34.09 53.2
vertex 84.24 24.87 53.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 84.24 24.87 53.2
vertex 64.3 34.09 53.2
vertex 81.25 24.99 53.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 88 24.88 53.2
vertex 90.44 24.88 53.2
vertex 64.3 34.09 53.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 90.44 24.88 53.2
vertex 88.96 20.36 53.2
vertex 91.03 24.89 53.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 86.87 14.87 53.2
vertex 84.27 14.87 53.2
vertex 56.5 3 53.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 82.98 23.92 53.2
vertex 83.22 21.84 53.2
vertex 84.24 24.87 53.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 80 18.44 53.2
vertex 79.75 19.06 53.2
vertex 77.58 18.43 53.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 80.1 16.5 53.2
vertex 80.88 18.01 53.2
vertex 80 18.44 53.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 80.1 16.5 53.2
vertex 80.97 16.96 53.2
vertex 80.88 18.01 53.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 80.97 16.96 53.2
vertex 80.1 16.5 53.2
vertex 80.78 16.45 53.2
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex 80 18.44 53.2
vertex 80.88 18.01 53.2
vertex 79.75 19.06 53.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 79.75 19.06 53.2
vertex 77.94 20.48 53.2
vertex 77.58 18.43 53.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 77.58 18.43 53.2
vertex 77.94 20.48 53.2
vertex 77.55 21.52 53.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 64.3 34.09 53.2
vertex 79.86 25.05 53.2
vertex 81.25 24.99 53.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 84.24 24.87 53.2
vertex 81.25 24.99 53.2
vertex 82.5 24.48 53.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 82.5 24.48 53.2
vertex 82.98 23.92 53.2
vertex 84.24 24.87 53.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 94.3 22.99 53.2
vertex 93.64 23.18 53.2
vertex 94.39 21.33 53.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 94.39 21.33 53.2
vertex 93.64 23.18 53.2
vertex 93.64 20.96 53.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 100.32 16.22 53.2
vertex 100.72 16.32 53.2
vertex 100.05 16.6 53.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 100.05 16.6 53.2
vertex 100.72 16.32 53.2
vertex 100.81 18.81 53.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 100.05 16.6 53.2
vertex 100.81 18.81 53.2
vertex 100.14 18.15 53.2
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
vertex 97.67 19.92 50.2
vertex 100.01 19.93 50.2
vertex 97.95 22.07 50.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 97.95 22.07 50.2
vertex 100.01 19.93 50.2
vertex 100.04 21.52 50.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 97.95 22.07 50.2
vertex 100.04 21.52 50.2
vertex 100.22 21.78 50.2
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex 97.95 22.07 50.2
vertex 100.22 21.78 50.2
vertex 98.94 22.95 50.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 98.94 22.95 50.2
vertex 100.22 21.78 50.2
vertex 101.07 23.23 50.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 101.07 23.23 50.2
vertex 100.22 21.78 50.2
vertex 100.68 21.65 50.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 101.07 23.23 50.2
vertex 100.68 21.65 50.2
vertex 102.22 22.91 50.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 100.71 20.08 50.2
vertex 102.22 22.91 50.2
vertex 100.68 21.65 50.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 102.22 22.91 50.2
vertex 100.71 20.08 50.2
vertex 103.07 22.03 50.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 103.07 22.03 50.2
vertex 100.71 20.08 50.2
vertex 103.27 20.72 50.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 103.27 20.72 50.2
vertex 100.71 20.08 50.2
vertex 100.81 18.81 50.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 103.27 20.72 50.2
vertex 100.81 18.81 50.2
vertex 100.72 16.32 50.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 100.81 18.81 50.2
vertex 100.71 20.08 50.2
vertex 100.11 18.07 50.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 100.11 18.07 50.2
vertex 100.71 20.08 50.2
vertex 97.97 18.66 50.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 100.11 18.07 50.2
vertex 97.97 18.66 50.2
vertex 100.08 16.45 50.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 100.08 16.45 50.2
vertex 97.97 18.66 50.2
vertex 97.82 15.71 50.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 100.08 16.45 50.2
vertex 97.82 15.71 50.2
vertex 99.11 14.78 50.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 99.11 14.78 50.2
vertex 97.82 15.71 50.2
vertex 98.1 15.23 50.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 97.82 15.71 50.2
vertex 97.97 18.66 50.2
vertex 97.72 18.01 50.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 100.08 16.45 50.2
vertex 99.11 14.78 50.2
vertex 99.9 14.81 50.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 100.08 16.45 50.2
vertex 99.9 14.81 50.2
vertex 100.88 15.64 50.2
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex 100.08 16.45 50.2
vertex 100.88 15.64 50.2
vertex 100.72 16.32 50.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 100.72 16.32 50.2
vertex 100.88 15.64 50.2
vertex 103.31 14.92 50.2
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex 100.72 16.32 50.2
vertex 103.31 14.92 50.2
vertex 103.27 20.72 50.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 100.88 15.64 50.2
vertex 100.89 14.91 50.2
vertex 103.31 14.92 50.2
endloop
endfacet
facet normal -0.004 1 0
outer loop
vertex 97.67 19.92 53.2
vertex 100.01 19.93 53.2
vertex 97.67 19.92 50.2
endloop
endfacet
facet normal -0.004 1 0
outer loop
vertex 97.67 19.92 50.2
vertex 100.01 19.93 53.2
vertex 100.01 19.93 50.2
endloop
endfacet
facet normal 0.992 -0.129 0
outer loop
vertex 97.95 22.07 50.2
vertex 97.95 22.07 53.2
vertex 97.67 19.92 50.2
endloop
endfacet
facet normal 0.992 -0.129 0
outer loop
vertex 97.67 19.92 50.2
vertex 97.95 22.07 53.2
vertex 97.67 19.92 53.2
endloop
endfacet
facet normal 0.634 -0.773 -0.017
outer loop
vertex 98.94 22.95 50.2
vertex 99.12 23.03 53.2
vertex 97.95 22.07 53.2
endloop
endfacet
facet normal 0.664 -0.747 0
outer loop
vertex 98.94 22.95 50.2
vertex 97.95 22.07 53.2
vertex 97.95 22.07 50.2
endloop
endfacet
facet normal 0.13 -0.991 -0.025
outer loop
vertex 101.07 23.23 50.2
vertex 101.34 23.19 53.2
vertex 98.94 22.95 50.2
endloop
endfacet
facet normal 0.072 -0.997 0.022
outer loop
vertex 98.94 22.95 50.2
vertex 101.34 23.19 53.2
vertex 99.12 23.03 53.2
endloop
endfacet
facet normal -0.34 -0.94 -0.012
outer loop
vertex 102.22 22.91 50.2
vertex 102.39 22.81 53.2
vertex 101.34 23.19 53.2
endloop
endfacet
facet normal -0.268 -0.963 0.011
outer loop
vertex 102.22 22.91 50.2
vertex 101.34 23.19 53.2
vertex 101.07 23.23 50.2
endloop
endfacet
facet normal -0.79 -0.613 -0.02
outer loop
vertex 103.07 22.03 50.2
vertex 103.12 21.87 53.2
vertex 102.39 22.81 53.2
endloop
endfacet
facet normal -0.719 -0.695 0.018
outer loop
vertex 103.07 22.03 50.2
vertex 102.39 22.81 53.2
vertex 102.22 22.91 50.2
endloop
endfacet
facet normal -0.999 -0.027 -0.039
outer loop
vertex 103.31 14.92 53.2
vertex 103.12 21.87 53.2
vertex 103.27 20.72 50.2
endloop
endfacet
facet normal -0.989 -0.151 0.008
outer loop
vertex 103.27 20.72 50.2
vertex 103.12 21.87 53.2
vertex 103.07 22.03 50.2
endloop
endfacet
facet normal -1 -0.007 0
outer loop
vertex 103.31 14.92 50.2
vertex 103.31 14.92 53.2
vertex 103.27 20.72 50.2
endloop
endfacet
facet normal -0.004 1 0
outer loop
vertex 100.89 14.91 53.2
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
facet normal 1 0.014 0
outer loop
vertex 100.88 15.64 53.2
vertex 100.89 14.91 53.2
vertex 100.88 15.64 50.2
endloop
endfacet
facet normal 1 0.014 0
outer loop
vertex 100.88 15.64 50.2
vertex 100.89 14.91 53.2
vertex 100.89 14.91 50.2
endloop
endfacet
facet normal -0.698 0.716 0.03
outer loop
vertex 100.1 14.88 53.2
vertex 100.88 15.64 53.2
vertex 99.9 14.81 50.2
endloop
endfacet
facet normal -0.646 0.763 0
outer loop
vertex 99.9 14.81 50.2
vertex 100.88 15.64 53.2
vertex 100.88 15.64 50.2
endloop
endfacet
facet normal -0.038 0.999 -0.021
outer loop
vertex 99.11 14.78 50.2
vertex 100.1 14.88 53.2
vertex 99.9 14.81 50.2
endloop
endfacet
facet normal 0.528 0.849 -0.017
outer loop
vertex 97.99 15.36 53.2
vertex 98.81 14.85 53.2
vertex 98.1 15.23 50.2
endloop
endfacet
facet normal 0.407 0.913 0.019
outer loop
vertex 98.1 15.23 50.2
vertex 98.81 14.85 53.2
vertex 99.11 14.78 50.2
endloop
endfacet
facet normal -0.023 0.999 -0.026
outer loop
vertex 99.11 14.78 50.2
vertex 98.81 14.85 53.2
vertex 100.1 14.88 53.2
endloop
endfacet
facet normal 0.9 0.437 -0
outer loop
vertex 97.82 15.71 50.2
vertex 97.82 15.71 53.2
vertex 97.99 15.36 53.2
endloop
endfacet
facet normal 0.864 0.504 0.01
outer loop
vertex 97.82 15.71 50.2
vertex 97.99 15.36 53.2
vertex 98.1 15.23 50.2
endloop
endfacet
facet normal 0.933 -0.359 0.011
outer loop
vertex 97.97 18.66 50.2
vertex 97.9 18.57 53.2
vertex 97.72 18.01 50.2
endloop
endfacet
facet normal 0.998 -0.028 -0.055
outer loop
vertex 97.72 18.01 50.2
vertex 97.9 18.57 53.2
vertex 97.82 15.71 53.2
endloop
endfacet
facet normal 0.999 0.043 0
outer loop
vertex 97.72 18.01 50.2
vertex 97.82 15.71 53.2
vertex 97.82 15.71 50.2
endloop
endfacet
facet normal 0.46 -0.888 -0.014
outer loop
vertex 100.71 20.08 50.2
vertex 100.49 19.92 53.2
vertex 97.97 18.66 50.2
endloop
endfacet
facet normal 0.462 -0.887 -0.016
outer loop
vertex 97.97 18.66 50.2
vertex 100.49 19.92 53.2
vertex 97.9 18.57 53.2
endloop
endfacet
facet normal 0.594 -0.804 0.001
outer loop
vertex 100.71 20.08 50.2
vertex 100.72 20.09 53.2
vertex 100.49 19.92 53.2
endloop
endfacet
facet normal 0.989 0.134 0.056
outer loop
vertex 100.68 21.65 50.2
vertex 100.49 21.79 53.2
vertex 100.72 20.09 53.2
endloop
endfacet
facet normal 1 0.019 -0.003
outer loop
vertex 100.68 21.65 50.2
vertex 100.72 20.09 53.2
vertex 100.71 20.08 50.2
endloop
endfacet
facet normal 0.272 0.962 -0.028
outer loop
vertex 100.49 21.79 53.2
vertex 100.68 21.65 50.2
vertex 100.22 21.78 50.2
endloop
endfacet
facet normal -0.037 0.999 0
outer loop
vertex 100.22 21.78 53.2
vertex 100.49 21.79 53.2
vertex 100.22 21.78 50.2
endloop
endfacet
facet normal -0.822 0.569 0
outer loop
vertex 100.04 21.52 50.2
vertex 100.22 21.78 53.2
vertex 100.22 21.78 50.2
endloop
endfacet
facet normal -1 0.019 0
outer loop
vertex 100.01 19.93 50.2
vertex 100.01 19.93 53.2
vertex 100.04 21.52 50.2
endloop
endfacet
facet normal -0.992 0.113 0.05
outer loop
vertex 100.04 21.52 50.2
vertex 100.01 19.93 53.2
vertex 100.22 21.78 53.2
endloop
endfacet
facet normal 0.999 -0.036 0
outer loop
vertex 100.81 18.81 53.2
vertex 100.72 16.32 53.2
vertex 100.81 18.81 50.2
endloop
endfacet
facet normal -0.726 0.687 -0.011
outer loop
vertex 100.11 18.07 50.2
vertex 100.14 18.15 53.2
vertex 100.81 18.81 50.2
endloop
endfacet
facet normal -0.702 0.712 0
outer loop
vertex 100.81 18.81 50.2
vertex 100.14 18.15 53.2
vertex 100.81 18.81 53.2
endloop
endfacet
facet normal -1 0.019 -0.011
outer loop
vertex 100.08 16.45 50.2
vertex 100.05 16.6 53.2
vertex 100.11 18.07 50.2
endloop
endfacet
facet normal -0.998 0.058 0.008
outer loop
vertex 100.11 18.07 50.2
vertex 100.05 16.6 53.2
vertex 100.14 18.15 53.2
endloop
endfacet
facet normal -0.815 -0.579 0.021
outer loop
vertex 100.32 16.22 53.2
vertex 100.05 16.6 53.2
vertex 100.08 16.45 50.2
endloop
endfacet
facet normal -0.199 -0.978 -0.059
outer loop
vertex 100.32 16.22 53.2
vertex 100.08 16.45 50.2
vertex 100.72 16.32 50.2
endloop
endfacet
facet normal 0.243 -0.97 0
outer loop
vertex 100.72 16.32 53.2
vertex 100.32 16.22 53.2
vertex 100.72 16.32 50.2
endloop
endfacet
facet normal 0.999 -0.036 0
outer loop
vertex 100.81 18.81 50.2
vertex 100.72 16.32 53.2
vertex 100.72 16.32 50.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 91.06 14.89 50.2
vertex 93.65 19.4 50.2
vertex 91.03 24.89 50.2
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex 91.03 24.89 50.2
vertex 93.65 19.4 50.2
vertex 93.64 20.96 50.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 91.03 24.89 50.2
vertex 93.64 20.96 50.2
vertex 93.64 23.18 50.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 91.06 14.89 50.2
vertex 93.66 14.89 50.2
vertex 93.65 19.4 50.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 93.64 20.96 50.2
vertex 93.65 19.4 50.2
vertex 94.31 21.14 50.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 94.31 21.14 50.2
vertex 93.65 19.4 50.2
vertex 94.27 19.26 50.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 94.27 19.26 50.2
vertex 95.42 20.12 50.2
vertex 94.31 21.14 50.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 95.42 20.12 50.2
vertex 94.27 19.26 50.2
vertex 94.45 14.89 50.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 95.42 20.12 50.2
vertex 94.45 14.89 50.2
vertex 96.86 14.9 50.2
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex 95.42 20.12 50.2
vertex 96.86 14.9 50.2
vertex 96.46 19.61 50.2
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex 96.46 19.61 50.2
vertex 96.86 14.9 50.2
vertex 96.74 19.15 50.2
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex 94.31 21.14 50.2
vertex 95.42 20.12 50.2
vertex 94.36 22.88 50.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 94.36 22.88 50.2
vertex 95.42 20.12 50.2
vertex 96.48 20.51 50.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 94.36 22.88 50.2
vertex 96.48 20.51 50.2
vertex 96.69 20.85 50.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 96.69 20.85 50.2
vertex 96.52 23.87 50.2
vertex 94.36 22.88 50.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 94.36 22.88 50.2
vertex 96.52 23.87 50.2
vertex 96.08 24.41 50.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 94.36 22.88 50.2
vertex 96.08 24.41 50.2
vertex 95.18 24.79 50.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 94.36 22.88 50.2
vertex 95.18 24.79 50.2
vertex 93.64 23.18 50.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 93.64 23.18 50.2
vertex 95.18 24.79 50.2
vertex 91.03 24.89 50.2
endloop
endfacet
facet normal 1 0.003 0
outer loop
vertex 91.03 24.89 53.2
vertex 91.06 14.89 53.2
vertex 91.03 24.89 50.2
endloop
endfacet
facet normal 1 0.003 0
outer loop
vertex 91.03 24.89 50.2
vertex 91.06 14.89 53.2
vertex 91.06 14.89 50.2
endloop
endfacet
facet normal -0.04 -0.999 -0.022
outer loop
vertex 95.18 24.79 50.2
vertex 95.52 24.71 53.2
vertex 91.03 24.89 53.2
endloop
endfacet
facet normal -0.024 -1 -0
outer loop
vertex 95.18 24.79 50.2
vertex 91.03 24.89 53.2
vertex 91.03 24.89 50.2
endloop
endfacet
facet normal -0.775 -0.632 0
outer loop
vertex 96.52 23.87 50.2
vertex 96.52 23.87 53.2
vertex 96.08 24.41 50.2
endloop
endfacet
facet normal -0.643 -0.765 -0.043
outer loop
vertex 96.08 24.41 50.2
vertex 96.52 23.87 53.2
vertex 95.52 24.71 53.2
endloop
endfacet
facet normal -0.389 -0.921 0.02
outer loop
vertex 96.08 24.41 50.2
vertex 95.52 24.71 53.2
vertex 95.18 24.79 50.2
endloop
endfacet
facet normal -0.995 -0.056 0.08
outer loop
vertex 96.69 20.85 50.2
vertex 96.84 22.48 53.2
vertex 96.52 23.87 50.2
endloop
endfacet
facet normal -0.975 -0.224 0
outer loop
vertex 96.52 23.87 50.2
vertex 96.84 22.48 53.2
vertex 96.52 23.87 53.2
endloop
endfacet
facet normal -0.851 0.525 -0.013
outer loop
vertex 96.48 20.51 50.2
vertex 96.38 20.42 53.2
vertex 96.69 20.85 50.2
endloop
endfacet
facet normal -0.887 0.461 -0.026
outer loop
vertex 96.69 20.85 50.2
vertex 96.38 20.42 53.2
vertex 96.78 21.19 53.2
endloop
endfacet
facet normal -0.999 0.046 0.025
outer loop
vertex 96.69 20.85 50.2
vertex 96.78 21.19 53.2
vertex 96.84 22.48 53.2
endloop
endfacet
facet normal -0.345 0.938 0
outer loop
vertex 95.42 20.12 50.2
vertex 95.42 20.12 53.2
vertex 96.48 20.51 50.2
endloop
endfacet
facet normal -0.298 0.954 0.019
outer loop
vertex 96.48 20.51 50.2
vertex 95.42 20.12 53.2
vertex 96.38 20.42 53.2
endloop
endfacet
facet normal -0.44 -0.898 0.02
outer loop
vertex 96.46 19.61 50.2
vertex 96.29 19.76 53.2
vertex 95.42 20.12 50.2
endloop
endfacet
facet normal -0.382 -0.924 0
outer loop
vertex 95.42 20.12 50.2
vertex 96.29 19.76 53.2
vertex 95.42 20.12 53.2
endloop
endfacet
facet normal -0.854 -0.52 -0.021
outer loop
vertex 96.74 19.15 50.2
vertex 96.8 18.93 53.2
vertex 96.46 19.61 50.2
endloop
endfacet
facet normal -0.852 -0.523 -0.022
outer loop
vertex 96.46 19.61 50.2
vertex 96.8 18.93 53.2
vertex 96.29 19.76 53.2
endloop
endfacet
facet normal -1 -0.015 0
outer loop
vertex 96.86 14.9 53.2
vertex 96.8 18.93 53.2
vertex 96.86 14.9 50.2
endloop
endfacet
facet normal -0.999 -0.028 0.018
outer loop
vertex 96.86 14.9 50.2
vertex 96.8 18.93 53.2
vertex 96.74 19.15 50.2
endloop
endfacet
facet normal -0.004 1 0
outer loop
vertex 94.45 14.89 53.2
vertex 96.86 14.9 53.2
vertex 94.45 14.89 50.2
endloop
endfacet
facet normal -0.004 1 0
outer loop
vertex 94.45 14.89 50.2
vertex 96.86 14.9 53.2
vertex 96.86 14.9 50.2
endloop
endfacet
facet normal 1 0.03 0
outer loop
vertex 94.32 19.19 53.2
vertex 94.45 14.89 53.2
vertex 94.45 14.89 50.2
endloop
endfacet
facet normal 0.999 0.041 -0.016
outer loop
vertex 94.27 19.26 50.2
vertex 94.32 19.19 53.2
vertex 94.45 14.89 50.2
endloop
endfacet
facet normal 0.299 0.954 -0
outer loop
vertex 93.65 19.4 50.2
vertex 93.65 19.4 53.2
vertex 94.32 19.19 53.2
endloop
endfacet
facet normal 0.22 0.975 0.019
outer loop
vertex 94.32 19.19 53.2
vertex 94.27 19.26 50.2
vertex 93.65 19.4 50.2
endloop
endfacet
facet normal -1 -0.002 0
outer loop
vertex 93.66 14.89 53.2
vertex 93.65 19.4 53.2
vertex 93.66 14.89 50.2
endloop
endfacet
facet normal -1 -0.002 -0
outer loop
vertex 93.66 14.89 50.2
vertex 93.65 19.4 53.2
vertex 93.65 19.4 50.2
endloop
endfacet
facet normal -0 1 0
outer loop
vertex 91.06 14.89 53.2
vertex 93.66 14.89 53.2
vertex 91.06 14.89 50.2
endloop
endfacet
facet normal -0 1 0
outer loop
vertex 91.06 14.89 50.2
vertex 93.66 14.89 53.2
vertex 93.66 14.89 50.2
endloop
endfacet
facet normal 0.277 0.961 -0
outer loop
vertex 93.64 23.18 50.2
vertex 93.64 23.18 53.2
vertex 94.3 22.99 53.2
endloop
endfacet
facet normal 0.384 0.923 -0.026
outer loop
vertex 93.64 23.18 50.2
vertex 94.3 22.99 53.2
vertex 94.36 22.88 50.2
endloop
endfacet
facet normal -1 0 -0
outer loop
vertex 93.64 20.96 53.2
vertex 93.64 23.18 53.2
vertex 93.64 20.96 50.2
endloop
endfacet
facet normal -1 0 0
outer loop
vertex 93.64 20.96 50.2
vertex 93.64 23.18 53.2
vertex 93.64 23.18 50.2
endloop
endfacet
facet normal 0.259 -0.964 0.054
outer loop
vertex 94.31 21.14 50.2
vertex 94.39 21.33 53.2
vertex 93.64 20.96 50.2
endloop
endfacet
facet normal 0.442 -0.897 0
outer loop
vertex 93.64 20.96 50.2
vertex 94.39 21.33 53.2
vertex 93.64 20.96 53.2
endloop
endfacet
facet normal 0.998 0.054 -0.03
outer loop
vertex 94.31 21.14 50.2
vertex 94.3 22.99 53.2
vertex 94.39 21.33 53.2
endloop
endfacet
facet normal 0.999 -0.029 0.021
outer loop
vertex 94.36 22.88 50.2
vertex 94.3 22.99 53.2
vertex 94.31 21.14 50.2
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
vertex 86.85 20.99 50.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 88.96 20.36 50.2
vertex 86.85 20.99 50.2
vertex 86.86 19.16 50.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 86.86 19.16 50.2
vertex 86.85 20.99 50.2
vertex 84.24 24.87 50.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 86.86 19.16 50.2
vertex 84.24 24.87 50.2
vertex 84.27 14.87 50.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 86.85 20.99 50.2
vertex 86.84 24.87 50.2
vertex 84.24 24.87 50.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 84.27 14.87 50.2
vertex 86.87 14.87 50.2
vertex 86.86 19.16 50.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 86.86 19.16 50.2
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
facet normal -0 -1 -0
outer loop
vertex 90.44 24.88 53.2
vertex 88 24.88 53.2
vertex 90.44 24.88 50.2
endloop
endfacet
facet normal -0 -1 -0
outer loop
vertex 90.44 24.88 50.2
vertex 88 24.88 53.2
vertex 88 24.88 50.2
endloop
endfacet
facet normal -0.95 0.311 0
outer loop
vertex 88.96 20.36 53.2
vertex 90.44 24.88 53.2
vertex 88.96 20.36 50.2
endloop
endfacet
facet normal -0.95 0.311 0
outer loop
vertex 88.96 20.36 50.2
vertex 90.44 24.88 53.2
vertex 90.44 24.88 50.2
endloop
endfacet
facet normal -0.958 -0.288 0
outer loop
vertex 90.61 14.88 53.2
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
facet normal -0 1 0
outer loop
vertex 87.92 14.88 53.2
vertex 90.61 14.88 53.2
vertex 87.92 14.88 50.2
endloop
endfacet
facet normal -0 1 0
outer loop
vertex 87.92 14.88 50.2
vertex 90.61 14.88 53.2
vertex 90.61 14.88 50.2
endloop
endfacet
facet normal 0.971 0.24 0
outer loop
vertex 86.86 19.16 53.2
vertex 87.92 14.88 53.2
vertex 86.86 19.16 50.2
endloop
endfacet
facet normal 0.971 0.24 0
outer loop
vertex 86.86 19.16 50.2
vertex 87.92 14.88 53.2
vertex 87.92 14.88 50.2
endloop
endfacet
facet normal -1 -0.002 0
outer loop
vertex 86.87 14.87 53.2
vertex 86.86 19.16 53.2
vertex 86.87 14.87 50.2
endloop
endfacet
facet normal -1 -0.002 -0
outer loop
vertex 86.87 14.87 50.2
vertex 86.86 19.16 53.2
vertex 86.86 19.16 50.2
endloop
endfacet
facet normal -0 1 0
outer loop
vertex 84.27 14.87 53.2
vertex 86.87 14.87 53.2
vertex 84.27 14.87 50.2
endloop
endfacet
facet normal -0 1 0
outer loop
vertex 84.27 14.87 50.2
vertex 86.87 14.87 53.2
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
facet normal -0 -1 -0
outer loop
vertex 86.84 24.87 53.2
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
facet normal -1 -0.003 0
outer loop
vertex 86.85 20.99 53.2
vertex 86.84 24.87 53.2
vertex 86.85 20.99 50.2
endloop
endfacet
facet normal -1 -0.003 -0
outer loop
vertex 86.85 20.99 50.2
vertex 86.84 24.87 53.2
vertex 86.84 24.87 50.2
endloop
endfacet
facet normal 0.959 -0.284 0
outer loop
vertex 88 24.88 53.2
vertex 86.85 20.99 53.2
vertex 88 24.88 50.2
endloop
endfacet
facet normal 0.959 -0.284 0
outer loop
vertex 88 24.88 50.2
vertex 86.85 20.99 53.2
vertex 86.85 20.99 50.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 80.81 21.83 50.2
vertex 83.22 21.84 50.2
vertex 80.75 23.14 50.2
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex 80.75 23.14 50.2
vertex 83.22 21.84 50.2
vertex 82.83 24.16 50.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 80.75 23.14 50.2
vertex 82.83 24.16 50.2
vertex 80.45 23.37 50.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 80.45 23.37 50.2
vertex 82.83 24.16 50.2
vertex 77.78 23.93 50.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 80.45 23.37 50.2
vertex 77.78 23.93 50.2
vertex 79.95 22.94 50.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 79.95 22.94 50.2
vertex 77.78 23.93 50.2
vertex 77.55 21.52 50.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 79.95 22.94 50.2
vertex 77.55 21.52 50.2
vertex 80 21.99 50.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 80 21.99 50.2
vertex 77.55 21.52 50.2
vertex 77.81 20.7 50.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 77.78 23.93 50.2
vertex 82.83 24.16 50.2
vertex 78.73 24.76 50.2
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex 78.73 24.76 50.2
vertex 82.83 24.16 50.2
vertex 82.03 24.74 50.2
endloop
endfacet
facet normal -0 -0 1
outer loop
vertex 78.73 24.76 50.2
vertex 82.03 24.74 50.2
vertex 80.56 25.06 50.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 80 21.99 50.2
vertex 77.81 20.7 50.2
vertex 80.79 18.23 50.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 80 21.99 50.2
vertex 80.79 18.23 50.2
vertex 82.69 19.9 50.2
endloop
endfacet
facet normal -0 0 1
outer loop
vertex 82.69 19.9 50.2
vertex 80.79 18.23 50.2
vertex 83.19 19.17 50.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 83.19 19.17 50.2
vertex 80.79 18.23 50.2
vertex 83.45 17.16 50.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 83.45 17.16 50.2
vertex 80.79 18.23 50.2
vertex 80.97 16.96 50.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 83.45 17.16 50.2
vertex 80.97 16.96 50.2
vertex 83.2 15.85 50.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 83.2 15.85 50.2
vertex 80.97 16.96 50.2
vertex 80.69 16.39 50.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 83.2 15.85 50.2
vertex 80.69 16.39 50.2
vertex 82.24 14.99 50.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 82.24 14.99 50.2
vertex 80.69 16.39 50.2
vertex 80.81 14.65 50.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 80.81 14.65 50.2
vertex 80.69 16.39 50.2
vertex 79.38 14.8 50.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 79.38 14.8 50.2
vertex 80.69 16.39 50.2
vertex 80.1 16.5 50.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 79.38 14.8 50.2
vertex 80.1 16.5 50.2
vertex 78.3 15.36 50.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 78.3 15.36 50.2
vertex 80.1 16.5 50.2
vertex 80 18.44 50.2
endloop
endfacet
facet normal 0 -0 1
outer loop
vertex 78.3 15.36 50.2
vertex 80 18.44 50.2
vertex 77.58 18.43 50.2
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 78.3 15.36 50.2
vertex 77.58 18.43 50.2
vertex 77.76 16.2 50.2
endloop
endfacet
facet normal -0.004 1 0
outer loop
vertex 80.81 21.83 53.2
vertex 83.22 21.84 53.2
vertex 80.81 21.83 50.2
endloop
endfacet
facet normal -0.004 1 0
outer loop
vertex 80.81 21.83 50.2
vertex 83.22 21.84 53.2
vertex 83.22 21.84 50.2
endloop
endfacet
facet normal 0.996 0.09 0.019
outer loop
vertex 80.75 23.14 50.2
vertex 80.68 23.27 53.2
vertex 80.81 21.83 53.2
endloop
endfacet
facet normal 0.999 0.046 0
outer loop
vertex 80.75 23.14 50.2
vertex 80.81 21.83 53.2
vertex 80.81 21.83 50.2
endloop
endfacet
facet normal 0.179 0.984 0.019
outer loop
vertex 80.45 23.37 50.2
vertex 80.24 23.35 53.2
vertex 80.68 23.27 53.2
endloop
endfacet
facet normal 0.608 0.793 -0.02
outer loop
vertex 80.68 23.27 53.2
vertex 80.75 23.14 50.2
vertex 80.45 23.37 50.2
endloop
endfacet
facet normal -0.652 0.758 -0.041
outer loop
vertex 80.24 23.35 53.2
vertex 80.45 23.37 50.2
vertex 79.95 22.94 50.2
endloop
endfacet
facet normal -0.999 0.033 0.012
outer loop
vertex 79.95 22.94 50.2
vertex 79.96 22.16 53.2
vertex 79.99 23.07 53.2
endloop
endfacet
facet normal -0.746 0.666 -0.019
outer loop
vertex 79.95 22.94 50.2
vertex 79.99 23.07 53.2
vertex 80.24 23.35 53.2
endloop
endfacet
facet normal -0.938 -0.346 0.007
outer loop
vertex 80 21.99 50.2
vertex 80.1 21.78 53.2
vertex 79.96 22.16 53.2
endloop
endfacet
facet normal -0.999 -0.053 -0.01
outer loop
vertex 80 21.99 50.2
vertex 79.96 22.16 53.2
vertex 79.95 22.94 50.2
endloop
endfacet
facet normal -0.643 -0.762 -0.078
outer loop
vertex 82.69 19.9 50.2
vertex 83.19 19.17 53.2
vertex 80.1 21.78 53.2
endloop
endfacet
facet normal -0.613 -0.789 -0.035
outer loop
vertex 82.69 19.9 50.2
vertex 80.1 21.78 53.2
vertex 80 21.99 50.2
endloop
endfacet
facet normal -0.989 -0.147 0.013
outer loop
vertex 83.45 17.16 50.2
vertex 83.45 17.42 53.2
vertex 83.19 19.17 53.2
endloop
endfacet
facet normal -0.992 -0.128 -0
outer loop
vertex 83.45 17.16 50.2
vertex 83.19 19.17 53.2
vertex 83.19 19.17 50.2
endloop
endfacet
facet normal -0.825 -0.565 0
outer loop
vertex 83.19 19.17 50.2
vertex 83.19 19.17 53.2
vertex 82.69 19.9 50.2
endloop
endfacet
facet normal -0.982 0.187 0.012
outer loop
vertex 83.2 15.85 50.2
vertex 83.26 15.98 53.2
vertex 83.45 17.16 50.2
endloop
endfacet
facet normal -0.991 0.131 -0.011
outer loop
vertex 83.45 17.16 50.2
vertex 83.26 15.98 53.2
vertex 83.45 17.42 53.2
endloop
endfacet
facet normal -0.576 0.818 0
outer loop
vertex 82.24 14.99 50.2
vertex 82.24 14.99 53.2
vertex 82.95 15.49 53.2
endloop
endfacet
facet normal -0.667 0.744 0.034
outer loop
vertex 82.24 14.99 50.2
vertex 82.95 15.49 53.2
vertex 83.2 15.85 50.2
endloop
endfacet
facet normal -0.845 0.535 -0.006
outer loop
vertex 83.2 15.85 50.2
vertex 82.95 15.49 53.2
vertex 83.26 15.98 53.2
endloop
endfacet
facet normal -0.066 0.995 -0.081
outer loop
vertex 80.81 14.65 50.2
vertex 79.38 14.8 53.2
vertex 82.24 14.99 53.2
endloop
endfacet
facet normal -0.231 0.973 0
outer loop
vertex 80.81 14.65 50.2
vertex 82.24 14.99 53.2
vertex 82.24 14.99 50.2
endloop
endfacet
facet normal 0.436 0.9 0.011
outer loop
vertex 78.45 15.25 53.2
vertex 79.38 14.8 53.2
vertex 78.3 15.36 50.2
endloop
endfacet
facet normal 0.46 0.888 0
outer loop
vertex 78.3 15.36 50.2
vertex 79.38 14.8 53.2
vertex 79.38 14.8 50.2
endloop
endfacet
facet normal 0.104 0.995 -0
outer loop
vertex 79.38 14.8 50.2
vertex 79.38 14.8 53.2
vertex 80.81 14.65 50.2
endloop
endfacet
facet normal 0.782 0.623 0.018
outer loop
vertex 77.76 16.2 50.2
vertex 77.82 16.04 53.2
vertex 78.45 15.25 53.2
endloop
endfacet
facet normal 0.841 0.541 -0.022
outer loop
vertex 77.76 16.2 50.2
vertex 78.45 15.25 53.2
vertex 78.3 15.36 50.2
endloop
endfacet
facet normal 0.995 0.1 0
outer loop
vertex 77.58 18.43 53.2
vertex 77.82 16.04 53.2
vertex 77.58 18.43 50.2
endloop
endfacet
facet normal 0.997 0.08 -0.016
outer loop
vertex 77.58 18.43 50.2
vertex 77.82 16.04 53.2
vertex 77.76 16.2 50.2
endloop
endfacet
facet normal 0.004 -1 0
outer loop
vertex 80 18.44 53.2
vertex 77.58 18.43 53.2
vertex 80 18.44 50.2
endloop
endfacet
facet normal 0.004 -1 0
outer loop
vertex 80 18.44 50.2
vertex 77.58 18.43 53.2
vertex 77.58 18.43 50.2
endloop
endfacet
facet normal -0.999 -0.051 -0
outer loop
vertex 80.1 16.5 53.2
vertex 80 18.44 53.2
vertex 80 18.44 50.2
endloop
endfacet
facet normal -0.999 -0.051 0
outer loop
vertex 80.1 16.5 50.2
vertex 80.1 16.5 53.2
vertex 80 18.44 50.2
endloop
endfacet
facet normal -0.183 -0.983 -0
outer loop
vertex 80.1 16.5 53.2
vertex 80.1 16.5 50.2
vertex 80.69 16.39 50.2
endloop
endfacet
facet normal -0.073 -0.997 0.022
outer loop
vertex 80.1 16.5 53.2
vertex 80.69 16.39 50.2
vertex 80.78 16.45 53.2
endloop
endfacet
facet normal 0.937 -0.349 0
outer loop
vertex 80.97 16.96 50.2
vertex 80.97 16.96 53.2
vertex 80.78 16.45 53.2
endloop
endfacet
facet normal 0.897 -0.441 -0.018
outer loop
vertex 80.97 16.96 50.2
vertex 80.78 16.45 53.2
vertex 80.69 16.39 50.2
endloop
endfacet
facet normal 0.996 0.085 -0.024
outer loop
vertex 80.79 18.23 50.2
vertex 80.88 18.01 53.2
vertex 80.97 16.96 53.2
endloop
endfacet
facet normal 0.99 0.14 0
outer loop
vertex 80.79 18.23 50.2
vertex 80.97 16.96 53.2
vertex 80.97 16.96 50.2
endloop
endfacet
facet normal 0.68 0.732 0.033
outer loop
vertex 80.79 18.23 50.2
vertex 79.75 19.06 53.2
vertex 80.88 18.01 53.2
endloop
endfacet
facet normal 0.638 0.77 0.029
outer loop
vertex 77.81 20.7 50.2
vertex 77.94 20.48 53.2
vertex 80.79 18.23 50.2
endloop
endfacet
facet normal 0.617 0.787 -0.004
outer loop
vertex 80.79 18.23 50.2
vertex 77.94 20.48 53.2
vertex 79.75 19.06 53.2
endloop
endfacet
facet normal 1 0.013 0
outer loop
vertex 77.53 23.02 53.2
vertex 77.55 21.52 53.2
vertex 77.55 21.52 50.2
endloop
endfacet
facet normal 0.953 0.302 -0
outer loop
vertex 77.55 21.52 50.2
vertex 77.55 21.52 53.2
vertex 77.81 20.7 50.2
endloop
endfacet
facet normal 0.936 0.351 -0.015
outer loop
vertex 77.81 20.7 50.2
vertex 77.55 21.52 53.2
vertex 77.94 20.48 53.2
endloop
endfacet
facet normal 0.964 -0.265 0
outer loop
vertex 77.78 23.93 50.2
vertex 77.78 23.93 53.2
vertex 77.53 23.02 53.2
endloop
endfacet
facet normal 0.994 -0.095 0.054
outer loop
vertex 77.78 23.93 50.2
vertex 77.53 23.02 53.2
vertex 77.55 21.52 50.2
endloop
endfacet
facet normal 0.658 -0.753 0.028
outer loop
vertex 78.73 24.76 50.2
vertex 78.42 24.6 53.2
vertex 77.78 23.93 50.2
endloop
endfacet
facet normal 0.723 -0.691 0
outer loop
vertex 77.78 23.93 50.2
vertex 78.42 24.6 53.2
vertex 77.78 23.93 53.2
endloop
endfacet
facet normal 0.162 -0.986 0.034
outer loop
vertex 80.56 25.06 50.2
vertex 79.86 25.05 53.2
vertex 78.73 24.76 50.2
endloop
endfacet
facet normal 0.298 -0.954 -0.02
outer loop
vertex 78.73 24.76 50.2
vertex 79.86 25.05 53.2
vertex 78.42 24.6 53.2
endloop
endfacet
facet normal -0.378 -0.926 -0.021
outer loop
vertex 82.03 24.74 50.2
vertex 82.5 24.48 53.2
vertex 81.25 24.99 53.2
endloop
endfacet
facet normal -0.213 -0.977 0.026
outer loop
vertex 82.03 24.74 50.2
vertex 81.25 24.99 53.2
vertex 80.56 25.06 50.2
endloop
endfacet
facet normal -0.043 -0.999 -0.013
outer loop
vertex 80.56 25.06 50.2
vertex 81.25 24.99 53.2
vertex 79.86 25.05 53.2
endloop
endfacet
facet normal -0.759 -0.651 -0.014
outer loop
vertex 82.83 24.16 50.2
vertex 82.98 23.92 53.2
vertex 82.5 24.48 53.2
endloop
endfacet
facet normal -0.587 -0.809 0.022
outer loop
vertex 82.83 24.16 50.2
vertex 82.5 24.48 53.2
vertex 82.03 24.74 50.2
endloop
endfacet
facet normal -0.986 -0.166 0
outer loop
vertex 83.22 21.84 50.2
vertex 83.22 21.84 53.2
vertex 82.83 24.16 50.2
endloop
endfacet
facet normal -0.993 -0.115 0.04
outer loop
vertex 82.83 24.16 50.2
vertex 83.22 21.84 53.2
vertex 82.98 23.92 53.2
endloop
endfacet
facet normal -0.996 0.082 0.023
outer loop
vertex 43.78 33.77 53.2
vertex 43.72 34.44 48.2
vertex 43.63 33.35 48.2
endloop
endfacet
facet normal -0.868 0.496 -0.016
outer loop
vertex 43.78 33.77 53.2
vertex 43.63 33.35 48.2
vertex 43.34 33 53.2
endloop
endfacet
facet normal -0.498 0.866 0.032
outer loop
vertex 43.34 33 53.2
vertex 43.63 33.35 48.2
vertex 42.5 32.7 48.2
endloop
endfacet
facet normal -0.417 0.909 0.016
outer loop
vertex 43.34 33 53.2
vertex 42.5 32.7 48.2
vertex 42.73 32.72 53.2
endloop
endfacet
facet normal 0.089 0.996 -0.008
outer loop
vertex 42.73 32.72 53.2
vertex 42.5 32.7 48.2
vertex 42.06 32.78 53.2
endloop
endfacet
facet normal 0.253 0.967 0.007
outer loop
vertex 42.06 32.78 53.2
vertex 42.5 32.7 48.2
vertex 41.85 32.87 48.2
endloop
endfacet
facet normal 0.561 0.827 -0.009
outer loop
vertex 42.06 32.78 53.2
vertex 41.85 32.87 48.2
vertex 41.5 33.16 53.2
endloop
endfacet
facet normal 0.771 0.637 0.017
outer loop
vertex 41.5 33.16 53.2
vertex 41.85 32.87 48.2
vertex 41.28 33.56 48.2
endloop
endfacet
facet normal 0.942 0.336 -0.015
outer loop
vertex 41.5 33.16 53.2
vertex 41.28 33.56 48.2
vertex 41.2 34 53.2
endloop
endfacet
facet normal 0.941 -0.336 0.045
outer loop
vertex 41.2 34 53.2
vertex 41.28 33.56 48.2
vertex 41.5 34.84 53.2
endloop
endfacet
facet normal 0.996 -0.082 -0.023
outer loop
vertex 41.5 34.84 53.2
vertex 41.28 33.56 48.2
vertex 41.37 34.65 48.2
endloop
endfacet
facet normal 0.561 -0.827 0.017
outer loop
vertex 41.5 34.84 53.2
vertex 41.37 34.65 48.2
vertex 42.06 35.22 53.2
endloop
endfacet
facet normal 0.637 -0.771 0
outer loop
vertex 42.06 35.22 53.2
vertex 41.37 34.65 48.2
vertex 42.06 35.22 48.2
endloop
endfacet
facet normal -0.169 -0.986 -0
outer loop
vertex 42.06 35.22 53.2
vertex 42.06 35.22 48.2
vertex 43.34 35 48.2
endloop
endfacet
facet normal -0.082 -0.996 0.023
outer loop
vertex 42.06 35.22 53.2
vertex 43.34 35 48.2
vertex 43.15 35.13 53.2
endloop
endfacet
facet normal -0.707 -0.707 -0.008
outer loop
vertex 43.15 35.13 53.2
vertex 43.34 35 48.2
vertex 43.63 34.65 53.2
endloop
endfacet
facet normal -0.827 -0.561 0.009
outer loop
vertex 43.63 34.65 53.2
vertex 43.34 35 48.2
vertex 43.72 34.44 48.2
endloop
endfacet
facet normal -0.986 -0.168 -0.011
outer loop
vertex 43.63 34.65 53.2
vertex 43.72 34.44 48.2
vertex 43.78 33.77 53.2
endloop
endfacet
facet normal -0.999 0 -0.034
outer loop
vertex 138.63 34.65 53.2
vertex 138.8 34 48.2
vertex 138.63 33.35 53.2
endloop
endfacet
facet normal -0.908 0.418 0.023
outer loop
vertex 138.63 33.35 53.2
vertex 138.8 34 48.2
vertex 138.34 33 48.2
endloop
endfacet
facet normal -0.707 0.707 -0.008
outer loop
vertex 138.63 33.35 53.2
vertex 138.34 33 48.2
vertex 138.15 32.87 53.2
endloop
endfacet
facet normal -0.336 0.942 0.012
outer loop
vertex 138.15 32.87 53.2
vertex 138.34 33 48.2
vertex 137.5 32.7 48.2
endloop
endfacet
facet normal -0.168 0.986 -0.012
outer loop
vertex 138.15 32.87 53.2
vertex 137.5 32.7 48.2
vertex 137.27 32.72 53.2
endloop
endfacet
facet normal 0.253 0.967 0.008
outer loop
vertex 137.27 32.72 53.2
vertex 137.5 32.7 48.2
vertex 136.85 32.87 48.2
endloop
endfacet
facet normal 0.417 0.909 -0.008
outer loop
vertex 137.27 32.72 53.2
vertex 136.85 32.87 48.2
vertex 136.66 33 53.2
endloop
endfacet
facet normal 0.771 0.637 0.013
outer loop
vertex 136.66 33 53.2
vertex 136.85 32.87 48.2
vertex 136.28 33.56 48.2
endloop
endfacet
facet normal 0.868 0.496 -0.01
outer loop
vertex 136.66 33 53.2
vertex 136.28 33.56 48.2
vertex 136.22 33.77 53.2
endloop
endfacet
facet normal 0.986 -0.168 0.019
outer loop
vertex 136.22 33.77 53.2
vertex 136.28 33.56 48.2
vertex 136.37 34.65 53.2
endloop
endfacet
facet normal 0.997 -0.082 0
outer loop
vertex 136.37 34.65 53.2
vertex 136.28 33.56 48.2
vertex 136.37 34.65 48.2
endloop
endfacet
facet normal 0.707 -0.707 0
outer loop
vertex 136.37 34.65 53.2
vertex 136.37 34.65 48.2
vertex 136.85 35.13 53.2
endloop
endfacet
facet normal 0.637 -0.771 0.013
outer loop
vertex 136.85 35.13 53.2
vertex 136.37 34.65 48.2
vertex 137.06 35.22 48.2
endloop
endfacet
facet normal 0.253 -0.967 -0.007
outer loop
vertex 136.85 35.13 53.2
vertex 137.06 35.22 48.2
vertex 137.5 35.3 53.2
endloop
endfacet
facet normal -0.082 -0.996 0.023
outer loop
vertex 137.5 35.3 53.2
vertex 137.06 35.22 48.2
vertex 138.15 35.13 48.2
endloop
endfacet
facet normal -0.253 -0.967 0
outer loop
vertex 137.5 35.3 53.2
vertex 138.15 35.13 48.2
vertex 138.15 35.13 53.2
endloop
endfacet
facet normal -0.707 -0.707 -0
outer loop
vertex 138.15 35.13 53.2
vertex 138.15 35.13 48.2
vertex 138.63 34.65 53.2
endloop
endfacet
facet normal -0.707 -0.707 0
outer loop
vertex 138.63 34.65 53.2
vertex 138.15 35.13 48.2
vertex 138.63 34.65 48.2
endloop
endfacet
facet normal -0.967 -0.253 -0
outer loop
vertex 138.63 34.65 53.2
vertex 138.63 34.65 48.2
vertex 138.8 34 48.2
endloop
endfacet
facet normal -0.996 -0.082 -0.015
outer loop
vertex 43.63 -33.35 53.2
vertex 43.78 -34.23 48.2
vertex 43.72 -34.44 53.2
endloop
endfacet
facet normal -0.909 0.417 0.007
outer loop
vertex 43.72 -34.44 53.2
vertex 43.78 -34.23 48.2
vertex 43.5 -34.84 48.2
endloop
endfacet
facet normal -0.771 0.637 -0.017
outer loop
vertex 43.72 -34.44 53.2
vertex 43.5 -34.84 48.2
vertex 43.15 -35.13 53.2
endloop
endfacet
facet normal -0.496 0.868 0.016
outer loop
vertex 43.15 -35.13 53.2
vertex 43.5 -34.84 48.2
vertex 42.73 -35.28 48.2
endloop
endfacet
facet normal -0.168 0.986 -0.015
outer loop
vertex 43.15 -35.13 53.2
vertex 42.73 -35.28 48.2
vertex 42.27 -35.28 53.2
endloop
endfacet
facet normal 0.168 0.986 0.015
outer loop
vertex 42.27 -35.28 53.2
vertex 42.73 -35.28 48.2
vertex 41.85 -35.13 48.2
endloop
endfacet
facet normal 0.573 0.819 -0.024
outer loop
vertex 42.27 -35.28 53.2
vertex 41.85 -35.13 48.2
vertex 41.37 -34.65 53.2
endloop
endfacet
facet normal 0.707 0.707 0
outer loop
vertex 41.37 -34.65 53.2
vertex 41.85 -35.13 48.2
vertex 41.37 -34.65 48.2
endloop
endfacet
facet normal 0.986 0.168 0
outer loop
vertex 41.37 -34.65 53.2
vertex 41.37 -34.65 48.2
vertex 41.22 -33.77 53.2
endloop
endfacet
facet normal 1 -0 0.03
outer loop
vertex 41.22 -33.77 53.2
vertex 41.37 -34.65 48.2
vertex 41.37 -33.35 48.2
endloop
endfacet
facet normal 0.909 -0.417 -0.008
outer loop
vertex 41.22 -33.77 53.2
vertex 41.37 -33.35 48.2
vertex 41.5 -33.16 53.2
endloop
endfacet
facet normal 0.707 -0.707 0.008
outer loop
vertex 41.5 -33.16 53.2
vertex 41.37 -33.35 48.2
vertex 41.85 -32.87 48.2
endloop
endfacet
facet normal 0.496 -0.868 -0.016
outer loop
vertex 41.5 -33.16 53.2
vertex 41.85 -32.87 48.2
vertex 42.27 -32.72 53.2
endloop
endfacet
facet normal 0.168 -0.986 0.015
outer loop
vertex 42.27 -32.72 53.2
vertex 41.85 -32.87 48.2
vertex 42.73 -32.72 48.2
endloop
endfacet
facet normal -0.417 -0.908 -0.038
outer loop
vertex 42.27 -32.72 53.2
vertex 42.73 -32.72 48.2
vertex 43.34 -33 48.2
endloop
endfacet
facet normal -0.42 -0.907 -0.039
outer loop
vertex 42.27 -32.72 53.2
vertex 43.34 -33 48.2
vertex 43.63 -33.35 53.2
endloop
endfacet
facet normal -0.941 -0.337 0.031
outer loop
vertex 43.63 -33.35 53.2
vertex 43.34 -33 48.2
vertex 43.78 -34.23 48.2
endloop
endfacet
facet normal -0.996 -0.082 0.023
outer loop
vertex 138.8 -34 53.2
vertex 138.63 -33.35 48.2
vertex 138.72 -34.44 48.2
endloop
endfacet
facet normal -0.967 0.253 -0.007
outer loop
vertex 138.8 -34 53.2
vertex 138.72 -34.44 48.2
vertex 138.63 -34.65 53.2
endloop
endfacet
facet normal -0.771 0.637 0.013
outer loop
vertex 138.63 -34.65 53.2
vertex 138.72 -34.44 48.2
vertex 138.15 -35.13 48.2
endloop
endfacet
facet normal -0.707 0.707 0
outer loop
vertex 138.63 -34.65 53.2
vertex 138.15 -35.13 48.2
vertex 138.15 -35.13 53.2
endloop
endfacet
facet normal -0.168 0.986 0
outer loop
vertex 138.15 -35.13 53.2
vertex 138.15 -35.13 48.2
vertex 137.27 -35.28 53.2
endloop
endfacet
facet normal -0.168 0.986 0
outer loop
vertex 137.27 -35.28 53.2
vertex 138.15 -35.13 48.2
vertex 137.27 -35.28 48.2
endloop
endfacet
facet normal 0.336 0.942 0
outer loop
vertex 137.27 -35.28 53.2
vertex 137.27 -35.28 48.2
vertex 136.85 -35.13 53.2
endloop
endfacet
facet normal 0.417 0.909 0.008
outer loop
vertex 136.85 -35.13 53.2
vertex 137.27 -35.28 48.2
vertex 136.66 -35 48.2
endloop
endfacet
facet normal 0.819 0.573 -0.016
outer loop
vertex 136.85 -35.13 53.2
vertex 136.66 -35 48.2
vertex 136.22 -34.23 53.2
endloop
endfacet
facet normal 0.868 0.496 0
outer loop
vertex 136.22 -34.23 53.2
vertex 136.66 -35 48.2
vertex 136.22 -34.23 48.2
endloop
endfacet
facet normal 0.996 -0.089 0
outer loop
vertex 136.22 -34.23 53.2
vertex 136.22 -34.23 48.2
vertex 136.28 -33.56 53.2
endloop
endfacet
facet normal 0.986 -0.168 0.011
outer loop
vertex 136.28 -33.56 53.2
vertex 136.22 -34.23 48.2
vertex 136.37 -33.35 48.2
endloop
endfacet
facet normal 0.771 -0.637 -0.013
outer loop
vertex 136.28 -33.56 53.2
vertex 136.37 -33.35 48.2
vertex 136.85 -32.87 53.2
endloop
endfacet
facet normal 0.573 -0.819 0.024
outer loop
vertex 136.85 -32.87 53.2
vertex 136.37 -33.35 48.2
vertex 137.27 -32.72 48.2
endloop
endfacet
facet normal 0.253 -0.967 -0.008
outer loop
vertex 136.85 -32.87 53.2
vertex 137.27 -32.72 48.2
vertex 137.5 -32.7 53.2
endloop
endfacet
facet normal -0.168 -0.986 0.012
outer loop
vertex 137.5 -32.7 53.2
vertex 137.27 -32.72 48.2
vertex 138.15 -32.87 48.2
endloop
endfacet
facet normal -0.498 -0.866 -0.035
outer loop
vertex 137.5 -32.7 53.2
vertex 138.15 -32.87 48.2
vertex 138.63 -33.35 53.2
endloop
endfacet
facet normal -0.707 -0.707 0
outer loop
vertex 138.63 -33.35 53.2
vertex 138.15 -32.87 48.2
vertex 138.63 -33.35 48.2
endloop
endfacet
facet normal -0.967 -0.253 -0
outer loop
vertex 138.63 -33.35 53.2
vertex 138.63 -33.35 48.2
vertex 138.8 -34 53.2
endloop
endfacet
facet normal -0.266 0.964 -0.012
outer loop
vertex 136.71 37.92 53.2
vertex 137.15 37.98 48.2
vertex 132.62 36.73 48.2
endloop
endfacet
facet normal -0.248 0.968 -0.028
outer loop
vertex 136.71 37.92 53.2
vertex 132.62 36.73 48.2
vertex 127.05 35.45 53.2
endloop
endfacet
facet normal -0.224 0.975 0
outer loop
vertex 127.05 35.45 53.2
vertex 132.62 36.73 48.2
vertex 127.05 35.45 48.2
endloop
endfacet
facet normal -0.154 0.988 0
outer loop
vertex 127.05 35.45 53.2
vertex 127.05 35.45 48.2
vertex 121.4 34.57 48.2
endloop
endfacet
facet normal -0.119 0.992 -0.04
outer loop
vertex 127.05 35.45 53.2
vertex 121.4 34.57 48.2
vertex 115.7 34.09 53.2
endloop
endfacet
facet normal -0.084 0.996 0
outer loop
vertex 115.7 34.09 53.2
vertex 121.4 34.57 48.2
vertex 115.7 34.09 48.2
endloop
endfacet
facet normal 0.166 -0.986 0
outer loop
vertex 137.5 30 53.2
vertex 137.5 30 48.2
vertex 138.81 30.22 48.2
endloop
endfacet
facet normal 0.221 -0.975 0.015
outer loop
vertex 137.5 30 53.2
vertex 138.81 30.22 48.2
vertex 139.22 30.39 53.2
endloop
endfacet
facet normal 0.429 -0.903 -0.004
outer loop
vertex 139.22 30.39 53.2
vertex 138.81 30.22 48.2
vertex 139.61 30.6 48.2
endloop
endfacet
facet normal 0.617 -0.787 0.015
outer loop
vertex 139.22 30.39 53.2
vertex 139.61 30.6 48.2
vertex 140.61 31.48 53.2
endloop
endfacet
facet normal 0.661 -0.751 0
outer loop
vertex 140.61 31.48 53.2
vertex 139.61 30.6 48.2
vertex 140.61 31.48 48.2
endloop
endfacet
facet normal 0.898 -0.44 0
outer loop
vertex 140.61 31.48 53.2
vertex 140.61 31.48 48.2
vertex 141.39 33.07 53.2
endloop
endfacet
facet normal 0.898 -0.44 0
outer loop
vertex 141.39 33.07 53.2
vertex 140.61 31.48 48.2
vertex 141.39 33.07 48.2
endloop
endfacet
facet normal 0.998 -0.068 0
outer loop
vertex 141.39 33.07 53.2
vertex 141.39 33.07 48.2
vertex 141.48 34.4 53.2
endloop
endfacet
facet normal 1 -0.011 -0.015
outer loop
vertex 141.48 34.4 53.2
vertex 141.39 33.07 48.2
vertex 141.41 34.84 48.2
endloop
endfacet
facet normal 0.948 0.318 0.015
outer loop
vertex 141.48 34.4 53.2
vertex 141.41 34.84 48.2
vertex 140.92 36.07 53.2
endloop
endfacet
facet normal 0.908 0.42 -0.014
outer loop
vertex 140.92 36.07 53.2
vertex 141.41 34.84 48.2
vertex 140.67 36.44 48.2
endloop
endfacet
facet normal 0.718 0.696 0.016
outer loop
vertex 140.92 36.07 53.2
vertex 140.67 36.44 48.2
vertex 139.69 37.34 53.2
endloop
endfacet
facet normal 0.676 0.737 0
outer loop
vertex 139.69 37.34 53.2
vertex 140.67 36.44 48.2
vertex 139.69 37.34 48.2
endloop
endfacet
facet normal 0.461 0.888 0
outer loop
vertex 139.69 37.34 53.2
vertex 139.69 37.34 48.2
vertex 138.9 37.75 53.2
endloop
endfacet
facet normal 0.352 0.936 -0.021
outer loop
vertex 138.9 37.75 53.2
vertex 139.69 37.34 48.2
vertex 138.04 37.96 48.2
endloop
endfacet
facet normal 0.189 0.982 0.009
outer loop
vertex 138.9 37.75 53.2
vertex 138.04 37.96 48.2
vertex 137.6 38 53.2
endloop
endfacet
facet normal 0.022 1 -0.006
outer loop
vertex 137.6 38 53.2
vertex 138.04 37.96 48.2
vertex 137.15 37.98 48.2
endloop
endfacet
facet normal -0.09 0.996 0.004
outer loop
vertex 137.6 38 53.2
vertex 137.15 37.98 48.2
vertex 136.71 37.92 53.2
endloop
endfacet
facet normal 1 0 -0
outer loop
vertex 137.5 -30 48.2
vertex 137.5 30 48.2
vertex 137.5 -30 53.2
endloop
endfacet
facet normal 1 -0 0
outer loop
vertex 137.5 -30 53.2
vertex 137.5 30 48.2
vertex 137.5 30 53.2
endloop
endfacet
facet normal 0.13 -0.991 0.016
outer loop
vertex 137.15 -37.98 53.2
vertex 137.6 -38 48.2
vertex 138.9 -37.75 53.2
endloop
endfacet
facet normal 0.189 -0.982 0
outer loop
vertex 138.9 -37.75 53.2
vertex 137.6 -38 48.2
vertex 138.9 -37.75 48.2
endloop
endfacet
facet normal 0.503 -0.864 0
outer loop
vertex 138.9 -37.75 53.2
vertex 138.9 -37.75 48.2
vertex 140.05 -37.08 53.2
endloop
endfacet
facet normal 0.548 -0.836 -0.014
outer loop
vertex 140.05 -37.08 53.2
vertex 138.9 -37.75 48.2
vertex 140.38 -36.78 48.2
endloop
endfacet
facet normal 0.718 -0.696 0.006
outer loop
vertex 140.05 -37.08 53.2
vertex 140.38 -36.78 48.2
vertex 140.67 -36.44 53.2
endloop
endfacet
facet normal 0.907 -0.42 -0.024
outer loop
vertex 140.67 -36.44 53.2
vertex 140.38 -36.78 48.2
vertex 141.41 -34.84 53.2
endloop
endfacet
facet normal 0.856 -0.516 0.024
outer loop
vertex 141.41 -34.84 53.2
vertex 140.38 -36.78 48.2
vertex 141.29 -35.27 48.2
endloop
endfacet
facet normal 0.988 -0.157 -0.01
outer loop
vertex 141.41 -34.84 53.2
vertex 141.29 -35.27 48.2
vertex 141.5 -33.95 48.2
endloop
endfacet
facet normal 1 0.011 0.02
outer loop
vertex 141.41 -34.84 53.2
vertex 141.5 -33.95 48.2
vertex 141.39 -33.07 53.2
endloop
endfacet
facet normal 0.992 0.124 0
outer loop
vertex 141.39 -33.07 53.2
vertex 141.5 -33.95 48.2
vertex 141.39 -33.07 48.2
endloop
endfacet
facet normal 0.898 0.44 0
outer loop
vertex 141.39 -33.07 53.2
vertex 141.39 -33.07 48.2
vertex 140.61 -31.48 53.2
endloop
endfacet
facet normal 0.898 0.44 0
outer loop
vertex 140.61 -31.48 53.2
vertex 141.39 -33.07 48.2
vertex 140.61 -31.48 48.2
endloop
endfacet
facet normal 0.701 0.713 0
outer loop
vertex 140.61 -31.48 53.2
vertex 140.61 -31.48 48.2
vertex 139.98 -30.86 53.2
endloop
endfacet
facet normal 0.661 0.751 -0.01
outer loop
vertex 139.98 -30.86 53.2
vertex 140.61 -31.48 48.2
vertex 139.61 -30.6 48.2
endloop
endfacet
facet normal 0.48 0.877 0.01
outer loop
vertex 139.98 -30.86 53.2
vertex 139.61 -30.6 48.2
vertex 138.81 -30.22 53.2
endloop
endfacet
facet normal 0.377 0.926 -0.01
outer loop
vertex 138.81 -30.22 53.2
vertex 139.61 -30.6 48.2
vertex 138.38 -30.1 48.2
endloop
endfacet
facet normal 0.166 0.986 0.009
outer loop
vertex 138.81 -30.22 53.2
vertex 138.38 -30.1 48.2
vertex 137.5 -30 53.2
endloop
endfacet
facet normal 0.113 0.994 0
outer loop
vertex 137.5 -30 53.2
vertex 138.38 -30.1 48.2
vertex 137.5 -30 48.2
endloop
endfacet
facet normal -0.047 -0.999 0.004
outer loop
vertex 115.7 -34.09 53.2
vertex 113.79 -34.02 48.2
vertex 117.6 -34.2 48.2
endloop
endfacet
facet normal -0.119 -0.993 -0.023
outer loop
vertex 115.7 -34.09 53.2
vertex 117.6 -34.2 48.2
vertex 127.05 -35.45 53.2
endloop
endfacet
facet normal -0.119 -0.993 -0.023
outer loop
vertex 127.05 -35.45 53.2
vertex 117.6 -34.2 48.2
vertex 125.17 -35.11 48.2
endloop
endfacet
facet normal -0.201 -0.98 0.009
outer loop
vertex 127.05 -35.45 53.2
vertex 125.17 -35.11 48.2
vertex 130.77 -36.26 48.2
endloop
endfacet
facet normal -0.224 -0.975 -0.009
outer loop
vertex 127.05 -35.45 53.2
vertex 130.77 -36.26 48.2
vertex 132.62 -36.73 53.2
endloop
endfacet
facet normal -0.266 -0.964 0.008
outer loop
vertex 132.62 -36.73 53.2
vertex 130.77 -36.26 48.2
vertex 137.15 -37.98 53.2
endloop
endfacet
facet normal -0.247 -0.969 -0.018
outer loop
vertex 137.15 -37.98 53.2
vertex 130.77 -36.26 48.2
vertex 137.6 -38 48.2
endloop
endfacet
facet normal 0.001 -1 0.013
outer loop
vertex 64.3 -34.09 48.2
vertex 113.79 -34.02 48.2
vertex 66.21 -34.02 53.2
endloop
endfacet
facet normal -0.001 -1 -0.013
outer loop
vertex 66.21 -34.02 53.2
vertex 113.79 -34.02 48.2
vertex 115.7 -34.09 53.2
endloop
endfacet
facet normal 0.287 -0.958 0
outer loop
vertex 43.3 -37.92 53.2
vertex 43.3 -37.92 48.2
vertex 45.54 -37.25 53.2
endloop
endfacet
facet normal 0.27 -0.963 0.008
outer loop
vertex 45.54 -37.25 53.2
vertex 43.3 -37.92 48.2
vertex 49.22 -36.26 48.2
endloop
endfacet
facet normal 0.236 -0.972 -0.019
outer loop
vertex 45.54 -37.25 53.2
vertex 49.22 -36.26 48.2
vertex 52.95 -35.45 53.2
endloop
endfacet
facet normal 0.189 -0.982 0.018
outer loop
vertex 52.95 -35.45 53.2
vertex 49.22 -36.26 48.2
vertex 56.71 -34.82 48.2
endloop
endfacet
facet normal 0.143 -0.99 -0.017
outer loop
vertex 52.95 -35.45 53.2
vertex 56.71 -34.82 48.2
vertex 60.5 -34.36 53.2
endloop
endfacet
facet normal 0.096 -0.995 0.019
outer loop
vertex 60.5 -34.36 53.2
vertex 56.71 -34.82 48.2
vertex 64.3 -34.09 48.2
endloop
endfacet
facet normal 0.059 -0.998 -0.009
outer loop
vertex 60.5 -34.36 53.2
vertex 64.3 -34.09 48.2
vertex 66.21 -34.02 53.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 56.5 -29 48.2
vertex 42.48 -10.29 48.2
vertex 56.5 3 48.2
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 123.5 -29 48.2
vertex 64.3 -34.09 48.2
vertex 56.5 -29 48.2
endloop
endfacet
facet normal -0 -0 -1
outer loop
vertex 123.5 3 48.2
vertex 137.5 -30 48.2
vertex 123.5 -29 48.2
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 123.5 -29 48.2
vertex 137.5 -30 48.2
vertex 136.37 -33.35 48.2
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 123.5 -29 48.2
vertex 136.37 -33.35 48.2
vertex 130.77 -36.26 48.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 56.5 3 48.2
vertex 115.7 34.09 48.2
vertex 123.5 3 48.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 123.5 3 48.2
vertex 115.7 34.09 48.2
vertex 121.4 34.57 48.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 123.5 3 48.2
vertex 121.4 34.57 48.2
vertex 137.5 30 48.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 121.4 34.57 48.2
vertex 127.05 35.45 48.2
vertex 137.5 30 48.2
endloop
endfacet
facet normal -0 -0 -1
outer loop
vertex 132.62 36.73 48.2
vertex 136.28 33.56 48.2
vertex 127.05 35.45 48.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 127.05 35.45 48.2
vertex 136.28 33.56 48.2
vertex 136.85 32.87 48.2
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 132.62 36.73 48.2
vertex 136.37 34.65 48.2
vertex 136.28 33.56 48.2
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 137.15 37.98 48.2
vertex 137.06 35.22 48.2
vertex 132.62 36.73 48.2
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 132.62 36.73 48.2
vertex 137.06 35.22 48.2
vertex 136.37 34.65 48.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 137.06 35.22 48.2
vertex 137.15 37.98 48.2
vertex 138.15 35.13 48.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 137.15 37.98 48.2
vertex 138.04 37.96 48.2
vertex 138.15 35.13 48.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 138.15 35.13 48.2
vertex 138.04 37.96 48.2
vertex 139.69 37.34 48.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 138.15 35.13 48.2
vertex 139.69 37.34 48.2
vertex 140.67 36.44 48.2
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 138.15 35.13 48.2
vertex 140.67 36.44 48.2
vertex 138.63 34.65 48.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 138.63 34.65 48.2
vertex 140.67 36.44 48.2
vertex 141.41 34.84 48.2
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 138.63 34.65 48.2
vertex 141.41 34.84 48.2
vertex 138.8 34 48.2
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 138.8 34 48.2
vertex 141.41 34.84 48.2
vertex 141.39 33.07 48.2
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 138.8 34 48.2
vertex 141.39 33.07 48.2
vertex 138.34 33 48.2
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 138.34 33 48.2
vertex 141.39 33.07 48.2
vertex 140.61 31.48 48.2
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 138.34 33 48.2
vertex 140.61 31.48 48.2
vertex 139.61 30.6 48.2
endloop
endfacet
facet normal -0 -0 -1
outer loop
vertex 138.34 33 48.2
vertex 139.61 30.6 48.2
vertex 137.5 32.7 48.2
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 137.5 32.7 48.2
vertex 139.61 30.6 48.2
vertex 138.81 30.22 48.2
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 137.5 32.7 48.2
vertex 138.81 30.22 48.2
vertex 137.5 30 48.2
endloop
endfacet
facet normal -0 -0 -1
outer loop
vertex 137.5 30 48.2
vertex 137.5 -30 48.2
vertex 123.5 3 48.2
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 137.5 -30 48.2
vertex 138.38 -30.1 48.2
vertex 137.27 -32.72 48.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 137.27 -32.72 48.2
vertex 138.38 -30.1 48.2
vertex 139.61 -30.6 48.2
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 137.27 -32.72 48.2
vertex 139.61 -30.6 48.2
vertex 138.15 -32.87 48.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 138.15 -32.87 48.2
vertex 139.61 -30.6 48.2
vertex 140.61 -31.48 48.2
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 138.15 -32.87 48.2
vertex 140.61 -31.48 48.2
vertex 138.63 -33.35 48.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 138.63 -33.35 48.2
vertex 140.61 -31.48 48.2
vertex 141.39 -33.07 48.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 138.63 -33.35 48.2
vertex 141.39 -33.07 48.2
vertex 141.5 -33.95 48.2
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 138.63 -33.35 48.2
vertex 141.5 -33.95 48.2
vertex 138.72 -34.44 48.2
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 138.72 -34.44 48.2
vertex 141.5 -33.95 48.2
vertex 141.29 -35.27 48.2
endloop
endfacet
facet normal -0 -0 -1
outer loop
vertex 138.72 -34.44 48.2
vertex 141.29 -35.27 48.2
vertex 138.15 -35.13 48.2
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 138.15 -35.13 48.2
vertex 141.29 -35.27 48.2
vertex 140.38 -36.78 48.2
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 138.15 -35.13 48.2
vertex 140.38 -36.78 48.2
vertex 138.9 -37.75 48.2
endloop
endfacet
facet normal -0 -0 -1
outer loop
vertex 138.15 -35.13 48.2
vertex 138.9 -37.75 48.2
vertex 137.27 -35.28 48.2
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 137.27 -35.28 48.2
vertex 138.9 -37.75 48.2
vertex 137.6 -38 48.2
endloop
endfacet
facet normal -0 -0 -1
outer loop
vertex 137.27 -35.28 48.2
vertex 137.6 -38 48.2
vertex 130.77 -36.26 48.2
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 137.27 -35.28 48.2
vertex 130.77 -36.26 48.2
vertex 136.66 -35 48.2
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 136.66 -35 48.2
vertex 130.77 -36.26 48.2
vertex 136.22 -34.23 48.2
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 136.22 -34.23 48.2
vertex 130.77 -36.26 48.2
vertex 136.37 -33.35 48.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 130.77 -36.26 48.2
vertex 125.17 -35.11 48.2
vertex 123.5 -29 48.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 125.17 -35.11 48.2
vertex 117.6 -34.2 48.2
vertex 123.5 -29 48.2
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 123.5 -29 48.2
vertex 117.6 -34.2 48.2
vertex 113.79 -34.02 48.2
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 113.79 -34.02 48.2
vertex 64.3 -34.09 48.2
vertex 123.5 -29 48.2
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 56.5 -29 48.2
vertex 64.3 -34.09 48.2
vertex 56.71 -34.82 48.2
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 56.5 -29 48.2
vertex 56.71 -34.82 48.2
vertex 49.22 -36.26 48.2
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 56.5 -29 48.2
vertex 49.22 -36.26 48.2
vertex 43.34 -33 48.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 49.22 -36.26 48.2
vertex 43.78 -34.23 48.2
vertex 43.34 -33 48.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 43.3 -37.92 48.2
vertex 43.5 -34.84 48.2
vertex 49.22 -36.26 48.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 49.22 -36.26 48.2
vertex 43.5 -34.84 48.2
vertex 43.78 -34.23 48.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 43.3 -37.92 48.2
vertex 42.73 -35.28 48.2
vertex 43.5 -34.84 48.2
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 42.73 -35.28 48.2
vertex 43.3 -37.92 48.2
vertex 41.99 -37.97 48.2
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 42.73 -35.28 48.2
vertex 41.99 -37.97 48.2
vertex 40.74 -37.59 48.2
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 42.73 -35.28 48.2
vertex 40.74 -37.59 48.2
vertex 41.85 -35.13 48.2
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 41.85 -35.13 48.2
vertex 40.74 -37.59 48.2
vertex 40 -37.12 48.2
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 41.85 -35.13 48.2
vertex 40 -37.12 48.2
vertex 38.91 -35.76 48.2
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 41.85 -35.13 48.2
vertex 38.91 -35.76 48.2
vertex 41.37 -34.65 48.2
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 41.37 -34.65 48.2
vertex 38.91 -35.76 48.2
vertex 38.5 -34.07 48.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 41.37 -34.65 48.2
vertex 38.5 -34.07 48.2
vertex 41.37 -33.35 48.2
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 41.37 -33.35 48.2
vertex 38.5 -34.07 48.2
vertex 41.85 -32.87 48.2
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 41.85 -32.87 48.2
vertex 38.5 -34.07 48.2
vertex 39.77 -29.12 48.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 41.85 -32.87 48.2
vertex 39.77 -29.12 48.2
vertex 42.73 -32.72 48.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 42.73 -32.72 48.2
vertex 39.77 -29.12 48.2
vertex 43.34 -33 48.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 43.34 -33 48.2
vertex 39.77 -29.12 48.2
vertex 56.5 -29 48.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 39.77 -29.12 48.2
vertex 41.39 -21.67 48.2
vertex 56.5 -29 48.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 41.39 -21.67 48.2
vertex 42.48 -10.29 48.2
vertex 56.5 -29 48.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 42.48 -10.29 48.2
vertex 42.48 10.29 48.2
vertex 56.5 3 48.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 42.48 10.29 48.2
vertex 41.93 17.9 48.2
vertex 56.5 3 48.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 56.5 3 48.2
vertex 41.93 17.9 48.2
vertex 66.21 34.02 48.2
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 66.21 34.02 48.2
vertex 41.93 17.9 48.2
vertex 54.83 35.11 48.2
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 54.83 35.11 48.2
vertex 41.93 17.9 48.2
vertex 40.67 25.42 48.2
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 54.83 35.11 48.2
vertex 40.67 25.42 48.2
vertex 43.63 33.35 48.2
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 43.63 33.35 48.2
vertex 40.67 25.42 48.2
vertex 42.5 32.7 48.2
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 42.5 32.7 48.2
vertex 40.67 25.42 48.2
vertex 41.85 32.87 48.2
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 41.85 32.87 48.2
vertex 40.67 25.42 48.2
vertex 38.58 33.2 48.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 41.85 32.87 48.2
vertex 38.58 33.2 48.2
vertex 41.28 33.56 48.2
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 41.28 33.56 48.2
vertex 38.58 33.2 48.2
vertex 38.61 34.94 48.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 41.28 33.56 48.2
vertex 38.61 34.94 48.2
vertex 41.37 34.65 48.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 41.37 34.65 48.2
vertex 38.61 34.94 48.2
vertex 39.12 36.15 48.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 41.37 34.65 48.2
vertex 39.12 36.15 48.2
vertex 42.06 35.22 48.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 42.06 35.22 48.2
vertex 39.12 36.15 48.2
vertex 40.35 37.38 48.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 42.06 35.22 48.2
vertex 40.35 37.38 48.2
vertex 41.14 37.76 48.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 42.06 35.22 48.2
vertex 41.14 37.76 48.2
vertex 42.86 37.98 48.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 42.06 35.22 48.2
vertex 42.86 37.98 48.2
vertex 43.34 35 48.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 43.34 35 48.2
vertex 42.86 37.98 48.2
vertex 43.72 34.44 48.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 43.72 34.44 48.2
vertex 42.86 37.98 48.2
vertex 49.22 36.26 48.2
endloop
endfacet
facet normal 0 -0 -1
outer loop
vertex 43.72 34.44 48.2
vertex 49.22 36.26 48.2
vertex 43.63 33.35 48.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 43.63 33.35 48.2
vertex 49.22 36.26 48.2
vertex 54.83 35.11 48.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 56.5 3 48.2
vertex 66.21 34.02 48.2
vertex 115.7 34.09 48.2
endloop
endfacet
facet normal -0 0 -1
outer loop
vertex 137.27 -32.72 48.2
vertex 136.37 -33.35 48.2
vertex 137.5 -30 48.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 127.05 35.45 48.2
vertex 136.85 32.87 48.2
vertex 137.5 30 48.2
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 137.5 30 48.2
vertex 136.85 32.87 48.2
vertex 137.5 32.7 48.2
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

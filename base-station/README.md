# Stacja bazowa (Raspberry Pi 5)

Aplikacja w Pythonie, która czyta wiadomości z odbiornika LoRa (USB) i pokazuje je w przeglądarce:
mapa Polski (działa **bez internetu**), status odbiornika, lista zgłoszeń SOS i dziennik zdarzeń.

## Uruchomienie

```bash
cd base-station
python -m venv .venv
# Windows: .venv\Scripts\activate    RPi/Linux: source .venv/bin/activate
pip install -r requirements.txt

python run.py --simulate            # bez sprzętu – dane z symulatora
python run.py --port COM4           # Windows, odbiornik na COM4
python run.py --port /dev/ttyACM0   # Raspberry Pi
```

Przeglądarka: http://localhost:8000 (z innego urządzenia w sieci: `http://<ip-raspberry>:8000`).

## Telefon ratownika jako GPS (`--https`)

```bash
python run.py --port /dev/ttyACM0 --https    # HTTP :8000 + HTTPS :8443
```

- Telefon (w tej samej sieci Wi-Fi, np. hotspot Raspberry) otwiera `https://<ip>:8443`, np. `https://10.42.0.1:8443`.
  Przeglądarka daje stronie dostęp do GPS **tylko przez https://**. Certyfikat jest własny (tworzony
  w `data/https/` przy pierwszym starcie), więc raz trzeba kliknąć „Zaawansowane → przejdź dalej”.
- Pozycja ratownika = pozycja odbiornika. Gdy wysyła ją kilka urządzeń (telefon + laptop), wygrywa
  dokładniejsze; inne przejmuje, gdy jest o 20% dokładniejsze albo obecne milczy > 15 s.
- Telefon wysyła też swój czas – Raspberry bez internetu nie zna godziny, więc aplikacja poprawia swój zegar
  (`station/clock.py`, systemowego zegara nie zmienia).
- Panel **„Jak blisko jesteś”** nad mapą: odległość do nadajnika i strzałka kierunku (GPS nadajnika; z kompasem
  telefonu, gdy jest), a bez GPS nadajnika – odległość z RSSI i trend sygnału („cieplej / zimniej”).
- Strona prosi o niewygaszanie ekranu (Wake Lock) – zablokowany telefon przestaje podawać GPS.
- Na mapie niebieska linia = ślad ratownika; w CSV dochodzą `station_age_s` i `station_device`.

## Ekranik na Raspberry Pi (`--display`)

**E-papier Waveshare 2,9" (296x128, SPI)** - przewody z modułu do pinów Raspberry (numer pinu na złączu):

| moduł | Raspberry Pi |
|---|---|
| VCC | pin 1 (3,3 V) |
| GND | pin 6 |
| DIN | pin 19 (MOSI) |
| CLK | pin 23 (SCLK) |
| CS | pin 24 (CE0) |
| DC | pin 22 (GPIO25) |
| RST | pin 11 (GPIO17) |
| BUSY | pin 18 (GPIO24) |

```bash
sudo raspi-config nonint do_spi 0                 # włącza SPI (potem restart)
sudo apt install -y python3-spidev python3-gpiozero python3-lgpio fonts-dejavu-core
# .venv musi widzieć te pakiety systemowe: python3 -m venv --system-site-packages .venv
python run.py --port /dev/ttyACM0 --https --display epd2in9_V3    # naklejka V2: epd2in9_V2, bez naklejki: epd2in9
```

Sterownik Waveshare (licencja MIT) jest w `station/waveshare_epd/`. E-papier odświeża się tylko, gdy obraz się
zmienił (odległość i kąt zaokrąglone), w V3/V2 częściowo (~0,5 s, bez mrugania), a co 40 zmian albo 10 min - pełne
odświeżenie (~3 s, mruga, czyści ślady poprzednich obrazów).

**OLED 128x64 (I2C, SSD1306 / SH1106)**: VCC → pin 1, GND → pin 6, SDA → pin 3, SCL → pin 5;
`sudo raspi-config nonint do_i2c 0`, `.venv/bin/pip install luma.oled`, `--display ssd1306` (1,3": `sh1106`).

Ekran pokazuje najbliższe aktywne zgłoszenie: różę wiatrów N/E/S/W ze strzałką (północ = góra ekranu),
odległość i kierunek w stopniach. Bez GPS nadajnika: `?`, odległość z RSSI i „cieplej / zimniej”.
Bez zgłoszeń: status i adres strony dla telefonu. Kod: `station/display.py`
(rysowanie nie zależy od sprzętu - `render(snapshot, size=(296, 128), inverted=True)` zwraca obrazek PIL).

## Kontrakt z odbiornikiem

Odbiornik wypisuje na Serial (115200) **jedną linię JSON na każdą odebraną wiadomość**:

```json
{"node": 1, "seq": 5, "type": 2, "rssi": -72.0, "snr": 9.5, "fix": 1, "sat": 7, "lat": 52.2334300, "lon": 21.0384900}
```

| pole | znaczenie |
|---|---|
| `node` | `deviceId` nadajnika |
| `seq`  | licznik wiadomości z nadajnika |
| `type` | rodzaj zagrożenia (`EmergencyType` z `firmware/include/common/message.h`) |
| `rssi` | siła sygnału [dBm] (`radio.getRSSI()`) |
| `snr`  | `radio.getSNR()` |
| `fix`, `sat` | czy GPS nadajnika ma pozycję (1/0) i ilu satelitów widzi (opcjonalne) |
| `lat`, `lon` | pozycja nadajnika z GPS – tylko gdy `fix` = 1 (opcjonalne) |

Pozycja nadajnika na mapie: **GPS nadajnika** (zielony punkt + kreska od stacji) → gdy brak fixu:
**okrąg wokół stacji** o promieniu = odległość z RSSI → bez pozycji stacji: pozycja z rejestru.

Linie, które nie zaczynają się od `{`, są ignorowane, więc odbiornik może dalej wypisywać zwykłe logi.

## Rejestr nadajników

`config/nodes.json`: `id` nadajnika → nazwa i **pozycja startowa** (lat/lon), od której zaczyna się szukanie,
oraz etykiety typów zagrożeń. Nadajnik spoza rejestru pojawi się na liście jako „Nieznany #id”, ale bez pozycji.

## Struktura

```
run.py                 start: wybór źródła (--port / --simulate) i serwera WWW
config/nodes.json      rejestr nadajników i etykiety zagrożeń
station/
  config.py            ustawienia (timeouty, model RSSI→odległość, port HTTP)
  models.py            Reception (linia z odbiornika), Estimate (pozycja)
  sources.py           SerialSource (USB, auto-reconnect), SimulatedSource
  state.py             stan stacji, status odbiornika, zdarzenia na żywo
  localization.py      szacowanie pozycji  ← tu dojdzie multilateracja i ciepło/zimno
  recorder.py          zapis każdej wiadomości do data/receptions/*.csv
  tiles.py             kafelki ulic: pobieranie przy oglądaniu + pamięć na dysku (offline)
  web.py               Flask: /, /api/state, /api/stream (Server-Sent Events)
  web/static/          interfejs: index.html, css/, js/map.js, js/app.js
                       vendor/leaflet + data/poland-voivodeships.geojson (offline)
```

## Pozycja stacji, zasięg i mapa ulic

- **GPS włącza się sam** po otwarciu strony i na bieżąco śledzi pozycję stacji. Działa tylko pod
  `http://localhost:8000` (wymóg przeglądarek); przy pierwszym uruchomieniu przeglądarka zapyta o zgodę.
  Gdy lokalizacja jest niedostępna (np. Windows bez internetu), aplikacja ponawia próbę co 10 s,
  a na mapie zostaje ostatnia zapisana pozycja.
- **Zasięg LoRa** – suwak; niebieski okrąg wokół stacji. Wartość i pozycja są zapisywane w `data/station.json`.
- **Mapa ulic** pojawia się tylko w obszarze zasięgu, od przybliżenia 11. Kafelki OpenStreetMap są pobierane
  przy oglądaniu i zapisywane w `data/tiles/`. **Przed demem bez internetu obejrzyj raz cały obszar zasięgu
  na kilku przybliżeniach** – potem działa offline. (Bez masowego pobierania – zgodnie z zasadami OSM.)

## Wiadomości na żywo i zapis pomiarów

- Panel **Wiadomości na żywo** (pod mapą) pokazuje każdą odebraną wiadomość: czas, nadajnik, **typ zgłoszenia**,
  numer `seq`, RSSI, SNR i szacowaną odległość. Nazwy typów są w `config/nodes.json` → `emergency_types`
  (numer = `EmergencyType` w firmware).
- Karta nadajnika liczy **zgubione wiadomości** z luk w `seq` (np. 59 → 62 = zgubione 2) i wykrywa restart
  nadajnika (seq od nowa). Zmiana typu zgłoszenia i straty trafiają do dziennika.
- Każda wiadomość jest dopisywana do `data/receptions/RRRR-MM-DD.csv` razem z **pozycją stacji w chwili pomiaru**
  – to dane wejściowe do szacowania pozycji nadajnika z kilku punktów.
- Odległość: `rssi_at_1m_dbm = -42`, `path_loss_exponent = 2.3` w `station/config.py`
  (kalibracja miarką przy TX 0 dBm; trzymać zgodnie z `config.h`).

## Status odbiornika

- **Odbiera** – ostatnia wiadomość młodsza niż `rx_timeout_s` (10 s)
- **Czeka na sygnał** – port otwarty, ale cisza
- **Brak odbiornika** – port niedostępny (aplikacja co 2 s próbuje ponownie)

## Następne kroki

1. Pozycja ratownika (GPS telefonu albo punkty na mapie) + pomiary RSSI z kilku miejsc
   → `PositionEstimator.estimate()` zwraca obszar zamiast pozycji startowej.
2. Tryb ciepło/zimno: trend RSSI w karcie zgłoszenia.
3. Kalibracja `rssi_at_1m_dbm` i `path_loss_exponent` w `station/config.py`.

Źródła danych mapy: granice województw – [ppatrzyk/polska-geojson](https://github.com/ppatrzyk/polska-geojson),
biblioteka mapy – [Leaflet 1.9.4](https://leafletjs.com) (BSD-2).

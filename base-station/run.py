"""Uruchomienie stacji bazowej.

    python run.py --simulate                 # bez sprzętu, dane z symulatora
    python run.py --demo                     # pokaz: ratownik na hulajnodze jedzie do nadajnika na osiedlu Solec
    python run.py --port /dev/ttyACM0        # RPi: odbiornik LoRa przez USB
    python run.py --port COM4                # Windows
    python run.py --port COM5 --https        # + HTTPS na porcie 8443 dla telefonu (GPS ratownika)
    python run.py --port /dev/ttyACM0 --https --display epd2in9_V3   # + e-papier 2,9" na Raspberry Pi

Potem otwórz w przeglądarce http://localhost:8000 (albo http://<ip-raspberry>:8000).
Telefon: https://<ip-komputera>:8443 - przeglądarka udostępnia GPS tylko stronom https://.
"""
from __future__ import annotations

import argparse
import threading

from station.config import Settings
from station.https import HOTSPOT_IP, ensure_cert, local_ips
from station.demo import DemoSource
from station.sources import SerialSource, SimulatedSource
from station.state import StationState
from station.web import create_app


def main() -> None:
    p = argparse.ArgumentParser(description="Stacja bazowa LoRa SOS")
    src = p.add_mutually_exclusive_group(required=True)
    src.add_argument("--port", help="port szeregowy odbiornika, np. /dev/ttyACM0 albo COM4")
    src.add_argument("--simulate", action="store_true", help="dane z symulatora zamiast odbiornika")
    src.add_argument("--demo", action="store_true", help="pokaz: dojazd do nadajnika na osiedlu Solec (bez sprzętu)")
    p.add_argument("--gps-after", type=float, default=60.0, help="--demo: po ilu sekundach GPS nadajnika złapie pozycję")
    p.add_argument("--baud", type=int, default=115200)
    p.add_argument("--http-port", type=int, default=8000)
    p.add_argument("--https", action="store_true", help="dodatkowo HTTPS (dla GPS w telefonie)")
    p.add_argument("--https-port", type=int, default=8443)
    p.add_argument("--display", choices=["epd2in9_V3", "epd2in9_V2", "epd2in9", "ssd1306", "sh1106"],
                   help="ekranik na Raspberry Pi: e-papier Waveshare 2,9\" (epd2in9_V3 / epd2in9_V2 - wg naklejki "
                        "z tyłu, epd2in9 - bez naklejki) albo OLED 128x64 I2C (ssd1306 / sh1106)")
    p.add_argument("--display-flip", choices=["auto", "none", "x", "y", "180"], default="auto",
                   help="odbicie obrazu na ekranie: x = lustro w poziomie, y = w pionie, 180 = obrót "
                        "(auto: x dla epd2in9_V3, dla reszty bez zmian)")
    p.add_argument("--display-addr", type=lambda v: int(v, 0), default=0x3C, help="adres I2C OLED (domyślnie 0x3C)")
    args = p.parse_args()

    settings = Settings(serial_port=args.port, baud=args.baud, simulate=args.simulate or args.demo, port=args.http_port)
    settings.load_nodes()
    state = StationState(settings)

    if args.demo:
        DemoSource(state, args.gps_after).start()
    elif args.simulate:
        SimulatedSource(state, sorted(settings.nodes)).start()
    else:
        SerialSource(state, args.port, args.baud).start()

    if args.display:
        from station.display import StatusDisplay, network_hint
        port = args.https_port if args.https else settings.port
        StatusDisplay(state, args.display, args.display_addr, lambda: network_hint(port, args.https),
                      args.display_flip).start()

    app = create_app(state)
    print(f"Stacja bazowa: http://localhost:{settings.port}")
    if args.https:
        start_https(app, settings, args.https_port)
    app.run(host=settings.host, port=settings.port, threaded=True, debug=False)


def start_https(app, settings: Settings, port: int) -> None:
    """Drugi serwer, z HTTPS, w osobnym wątku - pod nim telefon może podawać GPS."""
    from werkzeug.serving import make_server

    cert, key = ensure_cert(settings.data_dir)
    server = make_server(settings.host, port, app, threaded=True, ssl_context=(cert, key))
    threading.Thread(target=server.serve_forever, daemon=True, name="https").start()
    ips = local_ips()
    print(f"HTTPS dla telefonu (GPS): https://localhost:{port}")
    for ip in ips:
        print(f"    w tej samej sieci Wi-Fi:  https://{ip}:{port}")
    if HOTSPOT_IP not in ips:
        print(f"    Raspberry jako hotspot:   https://{HOTSPOT_IP}:{port}")
    print("    Przy pierwszym wejściu: 'Zaawansowane' -> 'Przejdź do strony' (własny certyfikat stacji).")


if __name__ == "__main__":
    main()

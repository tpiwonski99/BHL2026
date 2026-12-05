"""Zapis każdej odebranej wiadomości do pliku CSV (jeden plik na dzień) w data/receptions/.

Razem z RSSI zapisujemy pozycję stacji w chwili pomiaru - z takich par
(gdzie stałem, jak mocny był sygnał) policzymy później pozycję nadajnika.
Plik otwiera się w Excelu / LibreOffice albo w pandas.
"""
from __future__ import annotations

import csv
import threading
import time
from pathlib import Path

COLUMNS = [
    "time", "epoch", "node", "name", "seq", "type", "type_label", "rssi_dbm", "snr_db",
    "distance_m", "missed_before", "station_lat", "station_lon", "station_accuracy_m", "station_age_s",
    "station_device",
    "node_gps_fix", "node_gps_sat", "node_lat", "node_lon",
]


class ReceptionRecorder:
    def __init__(self, data_dir: Path) -> None:
        self.dir = Path(data_dir) / "receptions"
        self._lock = threading.Lock()
        self.current_file: Path | None = None

    def write(self, item: dict) -> None:
        st = item.get("station") or {}
        row = [
            time.strftime("%Y-%m-%d %H:%M:%S", time.localtime(item["t"])),
            f"{item['t']:.3f}",
            item["node"], item["name"], item["seq"], item["type"], item["label"],
            item["rssi"], item["snr"],
            "" if item["distance_m"] is None else item["distance_m"],
            item["gap"],
            st.get("lat", ""), st.get("lon", ""),
            "" if st.get("accuracy_m") is None else round(st["accuracy_m"], 1),
            "" if not st.get("t") else round(item["t"] - st["t"], 1),   # wiek pozycji ratownika w chwili odbioru
            st.get("device", ""),
            item.get("fix", 0), item.get("sat", 0),
            "" if item.get("lat") is None else item["lat"],
            "" if item.get("lon") is None else item["lon"],
        ]
        path = self.dir / time.strftime("%Y-%m-%d.csv", time.localtime(item["t"]))
        with self._lock:
            try:
                self.dir.mkdir(parents=True, exist_ok=True)
                base, n = path, 1
                while path.exists() and not self._header_ok(path):   # stary plik ma inne kolumny
                    n += 1
                    path = base.with_name(f"{base.stem}-v{n}.csv")
                new = not path.exists()
                with path.open("a", newline="", encoding="utf-8") as f:
                    w = csv.writer(f)
                    if new:
                        w.writerow(COLUMNS)
                    w.writerow(row)
                self.current_file = path
            except OSError:
                pass   # brak miejsca / uprawnień nie może zatrzymać odbioru

    @staticmethod
    def _header_ok(path: Path) -> bool:
        try:
            with path.open(encoding="utf-8") as f:
                return f.readline().strip() == ",".join(COLUMNS)
        except OSError:
            return False

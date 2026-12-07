"""Stan stacji: status odbiornika, nadajniki, dziennik zdarzeń. Bezpieczny wątkowo."""
from __future__ import annotations

import json
import queue
import threading
import time
from collections import deque

from . import clock
from .config import Settings
from .localization import PositionEstimator, area_progress, bearing_deg, estimate_area, haversine_m
from .models import Reception
from .recorder import ReceptionRecorder

HISTORY_PER_NODE = 50
EVENT_LOG_SIZE = 100
FEED_SIZE = 100            # ostatnie wiadomości w panelu "na żywo"
SAMPLES_PER_NODE = 2000    # pomiary (RSSI + pozycja stacji) do przyszłej lokalizacji
SEQ_JUMP_IS_RESTART = 1000 # większy przeskok seq = raczej restart nadajnika niż zgubione pakiety
STATION_STALE_S = 15.0     # pozycja ratownika starsza niż tyle sekund może zostać zastąpiona gorszą
BETTER_FACTOR = 0.8        # inne urządzenie przejmuje pozycję, gdy jest o 20% dokładniejsze
TRACK_IN_SNAPSHOT = 300    # ile punktów śladu ratownika wysyłamy do mapy
PHONE_GRACE_S = 30.0       # telefon uznajemy za połączony jeszcze tyle sekund po ostatnim kontakcie
AREA_EVERY_S = 3.0         # co ile sekund przeliczamy obszar nadajników (w tle, gdy przyszły nowe pomiary)


class StationState:
    def __init__(self, settings: Settings) -> None:
        self.settings = settings
        self.estimator = PositionEstimator(settings)
        self._lock = threading.Lock()
        self._subscribers: list[queue.Queue] = []

        self.source_name = "—"
        self.source_connected = False
        self.last_rx_t: float | None = None
        self.rx_count = 0
        self.history: dict[int, deque[Reception]] = {}
        self.first_seen: dict[int, float] = {}
        self.events: deque[dict] = deque(maxlen=EVENT_LOG_SIZE)

        # Statystyki odbioru per nadajnik: ile doszło, ile zginęło (luki w seq), restarty, aktualny typ.
        self.stats: dict[int, dict] = {}
        # Strumień ostatnich wiadomości (z typem, odległością i pozycją stacji) + zapis do CSV.
        self.feed: deque[dict] = deque(maxlen=FEED_SIZE)
        self.samples: dict[int, deque[dict]] = {}
        self.recorder = ReceptionRecorder(settings.data_dir)

        # Pozycja stacji = pozycja ratownika z odbiornikiem (GPS telefonu albo laptopa) i zasięg LoRa.
        # Ślad pozycji przyda się do lokalizacji z kilku punktów.
        self.station: dict | None = None
        self.station_track: deque[dict] = deque(maxlen=500)
        self.locked_client: str | None = None   # symulacja (--demo): pozycję ratownika podaje tylko ona
        self.lora_range_m = settings.lora_range_m
        # Ile telefonów ma teraz otwartą stronę (strumień na żywo) - ekranik chowa wtedy adres Wi-Fi.
        self.phone_clients = 0
        self.last_phone_t = 0.0
        self._station_file = settings.data_dir / "station.json"
        self._load_station()

        # Obszar nadajnika z pomiarów w wielu miejscach - liczony w osobnym wątku, żeby nie blokować odbioru.
        self.area: dict[int, dict] = {}
        self.area_progress: dict[int, dict] = {}
        self._area_keys: dict[int, tuple] = {}
        threading.Thread(target=self._area_loop, name="area", daemon=True).start()

    # ---------- zapisy (wołane przez źródło danych) ----------

    def set_source(self, name: str, connected: bool) -> None:
        with self._lock:
            changed = connected != self.source_connected
            self.source_name, self.source_connected = name, connected
        if changed:
            self._log("ok" if connected else "error",
                      f"Odbiornik {'podłączony' if connected else 'rozłączony'} ({name})")

    def add_reception(self, r: Reception) -> None:
        logs: list[tuple[str, str]] = []
        with self._lock:
            st = self.stats.get(r.node)
            gap, restarted = 0, False
            if st is None:
                st = self.stats[r.node] = {"received": 0, "missed": 0, "restarts": 0,
                                           "last_seq": r.seq, "type": r.type, "gps": False}
                self.first_seen[r.node] = r.t
                logs.append(("sos", f"SOS od {self._node_name(r.node)}: {self._label(r.type)}"))
            else:
                if r.seq == st["last_seq"]:
                    return                                   # ta sama wiadomość drugi raz - pomijamy
                if st["last_seq"] < r.seq <= st["last_seq"] + SEQ_JUMP_IS_RESTART:
                    gap = r.seq - st["last_seq"] - 1         # luka w numerach = zgubione wiadomości
                else:
                    restarted = True                         # seq od nowa = nadajnik się zrestartował
                    st["restarts"] += 1
                    logs.append(("warn", f"{self._node_name(r.node)}: nadajnik uruchomiony ponownie (seq {r.seq})"))
                if r.type != st["type"]:
                    logs.append(("sos", f"{self._node_name(r.node)}: zmiana zgłoszenia na „{self._label(r.type)}”"))
            if r.has_gps != st["gps"]:
                if r.has_gps:
                    logs.append(("ok", f"{self._node_name(r.node)}: pozycja z GPS ({r.sat} sat): {r.lat:.6f}, {r.lon:.6f}"))
                elif st["received"]:
                    logs.append(("warn", f"{self._node_name(r.node)}: GPS stracił pozycję – szacuję z RSSI"))
                st["gps"] = r.has_gps
            st["received"] += 1
            st["missed"] += gap
            st["last_seq"], st["type"] = r.seq, r.type

            hist = self.history.setdefault(r.node, deque(maxlen=HISTORY_PER_NODE))
            hist.append(r)
            self.last_rx_t = r.t
            self.rx_count += 1

            dist = self.estimator.distance_from_receiver_m(list(hist))
            station = dict(self.station) if self.station else None
            item = {
                **r.to_dict(),
                "name": self._node_name(r.node),
                "label": self._label(r.type),
                "distance_m": round(dist, 1) if dist is not None else None,
                "gap": gap,
                "restarted": restarted,
                "station": station,
            }
            self.feed.append(item)
            self.samples.setdefault(r.node, deque(maxlen=SAMPLES_PER_NODE)).append(
                {"t": r.t, "rssi": r.rssi, "snr": r.snr, "station": station})

        if gap:
            logs.append(("warn", f"{item['name']}: zgubiono {gap} wiadomość(i) przed seq {r.seq}"))
        for level, text in logs:
            self._log(level, text)
        self.recorder.write(item)
        self._publish("reception", item)

    def set_station_position(self, lat: float, lon: float, accuracy_m: float | None, source: str,
                             client: str | None = None, device: str | None = None) -> dict:
        """Nowa pozycja ratownika. Gdy pozycję wysyła kilka urządzeń naraz (np. telefon i laptop),
        wygrywa dokładniejsze: inne urządzenie przejmuje dopiero, gdy jest wyraźnie dokładniejsze
        albo gdy obecne przestało wysyłać (> STATION_STALE_S)."""
        now = clock.now()
        pos = {"lat": lat, "lon": lon, "accuracy_m": accuracy_m, "source": source, "t": now,
               "client": client, "device": device or "przeglądarka"}
        log = None
        with self._lock:
            cur = self.station
            if self.locked_client and client != self.locked_client:
                return {**(cur or pos), "accepted": False}
            switched = bool(cur and client and cur.get("client") != client)
            if switched and source == "gps" and cur.get("source") == "gps" and now - cur.get("t", 0) < STATION_STALE_S:
                cur_acc = cur.get("accuracy_m") or 1e9
                new_acc = accuracy_m if accuracy_m is not None else 1e9
                if new_acc > cur_acc * BETTER_FACTOR:
                    return {**cur, "accepted": False}
            first = cur is None
            self.station = pos
            self.station_track.append({"lat": lat, "lon": lon, "t": now})
            acc = f" (±{accuracy_m:.0f} m)" if accuracy_m is not None else ""
            if first:
                log = f"Pozycja ratownika ustawiona ({pos['device']}){acc}: {lat:.5f}, {lon:.5f}"
            elif switched:
                log = f"Pozycja ratownika teraz z: {pos['device']}{acc}"
        self._save_station()
        if log:
            self._log("ok", log)
        self._publish("station", pos)
        return {**pos, "accepted": True}

    def sync_clock(self, client_t: float, device: str | None) -> None:
        """Czas z telefonu - przydaje się, gdy Raspberry bez internetu ma zły zegar."""
        corr = clock.sync(client_t)
        if corr is not None:
            dev = device or "przeglądarka"
            self._log("ok", f"Zegar ustawiony wg urządzenia ({dev}): poprawka {corr:+.0f} s" if abs(corr) >= 1
                      else f"Zegar zgodny z czasem urządzenia ({dev})")

    def set_lora_range(self, range_m: float) -> float:
        with self._lock:
            self.lora_range_m = max(50.0, min(float(range_m), 50_000.0))
        self._save_station()
        return self.lora_range_m

    def _load_station(self) -> None:
        try:
            d = json.loads(self._station_file.read_text(encoding="utf-8"))
            self.station = d.get("station")
            if self.station:
                self.station["t"] = 0.0   # zapisana pozycja jest stara - każde urządzenie może ją zastąpić
            self.lora_range_m = float(d.get("lora_range_m", self.lora_range_m))
        except (OSError, ValueError):
            pass

    def _save_station(self) -> None:
        with self._lock:
            d = {"station": self.station, "lora_range_m": self.lora_range_m}
        try:
            self._station_file.parent.mkdir(parents=True, exist_ok=True)
            self._station_file.write_text(json.dumps(d, indent=2), encoding="utf-8")
        except OSError:
            pass

    def _area_loop(self) -> None:
        while True:
            time.sleep(AREA_EVERY_S)
            try:
                self.update_areas()
            except Exception as e:   # błąd w obliczeniach nie może zatrzymać wątku
                print(f"Obszar: błąd obliczeń: {e!r}")

    def update_areas(self) -> None:
        """Przelicza obszar dla nadajników, od których przyszły nowe pomiary."""
        with self._lock:
            todo = []
            for node, smp in self.samples.items():
                key = (len(smp), smp[-1]["t"] if smp else 0, self.lora_range_m)
                if key != self._area_keys.get(node):
                    self._area_keys[node] = key
                    todo.append((node, list(smp)))
            search = self.lora_range_m
        now = clock.now()
        for node, smp in todo:
            area = estimate_area(smp, now, search, self.settings.rssi_at_1m_dbm)
            progress = area_progress(smp, now)
            with self._lock:
                first = area is not None and node not in self.area
                if area is not None:
                    self.area[node] = area
                self.area_progress[node] = progress
            if first:
                self._log("ok", f"{self._node_name(node)}: wyznaczono obszar z pomiarów w {area['spots']} miejscach "
                                f"(±{area['radius_m']:.0f} m)")

    # ---------- odczyt (API / interfejs) ----------

    def receiver_status(self, now: float) -> str:
        """disconnected = brak odbiornika, idle = podłączony, ale cisza, receiving = odbiera."""
        if not self.source_connected:
            return "disconnected"
        if self.last_rx_t is None or now - self.last_rx_t > self.settings.rx_timeout_s:
            return "idle"
        return "receiving"

    def snapshot(self) -> dict:
        now = clock.now()
        with self._lock:
            nodes = []
            for node_id, hist in self.history.items():
                h = list(hist)
                last = h[-1]
                info = self.settings.nodes.get(node_id)
                area = self.area.get(node_id)
                est = self.estimator.estimate(info, h, self.station, area)
                dist = self.estimator.distance_from_receiver_m(h)
                target_dist = bearing = None
                if est and est.method in ("gps", "area") and self.station:
                    target_dist = haversine_m(self.station["lat"], self.station["lon"], est.lat, est.lon)
                    bearing = bearing_deg(self.station["lat"], self.station["lon"], est.lat, est.lon)
                gps_dist = target_dist if est and est.method == "gps" else None
                nodes.append({
                    "id": node_id,
                    "name": self._node_name(node_id),
                    "registered": info is not None,
                    "emergency": last.type,
                    "emergency_label": self._label(last.type),
                    "last_seq": last.seq,
                    "rssi": last.rssi,
                    "snr": last.snr,
                    "rx_count": self.stats[node_id]["received"],
                    "missed": self.stats[node_id]["missed"],
                    "loss_pct": round(100 * self.stats[node_id]["missed"] /
                                      max(1, self.stats[node_id]["received"] + self.stats[node_id]["missed"]), 1),
                    "restarts": self.stats[node_id]["restarts"],
                    "first_seen": self.first_seen[node_id],
                    "last_seen": last.t,
                    "lost": now - last.t > self.settings.node_lost_s,
                    "distance_m": round(dist, 1) if dist is not None else None,
                    "gps": {"fix": last.has_gps, "sat": last.sat, "lat": last.lat, "lon": last.lon},
                    "gps_distance_m": round(gps_dist, 1) if gps_dist is not None else None,
                    "target_distance_m": round(target_dist, 1) if target_dist is not None else None,
                    "bearing_deg": round(bearing) if bearing is not None else None,
                    # obszar z pomiarów w wielu miejscach (tylko gdy to on jest teraz najlepszym źródłem)
                    "area": area if est and est.method == "area" else None,
                    "area_progress": self.area_progress.get(node_id),
                    "rssi_trend_db": self.estimator.rssi_trend_db(h),
                    "estimate": est.to_dict() if est else None,
                    "rssi_history": [r.rssi for r in h[-30:]],
                })
            return {
                "now": now,
                "receiver": {
                    "status": self.receiver_status(now),
                    "source": self.source_name,
                    "connected": self.source_connected,
                    "last_rx": self.last_rx_t,
                    "rx_count": self.rx_count,
                    "rx_timeout_s": self.settings.rx_timeout_s,
                },
                "station": {
                    "position": self.station,
                    "position_age_s": round(now - self.station["t"], 1) if self.station else None,
                    "lora_range_m": self.lora_range_m,
                    "track": [[p["lat"], p["lon"]] for p in list(self.station_track)[-TRACK_IN_SNAPSHOT:]],
                    "clock_offset_s": round(clock.offset_s()),
                },
                "phone_connected": self.phone_clients > 0 or now - self.last_phone_t < PHONE_GRACE_S,
                "nodes": sorted(nodes, key=lambda n: -n["last_seen"]),
                "registry": [vars(n) for n in self.settings.nodes.values()],
                "emergency_types": {str(k): v for k, v in self.settings.emergency_labels.items()},
                "feed": list(self.feed)[-60:][::-1],
                "recording": str(self.recorder.current_file.name) if self.recorder.current_file else None,
                "events": list(self.events)[-30:][::-1],
            }

    # ---------- powiadomienia na żywo (SSE) ----------

    def subscribe(self) -> queue.Queue:
        q: queue.Queue = queue.Queue(maxsize=200)
        with self._lock:
            self._subscribers.append(q)
        return q

    def phone_seen(self, delta: int = 0) -> None:
        """Telefon otworzył (+1) / zamknął (-1) stronę albo wysłał pozycję (0)."""
        with self._lock:
            self.phone_clients = max(0, self.phone_clients + delta)
            self.last_phone_t = clock.now()

    def unsubscribe(self, q: queue.Queue) -> None:
        with self._lock:
            if q in self._subscribers:
                self._subscribers.remove(q)

    def _publish(self, kind: str, data: dict) -> None:
        with self._lock:
            subs = list(self._subscribers)
        for q in subs:
            try:
                q.put_nowait((kind, data))
            except queue.Full:
                pass

    # ---------- pomocnicze ----------

    def _log(self, level: str, text: str) -> None:
        ev = {"t": clock.now(), "level": level, "text": text}
        with self._lock:
            self.events.append(ev)
        self._publish("event", ev)

    def _node_name(self, node_id: int) -> str:
        info = self.settings.nodes.get(node_id)
        return info.name if info else f"Nieznany #{node_id}"

    def _label(self, emergency: int) -> str:
        return self.settings.emergency_labels.get(emergency, f"Typ {emergency}")

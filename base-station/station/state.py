"""Stan stacji: status odbiornika, nadajniki, dziennik zdarzeń. Bezpieczny wątkowo."""
from __future__ import annotations

import json
import queue
import threading
import time
from collections import deque

from .config import Settings
from .localization import PositionEstimator
from .models import Reception

HISTORY_PER_NODE = 50
EVENT_LOG_SIZE = 100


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

        # Pozycja stacji (odbiornika) i zasięg LoRa. Ślad pozycji przyda się do lokalizacji z kilku punktów.
        self.station: dict | None = None
        self.station_track: deque[dict] = deque(maxlen=500)
        self.lora_range_m = settings.lora_range_m
        self._station_file = settings.data_dir / "station.json"
        self._load_station()

    # ---------- zapisy (wołane przez źródło danych) ----------

    def set_source(self, name: str, connected: bool) -> None:
        with self._lock:
            changed = connected != self.source_connected
            self.source_name, self.source_connected = name, connected
        if changed:
            self._log("ok" if connected else "error",
                      f"Odbiornik {'podłączony' if connected else 'rozłączony'} ({name})")

    def add_reception(self, r: Reception) -> None:
        with self._lock:
            hist = self.history.setdefault(r.node, deque(maxlen=HISTORY_PER_NODE))
            is_new = r.node not in self.first_seen
            if is_new:
                self.first_seen[r.node] = r.t
            hist.append(r)
            self.last_rx_t = r.t
            self.rx_count += 1
        if is_new:
            self._log("sos", f"SOS od {self._node_name(r.node)}: {self._label(r.type)}")
        self._publish("reception", r.to_dict())

    def set_station_position(self, lat: float, lon: float, accuracy_m: float | None, source: str) -> dict:
        pos = {"lat": lat, "lon": lon, "accuracy_m": accuracy_m, "source": source, "t": time.time()}
        with self._lock:
            first = self.station is None
            self.station = pos
            self.station_track.append(pos)
        self._save_station()
        if first or source == "manual":
            how = "GPS" if source == "gps" else "wskazana na mapie"
            self._log("ok", f"Pozycja stacji ustawiona ({how}): {lat:.5f}, {lon:.5f}")
        self._publish("station", pos)
        return pos

    def set_lora_range(self, range_m: float) -> float:
        with self._lock:
            self.lora_range_m = max(50.0, min(float(range_m), 50_000.0))
        self._save_station()
        return self.lora_range_m

    def _load_station(self) -> None:
        try:
            d = json.loads(self._station_file.read_text(encoding="utf-8"))
            self.station = d.get("station")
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

    # ---------- odczyt (API / interfejs) ----------

    def receiver_status(self, now: float) -> str:
        """disconnected = brak odbiornika, idle = podłączony, ale cisza, receiving = odbiera."""
        if not self.source_connected:
            return "disconnected"
        if self.last_rx_t is None or now - self.last_rx_t > self.settings.rx_timeout_s:
            return "idle"
        return "receiving"

    def snapshot(self) -> dict:
        now = time.time()
        with self._lock:
            nodes = []
            for node_id, hist in self.history.items():
                h = list(hist)
                last = h[-1]
                info = self.settings.nodes.get(node_id)
                est = self.estimator.estimate(info, h)
                dist = self.estimator.distance_from_receiver_m(h)
                nodes.append({
                    "id": node_id,
                    "name": self._node_name(node_id),
                    "registered": info is not None,
                    "emergency": last.type,
                    "emergency_label": self._label(last.type),
                    "last_seq": last.seq,
                    "rssi": last.rssi,
                    "snr": last.snr,
                    "rx_count": len(h),
                    "first_seen": self.first_seen[node_id],
                    "last_seen": last.t,
                    "lost": now - last.t > self.settings.node_lost_s,
                    "distance_m": round(dist, 1) if dist is not None else None,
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
                    "lora_range_m": self.lora_range_m,
                },
                "nodes": sorted(nodes, key=lambda n: -n["last_seen"]),
                "registry": [vars(n) for n in self.settings.nodes.values()],
                "events": list(self.events)[-30:][::-1],
            }

    # ---------- powiadomienia na żywo (SSE) ----------

    def subscribe(self) -> queue.Queue:
        q: queue.Queue = queue.Queue(maxsize=200)
        with self._lock:
            self._subscribers.append(q)
        return q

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
        ev = {"t": time.time(), "level": level, "text": text}
        with self._lock:
            self.events.append(ev)
        self._publish("event", ev)

    def _node_name(self, node_id: int) -> str:
        info = self.settings.nodes.get(node_id)
        return info.name if info else f"Nieznany #{node_id}"

    def _label(self, emergency: int) -> str:
        return self.settings.emergency_labels.get(emergency, f"Typ {emergency}")

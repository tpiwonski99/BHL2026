from __future__ import annotations

import json
import random
import threading
import time

from . import clock
from .models import Reception
from .state import StationState


class SerialSource(threading.Thread):
    RETRY_S = 2.0

    def __init__(self, state: StationState, port: str, baud: int) -> None:
        super().__init__(daemon=True, name="serial-source")
        self.state, self.port, self.baud = state, port, baud

    def run(self) -> None:
        import serial

        while True:
            try:
                with serial.Serial(self.port, self.baud, timeout=1) as ser:
                    self.state.set_source(f"USB {self.port}", True)
                    while True:
                        raw = ser.readline()
                        if not raw:
                            continue
                        line = raw.decode("utf-8", errors="replace")
                        r = Reception.from_line(line, clock.now())
                        if r:
                            self.state.add_reception(r)
                        elif line.strip():
                            print(f"Odbiornik: {line.strip()}", flush=True)
            except Exception:
                self.state.set_source(f"USB {self.port}", False)
                time.sleep(self.RETRY_S)


class SimulatedSource(threading.Thread):
    def __init__(self, state: StationState, node_ids: list[int]) -> None:
        super().__init__(daemon=True, name="simulated-source")
        self.state = state
        self.node_ids = node_ids or [1]
        self.seq = {n: 0 for n in self.node_ids}
        self.rssi = {n: random.uniform(-115, -100) for n in self.node_ids}

    def _line_for(self, node: int) -> str:
        self.rssi[node] = min(-45.0, self.rssi[node] + random.uniform(0.0, 1.5))
        msg = {
            "node": node,
            "seq": self.seq[node],
            "type": 2 if node % 2 else 1,
            "rssi": round(self.rssi[node] + random.gauss(0, 3), 1),
            "snr": round(random.uniform(-5, 10), 1),
        }
        st = self.state.station
        if node == 1 and st:
            msg.update(fix=1, sat=7,
                       lat=round(st["lat"] + 0.00095 + random.gauss(0, 0.00002), 7),
                       lon=round(st["lon"] + 0.00155 + random.gauss(0, 0.00003), 7))
        else:
            msg.update(fix=0, sat=random.randint(0, 3))
        self.seq[node] += 1
        return json.dumps(msg)

    def run(self) -> None:
        self.state.set_source("Symulator", True)
        active: list[int] = []
        tick = 0
        while True:
            tick += 1
            if len(active) < len(self.node_ids) and tick % 4 == 1:
                active.append(self.node_ids[len(active)])
            if tick % 25 >= 20:
                time.sleep(3)
                continue
            for node in active:
                line = self._line_for(node)
                if random.random() < 0.05:
                    continue
                r = Reception.from_line(line, clock.now())
                if r:
                    self.state.add_reception(r)
            time.sleep(3)

"""Źródła danych: prawdziwy odbiornik (port szeregowy) albo symulator.

Oba działają w osobnym wątku i przekazują każdą linię tekstu do tego samego parsera,
więc symulator testuje tę samą ścieżkę co prawdziwy sprzęt.
"""
from __future__ import annotations

import json
import random
import threading
import time

from . import clock
from .models import Reception
from .state import StationState


class SerialSource(threading.Thread):
    """Czyta linie JSON z odbiornika LoRa podpiętego przez USB. Sam łączy się ponownie po odłączeniu."""

    RETRY_S = 2.0

    def __init__(self, state: StationState, port: str, baud: int) -> None:
        super().__init__(daemon=True, name="serial-source")
        self.state, self.port, self.baud = state, port, baud

    def run(self) -> None:
        import serial  # pyserial; import tu, żeby tryb --simulate działał bez niego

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
                            # pozostałe linie odbiornika (logi, potwierdzenia) -> dziennik usługi,
                            # podgląd na żywo: journalctl -u sosbaza -f
                            print(f"Odbiornik: {line.strip()}", flush=True)
            except Exception:  # brak portu, odłączony kabel itp.
                self.state.set_source(f"USB {self.port}", False)
                time.sleep(self.RETRY_S)


class SimulatedSource(threading.Thread):
    """Udaje odbiornik: kilka nadajników wysyła SOS, potem sygnał co ~3 s; RSSI rośnie, gdy 'ratownik' się zbliża.

    Co jakiś czas robi przerwę, żeby było widać stan "odbiornik czeka".
    """

    def __init__(self, state: StationState, node_ids: list[int]) -> None:
        super().__init__(daemon=True, name="simulated-source")
        self.state = state
        self.node_ids = node_ids or [1]
        self.seq = {n: 0 for n in self.node_ids}
        self.rssi = {n: random.uniform(-115, -100) for n in self.node_ids}

    def _line_for(self, node: int) -> str:
        # Ratownik się zbliża: RSSI powoli rośnie + szum pomiarowy
        self.rssi[node] = min(-45.0, self.rssi[node] + random.uniform(0.0, 1.5))
        msg = {
            "node": node,
            "seq": self.seq[node],
            "type": 2 if node % 2 else 1,
            "rssi": round(self.rssi[node] + random.gauss(0, 3), 1),
            "snr": round(random.uniform(-5, 10), 1),
        }
        # Nadajnik 1 ma GPS: stoi ok. 150 m na północny wschód od stacji (+ drobny szum GPS)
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
            # co ~10 s dołącza kolejny nadajnik
            if len(active) < len(self.node_ids) and tick % 4 == 1:
                active.append(self.node_ids[len(active)])
            # co ~75 s cisza na 15 s (test stanu "czeka")
            if tick % 25 >= 20:
                time.sleep(3)
                continue
            for node in active:
                line = self._line_for(node)
                if random.random() < 0.05:      # ~5% wiadomości "ginie" w eterze (test licznika strat)
                    continue
                r = Reception.from_line(line, clock.now())
                if r:
                    self.state.add_reception(r)
            time.sleep(3)

from __future__ import annotations

import json
import math
import random
import threading
import time

from . import clock
from .models import Reception
from .recorder import ReceptionRecorder
from .state import StationState

DEMO_CLIENT = "symulacja"
NODE_ID = 1
EMERGENCY_TYPE = 2

ROUTE = [
    (52.233635, 21.035879),
    (52.233214, 21.036801),
    (52.232688, 21.037831),
    (52.232412, 21.037295),
    (52.231966, 21.036587),
    (52.231585, 21.036007),
    (52.231269, 21.036093),
]
TRANSMITTER = (52.230743, 21.036200)

SLOW_POINTS = {2: 1.6, 5: 1.6}
LIGHTS_POINT, LIGHTS_WAIT_S = 1, 6.0
STOP_BEFORE_M = 4.0

CRUISE_MS, CRUISE_SIGMA, CRUISE_TAU_S = 3.6, 0.6, 10.0
ACCEL, DECEL = 0.8, 1.6

P0_DBM, PATH_N = -42.0, 2.35
SHADOW_SIGMA_DB, SHADOW_CORR_M = 3.0, 20.0
RICE_K = 6.0
NOISE_FLOOR_DBM = -105.0
TX_EVERY_S = 2.0

DEFAULT_GPS_AFTER_S = 60.0
DEFAULT_SEED = 38

PHONE_GPS_EVERY_S = 1.0
PHONE_GPS_SIGMA_M, PHONE_GPS_TAU_S = 2.5, 20.0
NODE_GPS_SIGMA_M, NODE_GPS_TAU_S = 2.5, 30.0
NODE_GPS_FIRST_ERR_M, NODE_GPS_SETTLE_S = 14.0, 20.0
NODE_WANDER_SIGMA_M, NODE_WANDER_TAU_S = 3.0, 60.0

M_PER_DEG = 111_320.0
DT = 0.1


class _Ou:
    def __init__(self, rng: random.Random, sigma: float, tau_s: float) -> None:
        self.rng, self.sigma, self.tau = rng, sigma, tau_s
        self.x = rng.gauss(0, sigma)

    def step(self, dt: float) -> float:
        a = math.exp(-dt / self.tau)
        self.x = a * self.x + math.sqrt(1 - a * a) * self.rng.gauss(0, self.sigma)
        return self.x


class DemoSource(threading.Thread):
    def __init__(self, state: StationState, gps_after_s: float = DEFAULT_GPS_AFTER_S, seed: int = DEFAULT_SEED) -> None:
        super().__init__(daemon=True, name="demo-source")
        self.state = state
        self.gps_after_s = gps_after_s
        self.rng = rng = random.Random(seed)

        demo_dir = state.settings.data_dir / "demo"
        state.recorder = ReceptionRecorder(demo_dir)
        state._station_file = demo_dir / "station.json"
        state.station = None
        state.station_track.clear()
        state.locked_client = DEMO_CLIENT
        state.set_lora_range(800.0)

        self.lat0, self.lon0 = TRANSMITTER
        self.kx = M_PER_DEG * math.cos(math.radians(self.lat0))
        self.pts = [self._xy(lat, lon) for lat, lon in ROUTE]
        self.cum = [0.0]
        for a, b in zip(self.pts, self.pts[1:]):
            self.cum.append(self.cum[-1] + math.dist(a, b))
        tail = math.dist(self.pts[-1], (0.0, 0.0))
        self.end_s = self.cum[-1] + max(0.0, tail - STOP_BEFORE_M)

        self.s, self.v = 0.0, 0.0
        self.lights_done = False
        self.lights_until: float | None = None
        self.arrived = False
        self.cruise = _Ou(rng, CRUISE_SIGMA, CRUISE_TAU_S)
        self.shadow = rng.gauss(0, SHADOW_SIGMA_DB)
        self.phone_err = (_Ou(rng, PHONE_GPS_SIGMA_M, PHONE_GPS_TAU_S), _Ou(rng, PHONE_GPS_SIGMA_M, PHONE_GPS_TAU_S))
        self.node_err = (_Ou(rng, NODE_GPS_SIGMA_M, NODE_GPS_TAU_S), _Ou(rng, NODE_GPS_SIGMA_M, NODE_GPS_TAU_S))
        self.node_bias = (rng.uniform(-1, 1), rng.uniform(-1, 1))
        self.wander = (_Ou(rng, NODE_WANDER_SIGMA_M, NODE_WANDER_TAU_S), _Ou(rng, NODE_WANDER_SIGMA_M, NODE_WANDER_TAU_S))
        self.seq = 0

    def _xy(self, lat: float, lon: float) -> tuple[float, float]:
        return (lon - self.lon0) * self.kx, (lat - self.lat0) * M_PER_DEG

    def _ll(self, x: float, y: float) -> tuple[float, float]:
        return self.lat0 + y / M_PER_DEG, self.lon0 + x / self.kx

    def _pos_at(self, s: float) -> tuple[float, float]:
        if s >= self.cum[-1]:
            ax, ay = self.pts[-1]
            d = math.hypot(ax, ay) or 1.0
            k = min(s - self.cum[-1], d) / d
            return ax - ax * k, ay - ay * k
        for i in range(len(self.cum) - 1):
            if s <= self.cum[i + 1]:
                (ax, ay), (bx, by) = self.pts[i], self.pts[i + 1]
                k = (s - self.cum[i]) / max(1e-6, self.cum[i + 1] - self.cum[i])
                return ax + (bx - ax) * k, ay + (by - ay) * k
        return self.pts[-1]

    def _speed_limit(self) -> float:
        lim = CRUISE_MS + self.cruise.x
        for i, v_slow in SLOW_POINTS.items():
            ahead = self.cum[i] - self.s
            if ahead >= 0:
                lim = min(lim, math.sqrt(v_slow ** 2 + 2 * DECEL * ahead))
        if not self.lights_done:
            ahead = self.cum[LIGHTS_POINT] - self.s
            lim = min(lim, math.sqrt(2 * DECEL * max(0.0, ahead)))
        lim = min(lim, math.sqrt(2 * DECEL * max(0.0, self.end_s - self.s)))
        return max(0.0, lim)

    def _move(self, now: float) -> None:
        self.cruise.step(DT)
        if self.arrived:
            return
        if not self.lights_done and self.cum[LIGHTS_POINT] - self.s < 0.5 and self.v < 0.3:
            if self.lights_until is None:
                self.lights_until = now + LIGHTS_WAIT_S
                self.state._log("warn", "Ratownik: stoi przed przejściem dla pieszych")
            elif now >= self.lights_until:
                self.lights_done = True
        target = self._speed_limit()
        if target > self.v:
            self.v = min(target, self.v + ACCEL * DT)
        else:
            self.v = max(target, self.v - DECEL * DT)
        self.s = min(self.end_s, self.s + self.v * DT)
        if self.end_s - self.s < 0.3 and self.v < 0.2:
            self.arrived = True
            self.v = 0.0
            self.state._log("ok", "Ratownik dotarł do nadajnika")

    def _rssi(self, dist_m: float, moved_m: float) -> float:
        a = math.exp(-moved_m / SHADOW_CORR_M)
        self.shadow = a * self.shadow + math.sqrt(1 - a * a) * self.rng.gauss(0, SHADOW_SIGMA_DB)
        los = math.sqrt(RICE_K / (RICE_K + 1))
        sc = math.sqrt(1 / (2 * (RICE_K + 1)))
        amp2 = (los + self.rng.gauss(0, sc)) ** 2 + self.rng.gauss(0, sc) ** 2
        fade_db = 10 * math.log10(max(amp2, 1e-4))
        d = math.hypot(dist_m, 1.0)
        return P0_DBM - 10 * PATH_N * math.log10(d) + self.shadow + fade_db

    def _snr(self, rssi: float) -> float:
        return 9.5 * math.tanh((rssi - NOISE_FLOOR_DBM) / 9.0) + self.rng.gauss(0, 0.6)

    def _node_gps(self, t_since_start: float, true_xy: tuple[float, float]) -> dict:
        dt_fix = t_since_start - self.gps_after_s
        if dt_fix < 0:
            frac = t_since_start / max(1.0, self.gps_after_s)
            sat = 0 if frac < 0.3 else (self.rng.choice((1, 2)) if frac < 0.6 else self.rng.choice((2, 3, 3)))
            return {"fix": 0, "sat": sat}
        settle = math.exp(-dt_fix / NODE_GPS_SETTLE_S)
        ex = self.node_err[0].x + self.node_bias[0] * NODE_GPS_FIRST_ERR_M * settle + self.rng.gauss(0, 0.8)
        ey = self.node_err[1].x + self.node_bias[1] * NODE_GPS_FIRST_ERR_M * settle + self.rng.gauss(0, 0.8)
        sat = max(4, min(9, 4 + int(dt_fix / 8)) - (1 if self.rng.random() < 0.2 else 0))
        lat, lon = self._ll(true_xy[0] + ex, true_xy[1] + ey)
        return {"fix": 1, "sat": sat, "lat": round(lat, 6), "lon": round(lon, 6)}

    def run(self) -> None:
        self.state.set_source("Symulacja (Solec)", True)
        self.state._log("ok", "Symulacja: nadajnik na osiedlu Solec, ratownik rusza z ul. Solec")
        wall0 = time.monotonic()
        t = 0.0
        next_tx, next_phone = 1.5, 0.0
        last_s_at_tx = 0.0
        while True:
            self._move(t)
            for o in (*self.node_err, *self.phone_err):
                o.step(DT)
            wx, wy = self.wander[0].step(DT), self.wander[1].step(DT)
            rx, ry = self._pos_at(self.s)

            if t >= next_phone:
                next_phone += PHONE_GPS_EVERY_S
                ex, ey = self.phone_err[0].x + self.rng.gauss(0, 0.5), self.phone_err[1].x + self.rng.gauss(0, 0.5)
                lat, lon = self._ll(rx + ex, ry + ey)
                acc = round(self.rng.uniform(3.5, 7.5) + (4.0 if self.v > 4.5 else 0.0), 1)
                self.state.set_station_position(lat, lon, acc, "gps", client=DEMO_CLIENT, device="telefon")

            if t >= next_tx:
                next_tx += TX_EVERY_S + self.rng.uniform(0.0, 0.06)
                dist = math.hypot(rx - wx, ry - wy)
                rssi = self._rssi(dist, abs(self.s - last_s_at_tx))
                last_s_at_tx = self.s
                snr = self._snr(rssi)
                seq = self.seq
                self.seq += 1
                p_ok = 0.98 / (1 + math.exp(-(snr + 11.5) / 1.0))
                if self.rng.random() < p_ok:
                    msg = {"node": NODE_ID, "seq": seq, "type": EMERGENCY_TYPE,
                           "rssi": float(round(max(-125.0, min(-25.0, rssi)))),
                           "snr": round(snr * 4) / 4}
                    msg.update(self._node_gps(t, (wx, wy)))
                    r = Reception.from_line(json.dumps(msg), clock.now())
                    if r:
                        self.state.add_reception(r)
            t += DT
            time.sleep(max(0.0, wall0 + t - time.monotonic()))

"""Symulacja pokazowa: ratownik na hulajnodze szuka nadajnika na osiedlu Solec (Warszawa, Powiśle).

    python run.py --demo                  # GPS nadajnika łapie pozycję po ok. 60 s
    python run.py --demo --gps-after 20   # GPS szybciej (krócej widać szacowanie obszaru)

Przebieg:
1. Nadajnik jest na osiedlu Solec (ul. Okrąg), ale jego GPS jeszcze nie ma pozycji (zimny start, 0-3 satelity).
   Ratownik rusza z ul. Solec, przepuszcza pieszych na przejściu, skręca w Ludną, potem w Okrąg.
   Stacja widzi tylko siłę sygnału, więc szacuje obszar z pomiarów w wielu miejscach.
2. Po ok. 60 s GPS nadajnika łapie satelity: pierwsze pozycje są niedokładne, potem się stabilizują.
   Od tej chwili mapa prowadzi linią prosto do nadajnika.
3. Ratownik zwalnia na skrzyżowaniach i zatrzymuje się kilka metrów od nadajnika (po ok. 2,5 min).

Szumy są jak w terenie: zacienienie przez budynki (zmienia się co kilkadziesiąt metrów), szybkie
zaniki sygnału pojedynczych pakietów, gubienie pakietów przy słabym sygnale, błąd GPS telefonu
i nadajnika oraz drobne ruchy osoby z nadajnikiem. Szumy losujemy ze stałym ziarnem
(DEFAULT_SEED), więc każdy pokaz przebiega tak samo. Dane idą tą samą drogą co z prawdziwego
odbiornika (linia JSON -> parser -> stan stacji), więc mapa i panele działają jak naprawdę.
Dane z symulacji zapisują się osobno, w data/demo/.
"""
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

# Trasa ratownika (środek jezdni): Solec -> Ludna -> Okrąg
ROUTE = [
    (52.233635, 21.035879),   # start: ul. Solec, ok. 150 m za wiaduktem Al. Jerozolimskich
    (52.233214, 21.036801),
    (52.232688, 21.037831),   # skrzyżowanie Solec / Ludna - skręt w prawo
    (52.232412, 21.037295),
    (52.231966, 21.036587),
    (52.231585, 21.036007),   # skręt w lewo w Okrąg
    (52.231269, 21.036093),
]
TRANSMITTER = (52.230743, 21.036200)   # nadajnik: osiedle Solec, ul. Okrąg (ok. 90 m od Ludnej)

SLOW_POINTS = {2: 1.6, 5: 1.6}   # numer punktu trasy -> prędkość na zakręcie/skrzyżowaniu [m/s]
LIGHTS_POINT, LIGHTS_WAIT_S = 1, 6.0      # przepuszcza pieszych na przejściu
STOP_BEFORE_M = 4.0                       # ratownik staje tyle metrów przed nadajnikiem

# Hulajnoga: spokojna jazda po mieście
CRUISE_MS, CRUISE_SIGMA, CRUISE_TAU_S = 3.6, 0.6, 10.0
ACCEL, DECEL = 0.8, 1.6                  # [m/s^2]

# Radio: model log-distance jak w aplikacji (TX 0 dBm: -42 dBm z 1 m) + szumy z terenu
P0_DBM, PATH_N = -42.0, 2.35
SHADOW_SIGMA_DB, SHADOW_CORR_M = 3.0, 20.0   # budynki/drzewa: zmienia się co kilkadziesiąt metrów
RICE_K = 6.0                                 # szybkie zaniki pojedynczego pakietu (odbicia od ścian)
NOISE_FLOOR_DBM = -105.0                     # szum w mieście (SNR ~ -12 dB = granica odbioru SF9)
TX_EVERY_S = 2.0

DEFAULT_GPS_AFTER_S = 60.0   # po tylu sekundach GPS nadajnika łapie pozycję
DEFAULT_SEED = 38            # ziarno szumów (inne ziarno = inny przebieg)

PHONE_GPS_EVERY_S = 1.0
PHONE_GPS_SIGMA_M, PHONE_GPS_TAU_S = 2.5, 20.0
NODE_GPS_SIGMA_M, NODE_GPS_TAU_S = 2.5, 30.0
NODE_GPS_FIRST_ERR_M, NODE_GPS_SETTLE_S = 14.0, 20.0   # pierwsze pozycje po złapaniu satelitów są gorsze
NODE_WANDER_SIGMA_M, NODE_WANDER_TAU_S = 3.0, 60.0     # osoba z nadajnikiem trochę się przesuwa

M_PER_DEG = 111_320.0
DT = 0.1


class _Ou:
    """Szum, który zmienia się płynnie (proces Ornsteina-Uhlenbecka): średnio 0, odchylenie sigma."""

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
        # Własny generator losowy ze stałym ziarnem: szumy są losowe, ale każdy pokaz przebiega tak samo.
        self.rng = rng = random.Random(seed)

        # Osobny katalog na dane z symulacji, żeby nie mieszać ich z prawdziwymi pomiarami.
        demo_dir = state.settings.data_dir / "demo"
        state.recorder = ReceptionRecorder(demo_dir)
        state._station_file = demo_dir / "station.json"
        state.station = None
        state.station_track.clear()
        state.locked_client = DEMO_CLIENT          # pozycję ratownika podaje tylko symulacja
        state.set_lora_range(800.0)

        # Trasa w metrach (x na wschód, y na północ) względem nadajnika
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

    # ---------- geometria ----------

    def _xy(self, lat: float, lon: float) -> tuple[float, float]:
        return (lon - self.lon0) * self.kx, (lat - self.lat0) * M_PER_DEG

    def _ll(self, x: float, y: float) -> tuple[float, float]:
        return self.lat0 + y / M_PER_DEG, self.lon0 + x / self.kx

    def _pos_at(self, s: float) -> tuple[float, float]:
        if s >= self.cum[-1]:          # ostatni odcinek: od końca trasy prosto do nadajnika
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

    # ---------- ruch ratownika ----------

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

    # ---------- radio ----------

    def _rssi(self, dist_m: float, moved_m: float) -> float:
        # zacienienie zmienia się płynnie wraz z drogą ratownika (model Gudmundsona)
        a = math.exp(-moved_m / SHADOW_CORR_M)
        self.shadow = a * self.shadow + math.sqrt(1 - a * a) * self.rng.gauss(0, SHADOW_SIGMA_DB)
        # szybki zanik: rozkład Rice'a (silna ścieżka + odbicia), w dB
        los = math.sqrt(RICE_K / (RICE_K + 1))
        sc = math.sqrt(1 / (2 * (RICE_K + 1)))
        amp2 = (los + self.rng.gauss(0, sc)) ** 2 + self.rng.gauss(0, sc) ** 2
        fade_db = 10 * math.log10(max(amp2, 1e-4))
        d = math.hypot(dist_m, 1.0)               # ~1 m różnicy wysokości anten
        return P0_DBM - 10 * PATH_N * math.log10(d) + self.shadow + fade_db

    def _snr(self, rssi: float) -> float:
        # SX1262: SNR rośnie z sygnałem, ale nasyca się ok. +9..10 dB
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

    # ---------- pętla ----------

    def run(self) -> None:
        self.state.set_source("Symulacja (Solec)", True)
        self.state._log("ok", "Symulacja: nadajnik na osiedlu Solec, ratownik rusza z ul. Solec")
        wall0 = time.monotonic()
        t = 0.0                                          # czas symulacji [s], krok co DT
        next_tx, next_phone = 1.5, 0.0
        last_s_at_tx = 0.0
        while True:
            self._move(t)
            for o in (*self.node_err, *self.phone_err):
                o.step(DT)
            wx, wy = self.wander[0].step(DT), self.wander[1].step(DT)
            rx, ry = self._pos_at(self.s)

            if t >= next_phone:                         # telefon ratownika: pozycja GPS co ~1 s
                next_phone += PHONE_GPS_EVERY_S
                ex, ey = self.phone_err[0].x + self.rng.gauss(0, 0.5), self.phone_err[1].x + self.rng.gauss(0, 0.5)
                lat, lon = self._ll(rx + ex, ry + ey)
                acc = round(self.rng.uniform(3.5, 7.5) + (4.0 if self.v > 4.5 else 0.0), 1)
                self.state.set_station_position(lat, lon, acc, "gps", client=DEMO_CLIENT, device="telefon")

            if t >= next_tx:                            # nadajnik: SOS co 2 s
                next_tx += TX_EVERY_S + self.rng.uniform(0.0, 0.06)
                dist = math.hypot(rx - wx, ry - wy)
                rssi = self._rssi(dist, abs(self.s - last_s_at_tx))
                last_s_at_tx = self.s
                snr = self._snr(rssi)
                seq = self.seq
                self.seq += 1
                p_ok = 0.98 / (1 + math.exp(-(snr + 11.5) / 1.0))   # słaby sygnał -> pakiety giną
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

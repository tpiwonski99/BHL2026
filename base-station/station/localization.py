"""Szacowanie pozycji nadajnika.

Teraz: skoro stacja słyszy nadajnik, to jest on na okręgu ~d metrów wokół stacji
(d z RSSI). Bez pozycji stacji - pozycja startowa z rejestru (config/nodes.json).
Później w tym module: pomiary z kilku punktów (multilateracja / mapa prawdopodobieństwa)
i tryb ciepło/zimno. Reszta aplikacji woła tylko `PositionEstimator.estimate()`.
"""
from __future__ import annotations

import math
from statistics import median

from . import clock
from .config import NodeInfo, Settings
from .models import Estimate, Reception

DEFAULT_START_RADIUS_M = 500.0
GPS_RADIUS_M = 5.0             # typowa dokładność NEO-6M na otwartym niebie
GPS_WEAK_RADIUS_M = 15.0       # mało satelitów (< 6) -> gorsza dokładność
GPS_MAX_AGE_S = 120.0          # starsza pozycja GPS przestaje być "aktualna"


def haversine_m(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
    """Odległość po powierzchni Ziemi między dwoma punktami [m]."""
    r = 6_371_000.0
    p1, p2 = math.radians(lat1), math.radians(lat2)
    dp, dl = p2 - p1, math.radians(lon2 - lon1)
    a = math.sin(dp / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2
    return 2 * r * math.asin(math.sqrt(a))


def bearing_deg(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
    """Kierunek z punktu 1 do punktu 2 w stopniach od północy (0 = N, 90 = E)."""
    p1, p2 = math.radians(lat1), math.radians(lat2)
    dl = math.radians(lon2 - lon1)
    x = math.sin(dl) * math.cos(p2)
    y = math.cos(p1) * math.sin(p2) - math.sin(p1) * math.cos(p2) * math.cos(dl)
    return (math.degrees(math.atan2(x, y)) + 360.0) % 360.0


def rssi_to_distance_m(rssi_dbm: float, rssi_at_1m: float, n: float) -> float:
    """Model log-distance: d = 10^((RSSI_1m - RSSI) / (10 * n)). Wynik orientacyjny (±50%)."""
    return 10 ** ((rssi_at_1m - rssi_dbm) / (10 * n))


class PositionEstimator:
    def __init__(self, settings: Settings) -> None:
        self.settings = settings

    def distance_from_receiver_m(self, history: list[Reception]) -> float | None:
        """Odległość nadajnik-odbiornik z mediany RSSI ostatnich 5 wiadomości."""
        if not history:
            return None
        rssi = median(r.rssi for r in history[-5:])
        return rssi_to_distance_m(rssi, self.settings.rssi_at_1m_dbm, self.settings.path_loss_exponent)

    def rssi_trend_db(self, history: list[Reception]) -> float | None:
        """Zmiana sygnału: mediana 3 ostatnich minus mediana 5 wcześniejszych wiadomości [dB].

        Dodatnia = sygnał rośnie (ratownik się zbliża, "cieplej"), ujemna = słabnie ("zimniej").
        """
        if len(history) < 6:
            return None
        recent = median(r.rssi for r in history[-3:])
        before = median(r.rssi for r in history[-8:-3])
        return round(recent - before, 1)

    def estimate(self, node: NodeInfo | None, history: list[Reception],
                 station: dict | None = None) -> Estimate | None:
        """Najlepsza znana pozycja nadajnika."""
        # 1) Nadajnik sam podał pozycję z GPS (najświeższa z historii) - najlepsze źródło.
        last_gps = next((r for r in reversed(history) if r.has_gps), None)
        if last_gps and clock.now() - last_gps.t <= GPS_MAX_AGE_S:
            radius = GPS_RADIUS_M if last_gps.sat >= 6 else GPS_WEAK_RADIUS_M
            return Estimate(last_gps.lat, last_gps.lon, radius, "gps", round(clock.now() - last_gps.t, 1))
        # 2) Słyszymy nadajnik i znamy pozycję stacji -> nadajnik jest ok. d metrów od stacji
        # (kierunek nieznany). To "okrąg" wokół stacji, a nie punkt z rejestru.
        if station and history:
            d = self.distance_from_receiver_m(history)
            if d is not None:
                return Estimate(station["lat"], station["lon"], round(d, 1), "ring")
        # 3) Brak GPS i pozycji stacji -> pozycja startowa z rejestru.
        # TODO: pomiary z kilku pozycji stacji -> mapa prawdopodobieństwa, potem ciepło/zimno.
        if node is None:
            return None
        return Estimate(node.lat, node.lon, DEFAULT_START_RADIUS_M, "registry")

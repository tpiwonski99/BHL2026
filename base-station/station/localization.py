"""Szacowanie pozycji nadajnika.

Teraz: pozycja startowa z rejestru (config/nodes.json).
Później w tym module: pomiary z kilku punktów (multilateracja / mapa prawdopodobieństwa)
i tryb ciepło/zimno. Reszta aplikacji woła tylko `PositionEstimator.estimate()`.
"""
from __future__ import annotations

from statistics import median

from .config import NodeInfo, Settings
from .models import Estimate, Reception

DEFAULT_START_RADIUS_M = 500.0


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

    def estimate(self, node: NodeInfo | None, history: list[Reception]) -> Estimate | None:
        """Najlepsza znana pozycja nadajnika."""
        if node is None:
            return None
        # TODO: gdy będą pomiary z kilku pozycji ratownika -> multilateracja.
        return Estimate(node.lat, node.lon, DEFAULT_START_RADIUS_M, "registry")

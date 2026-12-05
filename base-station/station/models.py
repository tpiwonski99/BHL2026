"""Struktury danych przepływające przez aplikację."""
from __future__ import annotations

import json
from dataclasses import asdict, dataclass


@dataclass(frozen=True)
class Reception:
    """Jedna wiadomość odebrana przez odbiornik LoRa.

    Odbiornik wypisuje na USB jedną linię JSON na wiadomość, np.:
        {"node": 1, "seq": 5, "type": 2, "rssi": -72, "snr": 9.5}
    """
    node: int          # deviceId nadajnika
    seq: int           # numer kolejny wiadomości
    type: int          # rodzaj zagrożenia (EmergencyType w firmware)
    rssi: float        # siła sygnału [dBm]
    snr: float         # stosunek sygnał/szum [dB]
    t: float           # czas odbioru (epoch, nadawany przez stację)

    @classmethod
    def from_line(cls, line: str, t: float) -> "Reception | None":
        """Parsuje linię z odbiornika. Zwraca None dla linii, które nie są wiadomością (np. logi)."""
        line = line.strip()
        if not line.startswith("{"):
            return None
        try:
            d = json.loads(line)
            return cls(
                node=int(d["node"]),
                seq=int(d.get("seq", 0)),
                type=int(d.get("type", 0)),
                rssi=float(d.get("rssi", 0.0)),
                snr=float(d.get("snr", 0.0)),
                t=t,
            )
        except (ValueError, KeyError, TypeError):
            return None

    def to_dict(self) -> dict:
        return asdict(self)


@dataclass
class Estimate:
    """Szacowana pozycja nadajnika. Na razie: pozycja startowa z rejestru."""
    lat: float
    lon: float
    radius_m: float    # promień niepewności
    method: str        # skąd wynik, np. "registry", później "multilateration", "hot-cold"

    def to_dict(self) -> dict:
        return asdict(self)

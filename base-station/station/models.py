from __future__ import annotations

import json
from dataclasses import asdict, dataclass


@dataclass(frozen=True)
class Reception:
    node: int
    seq: int
    type: int
    rssi: float
    snr: float
    t: float
    fix: int = 0
    sat: int = 0
    lat: float | None = None
    lon: float | None = None

    @classmethod
    def from_line(cls, line: str, t: float) -> "Reception | None":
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
                fix=int(d.get("fix", 0)),
                sat=int(d.get("sat", 0)),
                lat=float(d["lat"]) if d.get("lat") is not None else None,
                lon=float(d["lon"]) if d.get("lon") is not None else None,
            )
        except (ValueError, KeyError, TypeError):
            return None

    @property
    def has_gps(self) -> bool:
        return bool(self.fix) and self.lat is not None and self.lon is not None

    def to_dict(self) -> dict:
        return asdict(self)


@dataclass
class Estimate:
    lat: float
    lon: float
    radius_m: float
    method: str
    age_s: float | None = None

    def to_dict(self) -> dict:
        return asdict(self)

"""Kafelki mapy ulic z pamięcią podręczną na dysku.

Kafelek jest pobierany z OpenStreetMap tylko wtedy, gdy ktoś ogląda dany fragment mapy
(bez masowego pobierania – zgodnie z zasadami tile.openstreetmap.org), i zapisywany w data/tiles.
Bez internetu serwowane są kafelki z dysku, więc obejrzany wcześniej obszar działa offline.
"""
from __future__ import annotations

import threading
import urllib.request
from pathlib import Path

from .config import Settings

FETCH_TIMEOUT_S = 4.0


class TileCache:
    def __init__(self, settings: Settings) -> None:
        self.s = settings
        self.root = settings.data_dir / "tiles"
        self._lock = threading.Lock()
        self.online = True   # ostatnia próba pobrania się udała

    def path(self, z: int, x: int, y: int) -> Path:
        return self.root / str(z) / str(x) / f"{y}.png"

    def get(self, z: int, x: int, y: int) -> bytes | None:
        if not (self.s.tile_min_zoom <= z <= self.s.tile_max_zoom) or not (0 <= x < 2 ** z and 0 <= y < 2 ** z):
            return None
        p = self.path(z, x, y)
        if p.exists():
            return p.read_bytes()
        data = self._fetch(z, x, y)
        if data:
            with self._lock:
                p.parent.mkdir(parents=True, exist_ok=True)
                p.write_bytes(data)
        return data

    def _fetch(self, z: int, x: int, y: int) -> bytes | None:
        url = self.s.tile_upstream.format(z=z, x=x, y=y)
        req = urllib.request.Request(url, headers={"User-Agent": self.s.tile_user_agent})
        try:
            with urllib.request.urlopen(req, timeout=FETCH_TIMEOUT_S) as r:
                data = r.read()
            self.online = True
            return data
        except Exception:
            self.online = False
            return None

    def cached_count(self) -> int:
        return sum(1 for _ in self.root.rglob("*.png")) if self.root.exists() else 0

"""Ustawienia stacji bazowej i rejestr nadajników."""
from __future__ import annotations

import json
from dataclasses import dataclass, field
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DEFAULT_NODES_FILE = BASE_DIR / "config" / "nodes.json"


@dataclass(frozen=True)
class NodeInfo:
    """Nadajnik zarejestrowany w systemie: id z wiadomości -> przyjęta pozycja startowa."""
    node_id: int
    name: str
    lat: float
    lon: float


@dataclass
class Settings:
    # Źródło danych
    serial_port: str | None = None      # np. "/dev/ttyACM0" (RPi) albo "COM4" (Windows)
    baud: int = 115200
    simulate: bool = False              # True = generator danych zamiast odbiornika

    # Kiedy uznajemy, że odbiornik "nie odbiera" / nadajnik "zamilkł"
    rx_timeout_s: float = 10.0
    node_lost_s: float = 30.0

    # Model RSSI -> odległość. Skalibrowane miarką (TX 0 dBm): 1 m -> -42 dBm, 2 m -> -49 dBm.
    # Muszą być takie same jak rssiAt1m / pathLossExponent w firmware/include/common/config.h
    rssi_at_1m_dbm: float = -42.0
    path_loss_exponent: float = 2.3

    # Zasięg LoRa rysowany wokół stacji (zmienny suwakiem w interfejsie)
    lora_range_m: float = 1500.0

    # Mapa ulic: kafelki OpenStreetMap pobierane przy oglądaniu i zapisywane na dysk,
    # więc obejrzany wcześniej obszar działa potem bez internetu.
    tile_upstream: str = "https://tile.openstreetmap.org/{z}/{x}/{y}.png"
    tile_user_agent: str = "BHL2026-LoRa-base-station/0.1 (hackathon prototype)"
    tile_min_zoom: int = 11
    tile_max_zoom: int = 19

    # Serwer WWW
    host: str = "0.0.0.0"
    port: int = 8000

    data_dir: Path = BASE_DIR / "data"    # dane robocze: pozycja stacji, kafelki, zapis pomiarów (poza gitem)

    nodes_file: Path = DEFAULT_NODES_FILE
    emergency_labels: dict[int, str] = field(default_factory=dict)
    nodes: dict[int, NodeInfo] = field(default_factory=dict)

    def load_nodes(self) -> None:
        """Wczytuje config/nodes.json (rejestr nadajników i etykiety typów zagrożeń)."""
        data = json.loads(Path(self.nodes_file).read_text(encoding="utf-8"))
        self.emergency_labels = {int(k): v for k, v in data.get("emergency_types", {}).items()}
        self.nodes = {
            int(n["id"]): NodeInfo(int(n["id"]), n["name"], float(n["lat"]), float(n["lon"]))
            for n in data.get("nodes", [])
        }

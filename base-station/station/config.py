from __future__ import annotations

import json
from dataclasses import dataclass, field
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DEFAULT_NODES_FILE = BASE_DIR / "config" / "nodes.json"


@dataclass(frozen=True)
class NodeInfo:
    node_id: int
    name: str
    lat: float
    lon: float


@dataclass
class Settings:
    serial_port: str | None = None
    baud: int = 115200
    simulate: bool = False

    rx_timeout_s: float = 10.0
    node_lost_s: float = 30.0

    rssi_at_1m_dbm: float = -42.0
    path_loss_exponent: float = 2.3

    lora_range_m: float = 1500.0

    tile_upstream: str = "https://tile.openstreetmap.org/{z}/{x}/{y}.png"
    tile_user_agent: str = "BHL2026-LoRa-base-station/0.1 (hackathon prototype)"
    tile_min_zoom: int = 11
    tile_max_zoom: int = 19

    host: str = "0.0.0.0"
    port: int = 8000

    data_dir: Path = BASE_DIR / "data"

    nodes_file: Path = DEFAULT_NODES_FILE
    emergency_labels: dict[int, str] = field(default_factory=dict)
    nodes: dict[int, NodeInfo] = field(default_factory=dict)

    def load_nodes(self) -> None:
        data = json.loads(Path(self.nodes_file).read_text(encoding="utf-8"))
        self.emergency_labels = {int(k): v for k, v in data.get("emergency_types", {}).items()}
        self.nodes = {
            int(n["id"]): NodeInfo(int(n["id"]), n["name"], float(n["lat"]), float(n["lon"]))
            for n in data.get("nodes", [])
        }

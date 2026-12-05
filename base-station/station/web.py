"""Serwer WWW: strona z mapą, API ze stanem i strumień zdarzeń na żywo (Server-Sent Events)."""
from __future__ import annotations

import json
import queue
from pathlib import Path

from flask import Flask, Response, abort, jsonify, request, send_from_directory

from .state import StationState
from .tiles import TileCache

STATIC_DIR = Path(__file__).resolve().parent / "web" / "static"
MOBILE_UA = ("Android", "iPhone", "iPad", "Mobile")


def _is_phone() -> bool:
    ua = request.headers.get("User-Agent", "")
    return any(m in ua for m in MOBILE_UA)
SNAPSHOT_EVERY_S = 1.0


def create_app(state: StationState) -> Flask:
    app = Flask(__name__, static_folder=str(STATIC_DIR), static_url_path="/static")
    tiles = TileCache(state.settings)

    @app.get("/")
    def index():
        return send_from_directory(STATIC_DIR, "index.html")

    @app.get("/api/state")
    def api_state():
        return jsonify(state.snapshot())

    @app.post("/api/station/position")
    def api_station_position():
        """Pozycja ratownika z GPS przeglądarki (telefonu albo laptopa).

        client = losowy identyfikator karty przeglądarki, device = "telefon" / "komputer",
        client_t = czas urządzenia (epoch s) - do ustawienia zegara, gdy Raspberry nie ma internetu.
        """
        d = request.get_json(force=True)
        try:
            lat, lon = float(d["lat"]), float(d["lon"])
        except (KeyError, TypeError, ValueError):
            abort(400)
        acc = d.get("accuracy_m")
        device = str(d.get("device") or "")[:20] or None
        if device == "telefon" or _is_phone():
            state.phone_seen()
        if d.get("client_t") is not None:
            try:
                state.sync_clock(float(d["client_t"]), device)
            except (TypeError, ValueError):
                pass
        pos = state.set_station_position(lat, lon, float(acc) if acc is not None else None,
                                         "gps" if d.get("source") == "gps" else "manual",
                                         client=str(d.get("client") or "")[:40] or None, device=device)
        return jsonify(pos)

    @app.post("/api/station/range")
    def api_station_range():
        d = request.get_json(force=True)
        return jsonify({"lora_range_m": state.set_lora_range(d.get("range_m", state.lora_range_m))})

    @app.get("/tiles/<int:z>/<int:x>/<int:y>.png")
    def tile(z: int, x: int, y: int):
        data = tiles.get(z, x, y)
        if data is None:
            abort(404)
        return Response(data, mimetype="image/png", headers={"Cache-Control": "public, max-age=604800"})

    @app.get("/api/tiles/info")
    def tiles_info():
        return jsonify({"cached": tiles.cached_count(), "online": tiles.online})

    @app.get("/api/stream")
    def api_stream():
        """Co sekundę pełny stan + od razu każde nowe zdarzenie."""
        phone = _is_phone()

        def gen():
            q = state.subscribe()
            if phone:
                state.phone_seen(+1)
            try:
                yield _sse("snapshot", state.snapshot())
                while True:
                    try:
                        kind, data = q.get(timeout=SNAPSHOT_EVERY_S)
                        yield _sse(kind, data)
                    except queue.Empty:
                        yield _sse("snapshot", state.snapshot())
            finally:
                state.unsubscribe(q)
                if phone:
                    state.phone_seen(-1)

        return Response(gen(), mimetype="text/event-stream",
                        headers={"Cache-Control": "no-cache", "X-Accel-Buffering": "no"})

    return app


def _sse(kind: str, data: dict) -> str:
    return f"event: {kind}\ndata: {json.dumps(data, ensure_ascii=False)}\n\n"

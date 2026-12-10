from __future__ import annotations

import threading
import time

MIN_CORRECTION_S = 30.0
MIN_VALID_EPOCH = 1_700_000_000

_offset = 0.0
_lock = threading.Lock()


def now() -> float:
    return time.time() + _offset


def offset_s() -> float:
    return _offset


def sync(client_t: float) -> float | None:
    global _offset
    if client_t < MIN_VALID_EPOCH:
        return None
    diff = client_t - time.time()
    with _lock:
        if abs(diff - _offset) < MIN_CORRECTION_S:
            return None
        _offset = diff
        return diff

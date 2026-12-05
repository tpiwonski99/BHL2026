"""Zegar aplikacji.

Raspberry Pi bez internetu nie zna aktualnej godziny (brak NTP, brak baterii zegara),
więc po włączeniu może mieć czas sprzed wielu godzin. Gdy telefon ratownika wyśle swój czas
(razem z pozycją GPS), przesuwamy zegar aplikacji o różnicę. Systemowego zegara nie ruszamy.
Cała aplikacja bierze czas z `now()` zamiast z `time.time()`.
"""
from __future__ import annotations

import threading
import time

MIN_CORRECTION_S = 30.0       # mniejszych różnic nie poprawiamy (opóźnienia sieci, drobne odchyłki)
MIN_VALID_EPOCH = 1_700_000_000  # odrzucamy czas sprzed 2023 - urządzenie z ewidentnie złym zegarem

_offset = 0.0
_lock = threading.Lock()


def now() -> float:
    return time.time() + _offset


def offset_s() -> float:
    return _offset


def sync(client_t: float) -> float | None:
    """Ustawia poprawkę wg czasu z telefonu. Zwraca nową poprawkę [s], gdy się zmieniła, inaczej None."""
    global _offset
    if client_t < MIN_VALID_EPOCH:
        return None
    diff = client_t - time.time()
    with _lock:
        if abs(diff - _offset) < MIN_CORRECTION_S:
            return None
        _offset = diff
        return diff

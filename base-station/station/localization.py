"""Szacowanie pozycji nadajnika.

Kolejność źródeł (od najlepszego):
1. GPS nadajnika (gdy jest świeży) - zawsze ma pierwszeństwo.
2. Obszar z pomiarów w wielu miejscach (`estimate_area`): ratownik chodzi z odbiornikiem,
   każdy pakiet to siła sygnału + pozycja GPS telefonu. Szukamy miejsca, z którego nadajnik
   najlepiej tłumaczy wszystkie pomiary naraz -> mapa prawdopodobieństwa i obszar.
3. Okrąg ~d metrów wokół ratownika (d z RSSI) - gdy pomiarów z różnych miejsc jest za mało.
4. Pozycja startowa z rejestru (config/nodes.json).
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

# --- obszar z pomiarów w wielu miejscach ---
AREA_WINDOW_S = 900.0          # bierzemy pomiary z ostatnich 15 minut
AREA_MAX_POS_AGE_S = 20.0      # pozycja ratownika starsza niż tyle przy odbiorze pakietu -> pomiar pomijamy
AREA_MAX_POS_ACC_M = 40.0      # tak samo przy słabej dokładności GPS telefonu
AREA_SPOT_M = 15.0             # pomiary w promieniu ~15 m łączymy w jedno "miejsce" (mediana RSSI)
AREA_MAX_SPOTS = 80            # więcej miejsc -> większe kratki (żeby Raspberry liczyło szybko)
AREA_MIN_SPOTS = 4             # minimum różnych miejsc...
AREA_MIN_SPAN_M = 25.0         # ...rozrzuconych na co najmniej tyle metrów
AREA_GRID = 41                 # siatka 41 x 41 punktów na obszarze zasięgu
AREA_N_VALUES = (2.2, 2.8, 3.5)  # nie znamy tłumienia w terenie - sprawdzamy kilka (otwarta przestrzeń .. miasto)
AREA_SHADOW_DB2 = 16.0         # wariancja zacienienia (budynki, drzewa) ~4 dB...
AREA_FADE_DB2 = 20.0           # ...plus szybkie wahania pojedynczego pakietu, maleją przy uśrednianiu
AREA_TEMPER = 0.33             # sąsiednie miejsca mają podobne zacienienie (nie są niezależne) -> ostrożniej
AREA_P0_SIGMA_DB = 15.0        # moc nadajnika znamy tylko z grubsza (biurko 0 dBm, teren 14 dBm)
AREA_HEAT_MASS = 0.9           # na mapie rysujemy kratki, które razem mają 90% prawdopodobieństwa
AREA_HEAT_MAX_CELLS = 400
M_PER_DEG = 111_320.0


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


def _spots(samples: list[dict], now: float, size_m: float):
    """Pomiary -> miejsca: (x, y, mediana RSSI, liczba pakietów) w metrach od punktu odniesienia."""
    valid = []
    for s in samples:
        st = s.get("station")
        if not st or now - s["t"] > AREA_WINDOW_S or s["t"] - (st.get("t") or 0) > AREA_MAX_POS_AGE_S:
            continue
        acc = st.get("accuracy_m")
        if acc is not None and acc > AREA_MAX_POS_ACC_M:
            continue
        valid.append((st["lat"], st["lon"], s["rssi"]))
    if not valid:
        return None, []
    lat0, lon0 = valid[-1][0], valid[-1][1]
    kx = M_PER_DEG * math.cos(math.radians(lat0))
    while True:
        groups: dict[tuple[int, int], list] = {}
        for lat, lon, rssi in valid:
            x, y = (lon - lon0) * kx, (lat - lat0) * M_PER_DEG
            groups.setdefault((round(x / size_m), round(y / size_m)), []).append((x, y, rssi))
        if len(groups) <= AREA_MAX_SPOTS:
            break
        size_m *= 1.5
    spots = [(sum(p[0] for p in g) / len(g), sum(p[1] for p in g) / len(g), median(p[2] for p in g), len(g))
             for g in groups.values()]
    return (lat0, lon0, kx), spots


def area_progress(samples: list[dict], now: float) -> dict:
    """Ile różnych miejsc pomiaru już mamy i jak daleko od siebie (do podpowiedzi "przejdź dalej")."""
    ref, spots = _spots(samples, now, AREA_SPOT_M)
    span = max((math.hypot(a[0] - b[0], a[1] - b[1]) for a in spots for b in spots), default=0.0)
    return {"spots": len(spots), "span_m": round(span), "need_spots": AREA_MIN_SPOTS, "need_span_m": AREA_MIN_SPAN_M}


def estimate_area(samples: list[dict], now: float, search_radius_m: float, p0_guess_dbm: float) -> dict | None:
    """Obszar, w którym najpewniej jest nadajnik, z pomiarów RSSI w wielu miejscach.

    Model: RSSI = P0 - 10 n log10(d). Dla każdego punktu siatki liczymy, jak dobrze ten model
    tłumaczy wszystkie pomiary (P0 dopasowujemy, n sprawdzamy kilka). Liczy się głównie to,
    gdzie sygnał rośnie, a gdzie słabnie - dokładna moc nadajnika nie jest potrzebna.
    Zwraca None, gdy pomiarów z różnych miejsc jest jeszcze za mało.
    """
    ref, spots = _spots(samples, now, AREA_SPOT_M)
    if ref is None or len(spots) < AREA_MIN_SPOTS:
        return None
    xs, ys = [s[0] for s in spots], [s[1] for s in spots]
    span = max(math.hypot(a[0] - b[0], a[1] - b[1]) for a in spots for b in spots)
    if span < AREA_MIN_SPAN_M:
        return None
    lat0, lon0, kx = ref

    # Czy trasa to prawie prosta linia? Wtedy wychodzą dwa lustrzane obszary po obu stronach.
    mx, my = sum(xs) / len(xs), sum(ys) / len(ys)
    sxx = sum((x - mx) ** 2 for x in xs) / len(xs)
    syy = sum((y - my) ** 2 for y in ys) / len(ys)
    sxy = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / len(xs)
    tr, det = sxx + syy, sxx * syy - sxy ** 2
    disc = math.sqrt(max(0.0, tr * tr / 4 - det))
    lmax, lmin = tr / 2 + disc, max(0.0, tr / 2 - disc)
    straight = math.sqrt(lmin / lmax) < 0.2 if lmax > 0 else True

    w = [1.0 / (AREA_SHADOW_DB2 + AREA_FADE_DB2 / s[3]) for s in spots]
    rssi = [s[2] for s in spots]
    sw = sum(w) + 1.0 / AREA_P0_SIGMA_DB ** 2
    prior_w = 1.0 / AREA_P0_SIGMA_DB ** 2

    def loglik(gx: float, gy: float) -> float:
        lg = [math.log10((gx - s[0]) ** 2 + (gy - s[1]) ** 2 + 4.0) for s in spots]   # +4: wysokość ~2 m
        best = []
        for n in AREA_N_VALUES:
            a = 5.0 * n                      # 10 n log10(d) = 5 n log10(d^2)
            v = [r + a * l for r, l in zip(rssi, lg)]
            swv = sum(wi * vi for wi, vi in zip(w, v)) + prior_w * p0_guess_dbm
            swv2 = sum(wi * vi * vi for wi, vi in zip(w, v)) + prior_w * p0_guess_dbm ** 2
            p0 = swv / sw
            best.append(-0.5 * (swv2 - 2 * p0 * swv + p0 * p0 * sw))
        m = max(best)
        return AREA_TEMPER * (m + math.log(sum(math.exp(b - m) for b in best)))

    half = max(200.0, min(search_radius_m, 2000.0))
    step = 2 * half / (AREA_GRID - 1)
    cells = []
    for i in range(AREA_GRID):
        for j in range(AREA_GRID):
            gx, gy = mx - half + i * step, my - half + j * step
            if (gx - mx) ** 2 + (gy - my) ** 2 <= half * half:
                cells.append((gx, gy, loglik(gx, gy)))
    top = max(c[2] for c in cells)
    probs = [(c[0], c[1], math.exp(c[2] - top)) for c in cells]
    total = sum(p[2] for p in probs)
    probs = [(x, y, p / total) for x, y, p in probs]
    bx, by, _ = max(probs, key=lambda c: c[2])

    # Dokładniej wokół najlepszej kratki
    fine = step / 5
    best = (bx, by, loglik(bx, by))
    for i in range(-10, 11):
        for j in range(-10, 11):
            gx, gy = bx + i * fine, by + j * fine
            ll = loglik(gx, gy)
            if ll > best[2]:
                best = (gx, gy, ll)
    bx, by = best[0], best[1]

    # Wielkość obszaru: najbardziej prawdopodobne kratki, które razem mają 50% prawdopodobieństwa,
    # zamienione na promień koła o tej samej powierzchni. Pełny kształt pokazuje mapa (90%).
    acc, cells50 = 0.0, 0
    for p in sorted((c[2] for c in probs), reverse=True):
        acc += p
        cells50 += 1
        if acc >= 0.5:
            break
    radius = max(math.sqrt(cells50 * step * step / math.pi), step / 2, 15.0)

    def to_ll(x: float, y: float) -> tuple[float, float]:
        return lat0 + y / M_PER_DEG, lon0 + x / kx

    heat, acc = [], 0.0
    pmax = max(p for _, _, p in probs)
    for x, y, p in sorted(probs, key=lambda c: -c[2]):
        if acc >= AREA_HEAT_MASS or len(heat) >= AREA_HEAT_MAX_CELLS:
            break
        acc += p
        la, lo = to_ll(x, y)
        heat.append([round(la, 6), round(lo, 6), round(p / pmax, 2)])
    lat, lon = to_ll(bx, by)
    return {
        "lat": lat, "lon": lon, "radius_m": round(radius, 1),
        "spots": len(spots), "samples": sum(s[3] for s in spots), "span_m": round(span),
        "straight": straight, "cell_m": round(step, 1), "heat": heat, "t": now,
    }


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
                 station: dict | None = None, area: dict | None = None) -> Estimate | None:
        """Najlepsza znana pozycja nadajnika."""
        # 1) Nadajnik sam podał pozycję z GPS (najświeższa z historii) - najlepsze źródło.
        last_gps = next((r for r in reversed(history) if r.has_gps), None)
        if last_gps and clock.now() - last_gps.t <= GPS_MAX_AGE_S:
            radius = GPS_RADIUS_M if last_gps.sat >= 6 else GPS_WEAK_RADIUS_M
            return Estimate(last_gps.lat, last_gps.lon, radius, "gps", round(clock.now() - last_gps.t, 1))
        # 2) Obszar z pomiarów w wielu miejscach (liczony w tle przez StationState).
        if area:
            return Estimate(area["lat"], area["lon"], area["radius_m"], "area")
        # 3) Słyszymy nadajnik i znamy pozycję stacji -> nadajnik jest ok. d metrów od stacji
        # (kierunek nieznany). To "okrąg" wokół stacji, a nie punkt z rejestru.
        if station and history:
            d = self.distance_from_receiver_m(history)
            if d is not None:
                return Estimate(station["lat"], station["lon"], round(d, 1), "ring")
        # 4) Brak GPS i pozycji stacji -> pozycja startowa z rejestru.
        if node is None:
            return None
        return Estimate(node.lat, node.lon, DEFAULT_START_RADIUS_M, "registry")

"""Mały ekran statusowy na Raspberry Pi: e-papier Waveshare 2,9" (296x128, SPI) albo OLED 128x64 (I2C).

Pokazuje najbliższe zgłoszenie SOS:
    lewa część  - róża wiatrów N/E/S/W ze strzałką "idź w tę stronę" (północ = góra ekranu),
    prawa część - odległość, kierunek w stopniach, typ zgłoszenia, źródło pozycji.
Gdy nadajnik nie ma GPS, kierunek jest nieznany: zamiast strzałki "?", a pod spodem "cieplej / zimniej".

Ekran działa w osobnym wątku i czyta stan aplikacji co sekundę. Gdy ekranu nie ma albo brakuje
bibliotek, aplikacja działa dalej normalnie (tylko wypisuje ostrzeżenie).
Rysowanie (`render`) nie zależy od sprzętu, więc da się je podejrzeć jako obrazek PNG.

E-papier odświeża się wolno i nie lubi ciągłych zmian, dlatego: odświeżamy tylko, gdy obraz się zmienił,
odległość i kąt są zaokrąglane, odświeżanie jest częściowe (bez mrugania), a co jakiś czas pełne
(czyści "duchy" poprzednich obrazów).
"""
from __future__ import annotations

import math
import threading
import time
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageFont

REFRESH_S = 1.0
HINT_REFRESH_S = 30.0     # co ile sprawdzamy sieć Wi-Fi i adres IP (zmieniają się po przełączeniu sieci)
FULL_REFRESH_S = 3.5      # ile trwa pełne odświeżenie e-papieru (gdy BUSY nie działa, czekamy tyle)
PARTIAL_REFRESH_S = 1.0   # ile trwa częściowe odświeżenie
FONT_FILES = [
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",   # Raspberry Pi OS: sudo apt install fonts-dejavu-core
    "C:/Windows/Fonts/arialbd.ttf",
]
SHORT_TYPES = {1: "OGÓLNE", 2: "MEDYCZ"}   # krótkie nazwy EmergencyType na mały ekran
DIRS = ["N", "NE", "E", "SE", "S", "SW", "W", "NW"]

_fonts: dict[int, ImageFont.ImageFont] = {}


def _font(size: int) -> ImageFont.ImageFont:
    if size not in _fonts:
        path = next((f for f in FONT_FILES if Path(f).exists()), None)
        _fonts[size] = ImageFont.truetype(path, size) if path else ImageFont.load_default(size)
    return _fonts[size]



def _text(d: ImageDraw.ImageDraw, xy, text: str, size: int, max_w: int, anchor: str = "la", ink: int = 255) -> None:
    """Tekst w największym rozmiarze (od `size` w dół), który mieści się w max_w pikselach."""
    for s in range(size, 7, -1):
        f = _font(s)
        if d.textlength(text, font=f) <= max_w:
            break
    d.text(xy, text, font=f, fill=ink, anchor=anchor)


def fmt_dist(m: float | None, approx: bool) -> str:
    """Odległość zaokrąglona tak, żeby ekran nie zmieniał się przy każdym drobnym wahaniu."""
    if m is None:
        return "—"
    if m >= 1000:
        s = f"{m / 1000:.1f} km"
    elif m >= 100:
        s = f"{round(m / 10) * 10:.0f} m"
    elif m >= 10:
        s = f"{round(m / 5) * 5:.0f} m" if approx else f"{m:.0f} m"
    else:
        s = f"{m:.0f} m"
    return ("~" + s) if approx else s


def pick_target(nodes: list[dict]) -> dict | None:
    """Najbliższy aktywny nadajnik (gdy żaden nie jest aktywny - ostatnio słyszany)."""
    if not nodes:
        return None
    def dist(n: dict) -> float:
        d = n.get("target_distance_m") if n.get("target_distance_m") is not None else n.get("distance_m")
        return d if d is not None else 1e12
    active = [n for n in nodes if not n.get("lost")]
    return min(active, key=dist) if active else nodes[0]


def _compass(d: ImageDraw.ImageDraw, cx: int, cy: int, r: int, bearing: float | None, ink: int) -> None:
    d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=ink, width=max(1, r // 28))
    for i in range(8):   # kreski co 45°
        a = math.radians(i * 45)
        inner = r - (r // 7 if i % 2 else r // 14 + 1)
        d.line((cx + inner * math.sin(a), cy - inner * math.cos(a), cx + r * math.sin(a), cy - r * math.cos(a)),
               fill=ink, width=max(1, r // 30))
    letter = _font(max(9, r // 3))
    for label, a in (("N", 0), ("E", 90), ("S", 180), ("W", 270)):
        rad = math.radians(a)
        dist = r - max(9, r // 3) * 0.95
        d.text((cx + dist * math.sin(rad), cy - dist * math.cos(rad)), label, font=letter, fill=ink, anchor="mm")
    if bearing is None:
        d.text((cx, cy), "?", font=_font(max(12, r // 2)), fill=ink, anchor="mm")
        return
    a = math.radians(bearing)
    tip = (cx + (r - 3) * math.sin(a), cy - (r - 3) * math.cos(a))
    back = r * 0.42
    left = (cx + back * math.sin(a + 2.6), cy - back * math.cos(a + 2.6))
    right = (cx + back * math.sin(a - 2.6), cy - back * math.cos(a - 2.6))
    d.polygon([tip, left, (cx, cy), right], fill=ink)
    k = max(2, r // 15)
    d.ellipse((cx - k, cy - k, cx + k, cy + k), fill=255 - ink, outline=ink)


def render(snap: dict, hotspot_hint: str = "", size: tuple[int, int] = (128, 64), inverted: bool = False) -> Image.Image:
    """Obraz ekranu dla danego stanu aplikacji. OLED: jasny tekst na czarnym (inverted=False),
    e-papier: czarny tekst na białym (inverted=True)."""
    W, H = size
    bg, ink = (255, 0) if inverted else (0, 255)
    img = Image.new("1", (W, H), bg)
    d = ImageDraw.Draw(img)
    k = H / 64   # skala względem ekranu 128x64

    def text(xy, t, sz, max_w, anchor="la"):
        _text(d, xy, t, round(sz * k), max_w, anchor, ink)

    rx = snap.get("receiver", {})
    nodes = snap.get("nodes", [])
    me = snap.get("station", {}).get("position")
    n = pick_target(nodes)

    if not rx.get("connected"):
        text((W // 2, 18 * k), "BRAK", 22, W - 2, "mm")
        text((W // 2, 40 * k), "odbiornika LoRa", 12, W - 2, "mm")
        text((W // 2, 56 * k), "podłącz ESP przez USB", 9, W - 2, "mm")
        return img

    if n is None and snap.get("phone_connected"):
        # Telefon już połączony - adres niepotrzebny, sam status większymi literami
        text((W // 2, 20 * k), "Nasłuch - brak SOS", 13, W - 4, "mm")
        text((W // 2, 44 * k), "GPS ratownika: " + ("OK" if me else "BRAK"), 12, W - 4, "mm")
        return img

    if n is None:
        text((W // 2, 10 * k), "Nasłuch - brak SOS", 12, W - 2, "mm")
        text((W // 2, 26 * k), "GPS ratownika: " + ("OK" if me else "BRAK"), 10, W - 2, "mm")
        d.line((0, 36 * k, W, 36 * k), fill=ink, width=max(1, round(k)))
        if hotspot_hint:
            for i, line in enumerate(hotspot_hint.split("\n")[:2]):
                text((W // 2, (46 + 11 * i) * k), line, 10, W - 2, "mm")
        return img

    gps = n.get("gps_distance_m") is not None
    area = n.get("area") if not gps else None
    target = n.get("target_distance_m") is not None    # znamy kierunek: z GPS nadajnika albo z obszaru
    bearing = n.get("bearing_deg") if target else None
    if bearing is not None:
        bearing = round(bearing / 5) * 5 % 360   # co 5° - mniej odświeżeń, wystarczająco dokładnie
    r = H // 2 - 2
    _compass(d, H // 2 - 1, H // 2, r, bearing, ink)

    x = H + round(2 * k)            # prawa kolumna zaczyna się za kwadratem z różą wiatrów
    cw = W - x - 1
    label = "UTRAC." if n.get("lost") else SHORT_TYPES.get(n.get("emergency"), n.get("emergency_label", "SOS"))
    text((x, 0), f"#{n['id']} {label}", 9, cw)
    dist = n.get("target_distance_m") if target else n.get("distance_m")
    text((x, 24 * k), fmt_dist(dist, approx=not gps), 22, cw, "lm")
    if bearing is not None:
        text((x, 43 * k), f"{DIRS[round(bearing / 45) % 8]} {bearing:.0f}°", 12, cw, "lm")
        why = "z GPS" if gps else "z obszaru"
    else:
        t = n.get("rssi_trend_db")
        trend = "..." if t is None else "cieplej ↑" if t >= 2 else "zimniej ↓" if t <= -2 else "bez zmian"
        text((x, 43 * k), trend, 12, cw, "lm")
        why = "brak GPS ratown." if (n.get("gps") or {}).get("fix") and not me else "z sygnału"
    others = sum(1 for o in nodes if not o.get("lost")) - (0 if n.get("lost") else 1)
    more = f" +{others}" if others > 0 else ""
    text((x, H - 1), why + more, 9, cw, "ld")
    return img


# ---------- sterowniki ekranów ----------

class OledScreen:
    """OLED 128x64 na I2C przez luma.oled: każda klatka od razu, bez ograniczeń."""
    size, inverted, min_interval_s = (128, 64), False, 0.0

    def __init__(self, driver: str, address: int) -> None:
        from luma.core.interface.serial import i2c
        from luma.oled import device as oled
        cls = {"ssd1306": oled.ssd1306, "sh1106": oled.sh1106}[driver]
        self.dev = cls(i2c(port=1, address=address), width=128, height=64)

    def show(self, img: Image.Image) -> None:
        self.dev.display(img)


class EpaperScreen:
    """Waveshare 2,9" e-Paper (296x128, SPI). V3/V2: odświeżanie częściowe (~0,5 s, bez mrugania)
    i co FULL_EVERY zmian albo co FULL_MAX_AGE_S pełne odświeżenie (~3 s, mruga, czyści ślady).
    V1: tylko pełne odświeżanie, więc rzadziej."""
    size, inverted = (296, 128), True
    FULL_EVERY = 40
    FULL_MAX_AGE_S = 600.0

    def __init__(self, driver: str) -> None:
        if driver in ("epd2in9_V3", "epd2in9_V2"):     # naklejka "V3" / "V2" z tyłu ekranu
            if driver == "epd2in9_V3":
                from .waveshare_epd import epd2in9_V3 as mod
            else:
                from .waveshare_epd import epd2in9_V2 as mod
            self.partial = True
            self.min_interval_s = 2.0
        else:
            from .waveshare_epd import epd2in9 as mod
            self.partial = False
            self.min_interval_s = 10.0
        self.epd = mod.EPD()
        self.count = 0
        self.last_full = 0.0
        self.busy_warned = False
        self._full_init()
        t0 = time.time()
        self.epd.Clear(0xFF)
        self._settle(t0, FULL_REFRESH_S)

    def _settle(self, t0: float, min_s: float) -> None:
        """Ekran sygnalizuje pracę linią BUSY. Gdy odświeżenie "skończyło się" podejrzanie szybko,
        BUSY nie działa (np. luźny przewód) - wtedy czekamy sami, inaczej kolejne polecenia
        trafiłyby w trakcie odświeżania i na ekranie byłby szum."""
        took = time.time() - t0
        if took < min_s * 0.3:
            if not self.busy_warned:
                print("Ekran: linia BUSY nie odpowiada (sprawdź przewód BUSY -> pin 18). Czekam stały czas.")
                self.busy_warned = True
            time.sleep(min_s - took)

    def _full_init(self) -> None:
        if self.partial:
            self.epd.init()
        else:
            self.epd.init(self.epd.lut_full_update)

    def show(self, img: Image.Image) -> None:
        buf = self.epd.getbuffer(img)
        full = self.count == 0 or self.count >= self.FULL_EVERY or time.time() - self.last_full > self.FULL_MAX_AGE_S
        t0 = time.time()
        if full:
            if self.count:
                self._full_init()
                t0 = time.time()
            if self.partial:
                self.epd.display_Base(buf)   # pełne odświeżenie + obraz bazowy dla kolejnych częściowych
            else:
                self.epd.display(buf)
            self._settle(t0, FULL_REFRESH_S)
            self.count, self.last_full = 1, time.time()
        else:
            if self.partial:
                self.epd.display_Partial(buf)
                self._settle(t0, PARTIAL_REFRESH_S)
            else:
                self.epd.display(buf)
                self._settle(t0, FULL_REFRESH_S)
            self.count += 1


def network_hint(port: int, https: bool) -> str:
    """Dwie linie na ekran: nazwa sieci Wi-Fi, w której jest Raspberry, i adres strony dla telefonu."""
    import subprocess
    from .https import local_ips

    ssid = ""
    for cmd in (["iwgetid", "-r"], ["nmcli", "-t", "-f", "GENERAL.CONNECTION", "device", "show", "wlan0"]):
        try:
            out = subprocess.run(cmd, capture_output=True, text=True, timeout=3).stdout.strip()
        except (OSError, subprocess.SubprocessError):
            continue
        if out:
            ssid = out.split(":", 1)[-1] if out.startswith("GENERAL.") else out
            break
    ips = local_ips()
    ip = next((i for i in ips if i.startswith(("192.168.", "172.", "10."))), ips[0] if ips else "brak sieci")
    url = f"{'https' if https else 'http'}://{ip}:{port}"
    return f"WiFi: {ssid or '?'}\n{url}"


def open_screen(kind: str, address: int):
    if kind in ("ssd1306", "sh1106"):
        return OledScreen(kind, address)
    return EpaperScreen(kind)


class StatusDisplay(threading.Thread):
    """Co sekundę rysuje stan aplikacji; na ekran wysyła tylko, gdy obraz się zmienił."""

    # Odbicie obrazu: niektóre wersje ekranu rysują w lustrzanym odbiciu.
    FLIPS = {
        "none": None,
        "x": Image.Transpose.FLIP_LEFT_RIGHT,
        "y": Image.Transpose.FLIP_TOP_BOTTOM,
        "180": Image.Transpose.ROTATE_180,
    }
    AUTO_FLIP = {"epd2in9_V3": "x"}   # V3 rysuje lustrzanie w poziomie

    def __init__(self, state, kind: str = "epd2in9_V3", address: int = 0x3C, hint="",
                 flip: str = "auto") -> None:
        """hint: tekst albo funkcja zwracająca tekst (np. aktualna sieć Wi-Fi i adres strony)."""
        super().__init__(daemon=True, name="display")
        self.state, self.kind, self.address = state, kind, address
        self.hint_fn = hint if callable(hint) else None
        self.hint = "" if callable(hint) else hint
        self.flip = self.FLIPS[self.AUTO_FLIP.get(kind, "none") if flip == "auto" else flip]

    def run(self) -> None:
        try:
            screen = open_screen(self.kind, self.address)
        except Exception as e:   # brak biblioteki, ekranu albo włączonego I2C/SPI
            print(f"Ekran {self.kind} niedostępny ({e.__class__.__name__}: {e}) - aplikacja działa dalej bez niego.")
            return
        print(f"Ekran {self.kind} działa.")
        last_img, last_t, hint_t = None, 0.0, 0.0
        while True:
            try:
                if callable(self.hint_fn) and time.time() - hint_t > HINT_REFRESH_S:
                    self.hint, hint_t = self.hint_fn(), time.time()
                img = render(self.state.snapshot(), self.hint, screen.size, screen.inverted)
                changed = last_img is None or ImageChops.difference(img, last_img).getbbox() is not None
                if changed and time.time() - last_t >= screen.min_interval_s:
                    screen.show(img.transpose(self.flip) if self.flip is not None else img)
                    last_img, last_t = img, time.time()
            except Exception as e:
                print(f"Ekran {self.kind}: błąd odświeżania ({e})")
                time.sleep(5)
            time.sleep(REFRESH_S)

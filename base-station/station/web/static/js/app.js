// Interfejs stacji: odbiera stan na żywo z /api/stream (Server-Sent Events) i rysuje panel + mapę.
const $ = (id) => document.getElementById(id);

const STATUS = {
  receiving:    { pill: "Odbiera",           title: "Odbiornik odbiera",   },
  idle:         { pill: "Czeka na sygnał",   title: "Odbiornik czeka",     },
  disconnected: { pill: "Brak odbiornika",   title: "Odbiornik niepodłączony" },
};

let lastSnapshot = null;
let selectedNode = null;
const seenFeed = new Set();   // wiadomości już pokazane (żeby podświetlać tylko nowe)

// Kolor typu zgłoszenia (numer = EmergencyType z firmware'u; nazwy w config/nodes.json)
const TYPE_COLORS = { 1: "#ff9f43", 2: "#ff4d4f" };
const typeColor = (t) => TYPE_COLORS[t] || "#b07cff";
const typeBadge = (t, label) => `<span class="type-badge" style="--tc:${typeColor(t)}">${label}</span>`;
const gpsCell = (fix, sat) => fix ? `<span class="gps-ok">✓ ${sat} sat</span>` : `<span class="gps-no">brak (${sat} sat)</span>`;
const fmtDist = (m) => (m == null ? "—" : m < 10 ? `~${m.toFixed(1)} m` : `~${Math.round(m)} m`);

function ago(t, now) {
  if (!t) return "—";
  const s = Math.max(0, Math.round(now - t));
  if (s < 60) return `${s} s temu`;
  if (s < 3600) return `${Math.floor(s / 60)} min temu`;
  return `${Math.floor(s / 3600)} h temu`;
}

function clock(t) {
  return new Date(t * 1000).toLocaleTimeString("pl-PL", { hour12: false });
}

function sparkline(values) {
  if (values.length < 2) return "";
  const min = Math.min(...values) - 2, max = Math.max(...values) + 2;
  const pts = values.map((v, i) =>
    `${(i / (values.length - 1)) * 100},${28 - ((v - min) / (max - min)) * 26 - 1}`).join(" ");
  return `<svg class="spark" viewBox="0 0 100 28" preserveAspectRatio="none"><polyline points="${pts}"/></svg>`;
}

function renderReceiver(rx, now) {
  const st = STATUS[rx.status] || STATUS.disconnected;
  $("status-pill").dataset.status = rx.status;
  $("status-text").textContent = st.pill;
  $("radar").dataset.status = rx.status;
  $("receiver-state").textContent = st.title;
  $("receiver-source").textContent = rx.source;

  let detail;
  if (rx.status === "disconnected") detail = "Podłącz odbiornik LoRa przez USB – łączę ponownie automatycznie.";
  else if (rx.status === "idle") detail = rx.last_rx
    ? `Ostatnia wiadomość ${ago(rx.last_rx, now)} (cisza > ${rx.rx_timeout_s} s)`
    : "Połączony, czeka na pierwszą wiadomość.";
  else detail = `Ostatnia wiadomość ${ago(rx.last_rx, now)}`;
  $("receiver-detail").textContent = detail;

  $("stat-rx").textContent = rx.rx_count;
  $("stat-last").textContent = rx.last_rx ? ago(rx.last_rx, now) : "—";
}

function renderNodes(nodes, now) {
  $("nodes-count").textContent = nodes.length;
  $("stat-nodes").textContent = nodes.filter((n) => !n.lost).length;
  const list = $("node-list");
  if (!nodes.length) {
    list.innerHTML = '<li class="empty">Brak zgłoszeń. Gdy nadajnik wyśle SOS, pojawi się tutaj i na mapie.</li>';
    return;
  }
  list.innerHTML = nodes.map((n) => `
    <li class="node ${n.lost ? "lost" : ""} ${selectedNode === n.id ? "selected" : ""}" data-id="${n.id}"
        style="border-left-color:${n.lost ? "" : typeColor(n.emergency)}">
      <div class="node-top">
        <span class="node-name">${n.name}</span>
        ${typeBadge(n.emergency, n.lost ? "Utracony sygnał" : n.emergency_label)}
      </div>
      <div class="node-meta">
        <div>RSSI<b>${n.rssi} dBm</b></div>
        <div>Odległość<b>${fmtDist(n.distance_m)}</b></div>
        <div>Ostatnio<b>${ago(n.last_seen, now)}</b></div>
      </div>
      <div class="node-meta">
        <div>SNR<b>${n.snr} dB</b></div>
        <div>Odebrano<b>${n.rx_count}</b></div>
        <div>Zgubiono<b class="${n.missed ? "bad" : ""}">${n.missed} (${n.loss_pct}%)</b></div>
      </div>
      <div class="node-gps">${n.gps && n.gps.fix
        ? `GPS: <b>${n.gps.lat.toFixed(6)}, ${n.gps.lon.toFixed(6)}</b> · ${n.gps.sat} sat` +
          (n.gps_distance_m != null ? ` · ${fmtDist(n.gps_distance_m).replace("~", "")} od Ciebie` : "")
        : n.area
        ? `GPS: brak pozycji – <b>obszar ±${Math.round(n.area.radius_m)} m</b> z pomiarów w ${n.area.spots} miejscach` +
          (n.target_distance_m != null ? ` · ~${fmtDist(n.target_distance_m).replace("~", "")} od Ciebie` : "")
        : `GPS: brak pozycji${n.gps ? ` (${n.gps.sat} sat)` : ""} – odległość szacowana z RSSI`}</div>
      ${sparkline(n.rssi_history)}
    </li>`).join("");
}

function renderFeed(feed, types, recording) {
  $("type-legend").innerHTML = Object.entries(types).map(([t, label]) => typeBadge(Number(t), label)).join("");
  $("recording").textContent = recording ? `Zapis: data/receptions/${recording}` : "Zapis: —";
  if (!feed.length) return;
  const firstRender = seenFeed.size === 0;
  $("feed-body").innerHTML = feed.map((m) => {
    const key = `${m.node}:${m.seq}:${m.t}`;
    const fresh = !firstRender && !seenFeed.has(key);
    seenFeed.add(key);
    let note = "";
    if (m.gap) note = `zgubiono ${m.gap}`;
    else if (m.restarted) note = "restart nadajnika";
    return `<tr class="${fresh ? "new" : ""}">
      <td class="muted">${clock(m.t)}</td>
      <td>${m.name}</td>
      <td>${typeBadge(m.type, m.label)}</td>
      <td>#${m.seq}</td>
      <td>${m.rssi.toFixed(1)} dBm</td>
      <td>${m.snr.toFixed(1)} dB</td>
      <td>${gpsCell(m.fix && m.lat != null, m.sat || 0)}</td>
      <td>${fmtDist(m.distance_m)}</td>
      <td class="note">${note}</td>
    </tr>`;
  }).join("");
  if (seenFeed.size > 1000) seenFeed.clear();
}

function renderLog(events) {
  $("log").innerHTML = events.map((e) =>
    `<li><time>${clock(e.t)}</time><span class="${e.level}">${e.text}</span></li>`).join("");
}

// ---------- pozycja stacji, GPS, zasięg ----------

let gpsWatch = null, lastGpsSent = 0, draggingRange = false;

function fmtRange(m) { return m >= 1000 ? `${(m / 1000).toFixed(1)} km` : `${Math.round(m)} m`; }

function renderStation(st) {
  const pos = st.position;
  if (!draggingRange) {
    $("range").value = st.lora_range_m;
    $("range-val").textContent = fmtRange(st.lora_range_m);
  }
  if (!pos) { $("station-pos").textContent = "nie ustawiono"; return; }
  $("station-pos").textContent =
    `${pos.lat.toFixed(5)}, ${pos.lon.toFixed(5)}${pos.accuracy_m ? ` (±${Math.round(pos.accuracy_m)} m)` : ""}` +
    (pos.device ? ` · ${pos.device}` : "");
  if (StationMap.setStation(pos, st.lora_range_m)) StationMap.centerStation();   // pierwszy raz: przybliż
}

function postJSON(url, body) {
  return fetch(url, { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(body) })
    .then((r) => r.json());
}

// Każda karta przeglądarki ma swój identyfikator - serwer wybiera najdokładniejsze urządzenie
// (np. telefon z GPS zamiast laptopa z pozycją z Wi-Fi).
const CLIENT_ID = sessionStorage.getItem("clientId") || Math.random().toString(36).slice(2, 10);
sessionStorage.setItem("clientId", CLIENT_ID);
const DEVICE = /Android|iPhone|iPad|Mobi/i.test(navigator.userAgent) ? "telefon" : "komputer";

function sendPosition(lat, lon, accuracy_m, source) {
  return postJSON("/api/station/position", {
    lat, lon, accuracy_m, source, client: CLIENT_ID, device: DEVICE,
    client_t: Date.now() / 1000,     // czas urządzenia - Raspberry bez internetu nie zna godziny
  });
}

function hint(text) { $("station-hint").textContent = text || ""; }

// GPS startuje sam po otwarciu strony i działa cały czas.
// Gdy lokalizacja jest niedostępna, próbujemy ponownie co 10 s
// (na mapie zostaje ostatnia zapisana pozycja).
function startGps() {
  if (!("geolocation" in navigator)) { hint("Ta przeglądarka nie udostępnia lokalizacji."); return; }
  if (!window.isSecureContext) {
    hint(`GPS działa tylko na stronie https:// – otwórz https://${location.hostname}:8443 ` +
         "(serwer uruchomiony z --https).");
    return;
  }
  hint("Ustalam pozycję z GPS…");
  gpsWatch = navigator.geolocation.watchPosition(
    (p) => {
      const acc = Math.round(p.coords.accuracy);
      const now = Date.now();
      if (now - lastGpsSent < 3000) return;          // max co 3 s
      lastGpsSent = now;
      sendPosition(p.coords.latitude, p.coords.longitude, p.coords.accuracy, "gps").then((r) => {
        hint(r.accepted === false
          ? `Twój GPS: ±${acc} m · używam dokładniejszej pozycji z: ${r.device} (±${Math.round(r.accuracy_m || 0)} m)`
          : `GPS aktywny (${DEVICE}) · dokładność ±${acc} m`);
      }).catch(() => {});
    },
    (err) => {
      const why = { 1: "brak zgody na lokalizację (zezwól w pasku adresu)", 2: "pozycja niedostępna (bez internetu Windows często jej nie zna)", 3: "przekroczony czas" }[err.code] || err.message;
      navigator.geolocation.clearWatch(gpsWatch);
      gpsWatch = null;
      hint(`GPS: ${why}. Ponawiam za 10 s…`);
      setTimeout(startGps, 10000);
    },
    { enableHighAccuracy: true, maximumAge: 5000, timeout: 20000 },
  );
}

// ---------- ekran nie gaśnie (telefon z wygaszonym ekranem przestaje podawać GPS) ----------

let wakeLock = null;
async function keepScreenOn() {
  if (!("wakeLock" in navigator) || document.visibilityState !== "visible" || wakeLock) return;
  try {
    wakeLock = await navigator.wakeLock.request("screen");
    wakeLock.addEventListener("release", () => { wakeLock = null; });
  } catch (e) { /* np. tryb oszczędzania baterii - nic nie robimy */ }
}
document.addEventListener("visibilitychange", keepScreenOn);
document.addEventListener("click", keepScreenOn);   // część przeglądarek wymaga dotknięcia ekranu
keepScreenOn();

// ---------- kompas telefonu (do strzałki kierunku) ----------

let heading = null;   // w stopniach od północy, null = brak kompasu
function onOrientation(e) {
  let h = null;
  if (typeof e.webkitCompassHeading === "number") h = e.webkitCompassHeading;           // iPhone
  else if (e.absolute && typeof e.alpha === "number") h = 360 - e.alpha;                 // Android
  if (h == null) return;
  const screenAngle = (screen.orientation && screen.orientation.angle) || 0;
  heading = (h + screenAngle + 360) % 360;
  if (lastSnapshot) renderNear(lastSnapshot);
}
if ("ondeviceorientationabsolute" in window) window.addEventListener("deviceorientationabsolute", onOrientation);
else window.addEventListener("deviceorientation", onOrientation);
function enableCompass() {   // iPhone pyta o zgodę dopiero po dotknięciu
  if (typeof DeviceOrientationEvent !== "undefined" && typeof DeviceOrientationEvent.requestPermission === "function") {
    DeviceOrientationEvent.requestPermission().catch(() => {});
  }
}

// ---------- panel "Jak blisko jesteś" ----------

const DIRS = ["N", "NE", "E", "SE", "S", "SW", "W", "NW"];
const DIR_NAMES = { N: "północ", NE: "północny wschód", E: "wschód", SE: "południowy wschód",
                    S: "południe", SW: "południowy zachód", W: "zachód", NW: "północny zachód" };
const dirOf = (deg) => DIRS[Math.round(deg / 45) % 8];

// Panel trzyma się jednego nadajnika (kliknięty na liście albo pierwszy aktywny),
// żeby nie przeskakiwał przy każdej wiadomości od innego nadajnika.
let nearId = null;
function nearTarget(nodes) {
  if (!nodes.length) return null;
  const byId = (id) => nodes.find((n) => n.id === id);
  const keep = byId(selectedNode) || (byId(nearId) && !byId(nearId).lost ? byId(nearId) : null);
  const n = keep || nodes.find((x) => !x.lost) || nodes[0];
  nearId = n.id;
  return n;
}

function renderNear(s) {
  const box = $("near");
  const n = nearTarget(s.nodes);
  if (!n) { box.hidden = true; return; }
  box.hidden = false;
  box.classList.toggle("lost", n.lost);
  const me = s.station.position;
  const fresh = me && s.station.position_age_s != null && s.station.position_age_s < 30;
  const gps = n.gps_distance_m != null;
  const area = !gps && n.area && n.target_distance_m != null;
  const dist = gps || area ? n.target_distance_m : n.distance_m;

  $("near-name").innerHTML = `${n.name} ${typeBadge(n.emergency, n.lost ? "Utracony sygnał" : n.emergency_label)}`;
  $("near-dist").textContent = dist == null ? "—" : gps ? fmtDist(dist).replace("~", "") : fmtDist(dist);

  let how, arrow = false, rot = 0;
  if (gps || area) {
    const d = dirOf(n.bearing_deg);
    how = `kierunek: <b>${DIR_NAMES[d]}</b> (${n.bearing_deg}°) · ` + (gps ? "z GPS nadajnika"
      : `środek obszaru ±${Math.round(n.area.radius_m)} m (pomiary z ${n.area.spots} miejsc)` +
        (n.area.straight ? " · <b>skręć w bok</b>, żeby wykluczyć lustrzany obszar" : ""));
    arrow = true;
    rot = heading == null ? n.bearing_deg : n.bearing_deg - heading;
  } else {
    const t = n.rssi_trend_db;
    const trend = t == null ? "zbieram pomiary…"
      : t >= 2 ? `<b class="warm">sygnał rośnie – cieplej</b> (+${t} dB)`
      : t <= -2 ? `<b class="cold">sygnał słabnie – zimniej</b> (${t} dB)`
      : "sygnał bez zmian";
    const p = n.area_progress;
    const walk = p && (p.spots < p.need_spots || p.span_m < p.need_span_m)
      ? ` · <b>przejdź kilkadziesiąt metrów</b> (najlepiej ze skrętem), żeby wyznaczyć obszar` +
        ` (${p.spots}/${p.need_spots} miejsc, ${p.span_m}/${p.need_span_m} m)`
      : "";
    how = `odległość szacowana z siły sygnału (±50%) · ${trend}${walk}`;
  }
  $("near-how").innerHTML = how;
  const arr = $("near-arrow");
  arr.hidden = !arrow;
  arr.style.transform = `rotate(${rot}deg)`;
  arr.title = heading == null ? "strzałka względem północy (góra = północ)" : "strzałka względem kierunku telefonu";
  $("near-me").textContent = !me ? "Brak Twojej pozycji – włącz GPS"
    : `Twój GPS: ±${Math.round(me.accuracy_m || 0)} m (${me.device || "?"})${fresh ? "" : " · nieaktualny!"}` +
      (arrow ? (heading == null ? " · góra = północ" : " · kompas włączony") : "");
}

$("btn-center").addEventListener("click", () => {
  if (!StationMap.centerStation()) hint("Czekam na pozycję z GPS.");
});

startGps();

$("range").addEventListener("input", (e) => {
  draggingRange = true;
  $("range-val").textContent = fmtRange(Number(e.target.value));
  if (lastSnapshot && lastSnapshot.station.position)
    StationMap.setStation(lastSnapshot.station.position, Number(e.target.value));
});
$("range").addEventListener("change", (e) => {
  postJSON("/api/station/range", { range_m: Number(e.target.value) }).finally(() => { draggingRange = false; });
});

// ---------- render ----------

function render(s) {
  lastSnapshot = s;
  renderStation(s.station);
  renderNear(s);
  StationMap.setTrack(s.station.track || []);
  renderReceiver(s.receiver, s.now);
  renderNodes(s.nodes, s.now);
  renderFeed(s.feed, s.emergency_types, s.recording);
  renderLog(s.events);
  StationMap.updateNodes(s.nodes);
  StationMap.setRegistry(s.registry, new Set(s.nodes.map((n) => n.id)));
}

function connect() {
  const es = new EventSource("/api/stream");
  es.addEventListener("snapshot", (e) => { $("conn-banner").hidden = true; render(JSON.parse(e.data)); });
  es.addEventListener("reception", () => {
    const r = $("radar");
    r.classList.remove("flash"); void r.offsetWidth; r.classList.add("flash");
    fetch("/api/state").then((res) => res.json()).then(render).catch(() => {});   // pokaż od razu, bez czekania na snapshot
  });
  es.addEventListener("event", () => fetch("/api/state").then((r) => r.json()).then(render).catch(() => {}));
  es.addEventListener("station", () => fetch("/api/state").then((r) => r.json()).then(render).catch(() => {}));
  es.onerror = () => { $("conn-banner").hidden = false; };   // EventSource sam łączy się ponownie
}

$("node-list").addEventListener("click", (e) => {
  const li = e.target.closest(".node");
  if (!li) return;
  selectedNode = Number(li.dataset.id);
  StationMap.focus(selectedNode);
  if (lastSnapshot) { renderNodes(lastSnapshot.nodes, lastSnapshot.now); renderNear(lastSnapshot); }
});

$("near").addEventListener("click", () => {
  enableCompass();
  const n = lastSnapshot && nearTarget(lastSnapshot.nodes);
  if (n) StationMap.focus(n.id);
});

StationMap.init();
connect();

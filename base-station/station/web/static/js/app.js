// Interfejs stacji: odbiera stan na żywo z /api/stream (Server-Sent Events) i rysuje panel + mapę.
const $ = (id) => document.getElementById(id);

const STATUS = {
  receiving:    { pill: "Odbiera",           title: "Odbiornik odbiera",   },
  idle:         { pill: "Czeka na sygnał",   title: "Odbiornik czeka",     },
  disconnected: { pill: "Brak odbiornika",   title: "Odbiornik niepodłączony" },
};

let lastSnapshot = null;
let selectedNode = null;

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
    <li class="node ${n.lost ? "lost" : ""} ${selectedNode === n.id ? "selected" : ""}" data-id="${n.id}">
      <div class="node-top">
        <span class="node-name">${n.name}</span>
        <span class="node-type">${n.lost ? "Utracony sygnał" : n.emergency_label}</span>
      </div>
      <div class="node-meta">
        <div>RSSI<b>${n.rssi} dBm</b></div>
        <div>Odległość<b>${n.distance_m != null ? "~" + Math.round(n.distance_m) + " m" : "—"}</b></div>
        <div>Ostatnio<b>${ago(n.last_seen, now)}</b></div>
      </div>
      ${sparkline(n.rssi_history)}
    </li>`).join("");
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
    `${pos.lat.toFixed(5)}, ${pos.lon.toFixed(5)}${pos.accuracy_m ? ` (±${Math.round(pos.accuracy_m)} m)` : ""}`;
  if (StationMap.setStation(pos, st.lora_range_m)) StationMap.centerStation();   // pierwszy raz: przybliż
}

function postJSON(url, body) {
  return fetch(url, { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(body) })
    .then((r) => r.json());
}

function sendPosition(lat, lon, accuracy_m, source) {
  return postJSON("/api/station/position", { lat, lon, accuracy_m, source });
}

function hint(text) { $("station-hint").textContent = text || ""; }

function toggleGps() {
  if (gpsWatch !== null) {
    navigator.geolocation.clearWatch(gpsWatch);
    gpsWatch = null;
    $("btn-gps").classList.remove("active");
    $("btn-gps").textContent = "Użyj GPS";
    hint("");
    return;
  }
  if (!("geolocation" in navigator)) { hint("Ta przeglądarka nie udostępnia lokalizacji. Wskaż pozycję na mapie."); return; }
  if (!window.isSecureContext) {
    hint("Lokalizacja działa tylko pod adresem http://localhost:8000 (na tym samym komputerze). Wskaż pozycję na mapie.");
    return;
  }
  hint("Ustalam pozycję…");
  $("btn-gps").classList.add("active");
  $("btn-gps").textContent = "Śledzę GPS";
  gpsWatch = navigator.geolocation.watchPosition(
    (p) => {
      hint(`GPS aktywny · dokładność ±${Math.round(p.coords.accuracy)} m`);
      const now = Date.now();
      if (now - lastGpsSent < 3000) return;          // max co 3 s
      lastGpsSent = now;
      sendPosition(p.coords.latitude, p.coords.longitude, p.coords.accuracy, "gps");
    },
    (err) => {
      const why = { 1: "brak zgody na lokalizację", 2: "pozycja niedostępna (bez internetu Windows często jej nie zna)", 3: "przekroczony czas" }[err.code] || err.message;
      hint(`GPS: ${why}. Możesz wskazać pozycję na mapie.`);
      toggleGps();
      hint(`GPS: ${why}. Możesz wskazać pozycję na mapie.`);
    },
    { enableHighAccuracy: true, maximumAge: 5000, timeout: 20000 },
  );
}

$("btn-gps").addEventListener("click", toggleGps);
$("btn-pick").addEventListener("click", () => {
  if (gpsWatch !== null) toggleGps();
  StationMap.startPick((ll) => sendPosition(ll.lat, ll.lng, null, "manual").then(() => hint("")));
});
$("btn-center").addEventListener("click", () => {
  if (!StationMap.centerStation()) hint("Najpierw ustaw pozycję stacji.");
});
document.addEventListener("keydown", (e) => { if (e.key === "Escape") StationMap.cancelPick(); });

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
  renderReceiver(s.receiver, s.now);
  renderNodes(s.nodes, s.now);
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
  });
  es.addEventListener("event", () => fetch("/api/state").then((r) => r.json()).then(render));
  es.addEventListener("station", () => fetch("/api/state").then((r) => r.json()).then(render));
  es.onerror = () => { $("conn-banner").hidden = false; };   // EventSource sam łączy się ponownie
}

$("node-list").addEventListener("click", (e) => {
  const li = e.target.closest(".node");
  if (!li) return;
  selectedNode = Number(li.dataset.id);
  StationMap.focus(selectedNode);
  if (lastSnapshot) renderNodes(lastSnapshot.nodes, lastSnapshot.now);
});

StationMap.init();
connect();

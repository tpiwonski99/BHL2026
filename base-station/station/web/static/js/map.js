// Mapa: kontur Polski z województwami (offline, z lokalnego GeoJSON) + szczegółowa mapa ulic
// w obszarze zasięgu stacji (kafelki OSM przez lokalną pamięć podręczną /tiles).
// Publiczne API: init, setRegistry, updateNodes, setStation, setTrack, centerStation, focus
const StationMap = (() => {
  const STREET_MIN_ZOOM = 11;
  let map;
  const markers = new Map();          // node id -> L.marker
  const circles = new Map();          // node id -> L.circle (obszar niepewności)
  const lines = new Map();            // node id -> linia stacja -> nadajnik (gdy pozycja z GPS)
  const registryMarkers = new Map();

  let stationMarker = null, accuracyCircle = null, rangeCircle = null, streetLayer = null, trackLine = null;
  let streetBoundsKey = "";

  function init() {
    map = L.map("map", {
      zoomControl: true,
      attributionControl: true,
      zoomSnap: 0.25,
      minZoom: 5.5,
      maxZoom: 19,
    }).setView([52.0, 19.4], 6.25);
    map.attributionControl.setPrefix(false);

    // Kontur kraju pod kafelkami ulic (pane niżej niż tilePane=200)
    map.createPane("country").style.zIndex = 150;

    fetch("/static/data/poland-voivodeships.geojson")
      .then((r) => r.json())
      .then((geo) => {
        const layer = L.geoJSON(geo, {
          pane: "country",
          style: { color: "#2c3d4f", weight: 1.2, fillColor: "#16212c", fillOpacity: 1 },
        }).addTo(map);
        const b = layer.getBounds();
        map.setMaxBounds(b.pad(0.6));
        if (rangeCircle) map.fitBounds(rangeCircle.getBounds(), { padding: [30, 30] });
        else map.fitBounds(b, { padding: [24, 24] });
        // etykiety województw w środku prostokąta otaczającego
        layer.eachLayer((l) => {
          L.tooltip({ permanent: true, direction: "center", className: "voiv-label" })
            .setLatLng(l.getBounds().getCenter())
            .setContent(l.feature.properties.nazwa)
            .addTo(map);
        });
      });

    // Przy dużym przybliżeniu chowamy etykiety województw (zasłaniałyby ulice)
    map.on("zoomend", () => {
      document.getElementById("map").classList.toggle("zoomed-in", map.getZoom() >= 10);
    });
  }

  function icon(kind) {
    return L.divIcon({
      className: "",
      html: `<div class="marker ${kind}"><span class="ring"></span><span class="core"></span></div>`,
      iconSize: [18, 18],
      iconAnchor: [9, 9],
    });
  }

  // ---------- stacja, zasięg LoRa i mapa ulic ----------

  function setStation(pos, rangeM) {
    if (!pos) return false;
    const first = !stationMarker;
    const ll = [pos.lat, pos.lon];
    const popup = `<b>Ratownik z odbiornikiem</b><br>${pos.lat.toFixed(5)}, ${pos.lon.toFixed(5)}<br>` +
      `<span class="muted">${pos.source === "gps" ? `GPS (${pos.device || "przeglądarka"})` : "ostatnia zapisana"}` +
      `${pos.accuracy_m ? ` · ±${Math.round(pos.accuracy_m)} m` : ""}</span>`;

    if (first) {
      stationMarker = L.marker(ll, { icon: icon("station"), zIndexOffset: 2000 }).bindPopup(popup).addTo(map);
      rangeCircle = L.circle(ll, {
        radius: rangeM, color: "#3aa0ff", weight: 1.5, dashArray: "6 6", fillColor: "#3aa0ff", fillOpacity: 0.04,
        interactive: false,
      }).addTo(map);
      accuracyCircle = L.circle(ll, {
        radius: pos.accuracy_m || 0, color: "#3aa0ff", weight: 0, fillOpacity: 0.15, interactive: false,
      }).addTo(map);
    } else {
      stationMarker.setLatLng(ll).getPopup().setContent(popup);
      rangeCircle.setLatLng(ll).setRadius(rangeM);
      accuracyCircle.setLatLng(ll).setRadius(pos.accuracy_m || 0);
    }
    updateStreetLayer();
    return first;
  }

  // Kafelki ulic tylko w prostokącie obejmującym zasięg (+10%) – reszta kraju zostaje stylizowana.
  function updateStreetLayer() {
    const bounds = rangeCircle.getBounds().pad(0.1);
    const key = bounds.toBBoxString();
    if (key === streetBoundsKey) return;
    streetBoundsKey = key;
    if (streetLayer) streetLayer.remove();
    streetLayer = L.tileLayer("/tiles/{z}/{x}/{y}.png", {
      bounds,
      minZoom: STREET_MIN_ZOOM,
      maxZoom: 19,
      className: "street-tiles",
      attribution: '&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a>',
    }).addTo(map);
  }

  // Ślad ratownika: którędy szedł z odbiornikiem (pomiary RSSI z tych miejsc są w CSV).
  function setTrack(points) {
    if (points.length < 2) { if (trackLine) { trackLine.remove(); trackLine = null; } return; }
    if (!trackLine) {
      trackLine = L.polyline(points, { color: "#3aa0ff", weight: 3, opacity: 0.55, interactive: false }).addTo(map);
    } else {
      trackLine.setLatLngs(points);
    }
  }

  function centerStation() {
    if (!rangeCircle) return false;
    map.flyToBounds(rangeCircle.getBounds(), { padding: [30, 30], duration: 0.9 });
    return true;
  }

  // ---------- nadajniki ----------

  // Zarejestrowane nadajniki, od których jeszcze nic nie przyszło (szare kropki).
  function setRegistry(registry, activeIds) {
    for (const n of registry) {
      const active = activeIds.has(n.node_id);
      if (active && registryMarkers.has(n.node_id)) {
        registryMarkers.get(n.node_id).remove();
        registryMarkers.delete(n.node_id);
      } else if (!active && !registryMarkers.has(n.node_id)) {
        const m = L.marker([n.lat, n.lon], { icon: icon("idle") })
          .bindPopup(`<b>${n.name}</b><br><span class="muted">Zarejestrowany, brak zgłoszeń</span>`)
          .addTo(map);
        registryMarkers.set(n.node_id, m);
      }
    }
  }

  // Punkt na okręgu o promieniu r (metry) na północ od środka - tam stawiamy znacznik nadajnika,
  // gdy znamy tylko odległość od stacji (kierunek nieznany).
  function northOf(lat, lon, r) { return [lat + r / 111320, lon]; }

  function updateNodes(nodes) {
    for (const n of nodes) {
      if (!n.estimate) continue;   // nieznany nadajnik i brak pozycji stacji
      const e = n.estimate;
      const ring = e.method === "ring";
      const center = [e.lat, e.lon];
      const pos = ring ? northOf(e.lat, e.lon, e.radius_m) : center;
      const kind = n.lost ? "lost" : "sos";
      const color = n.lost ? "#f5a524" : "#ff4d4f";
      const gps = e.method === "gps";
      const where = gps
        ? `<b style="color:#7ee0a5">Pozycja z GPS nadajnika</b> (${n.gps ? n.gps.sat : "?"} sat, sprzed ${Math.round(e.age_s || 0)} s)` +
          (n.gps_distance_m != null ? `<br>${n.gps_distance_m} m od stacji wg GPS` : "") +
          (n.distance_m != null ? ` · ~${n.distance_m} m wg RSSI` : "")
        : ring
        ? `ok. ${e.radius_m} m od stacji – gdzieś na czerwonym okręgu (kierunek jeszcze nieznany)`
        : e.method === "registry" ? "pozycja startowa z rejestru" : e.method;
      const popup =
        `<b>${n.name}</b><br>${n.emergency_label} · wiadomość #${n.last_seq}<br>` +
        `RSSI ${n.rssi} dBm · SNR ${n.snr} dB<br>` +
        `<span class="muted">${where}</span>`;
      const style = ring
        ? { color, weight: 2, fillOpacity: 0.03, dashArray: "6 5", interactive: false }
        : gps
        ? { color: "#7ee0a5", weight: 2, fillOpacity: 0.2, dashArray: null, interactive: false }
        : { color, weight: 1, fillOpacity: 0.08, dashArray: "4 4", interactive: false };

      if (!markers.has(n.id)) {
        markers.set(n.id, L.marker(pos, { icon: icon(kind), zIndexOffset: 1000 }).bindPopup(popup).addTo(map));
        circles.set(n.id, L.circle(center, { radius: e.radius_m, ...style }).addTo(map));
      } else {
        const m = markers.get(n.id);
        m.setLatLng(pos).setIcon(icon(kind));
        m.getPopup().setContent(popup);
        circles.get(n.id).setLatLng(center).setRadius(e.radius_m).setStyle(style);
      }

      // Z GPS znamy kierunek: kreska od stacji do nadajnika
      const showLine = gps && stationMarker;
      if (showLine) {
        const pts = [stationMarker.getLatLng(), center];
        if (!lines.has(n.id)) {
          lines.set(n.id, L.polyline(pts, { color: "#7ee0a5", weight: 2, opacity: 0.8, dashArray: "2 6", interactive: false }).addTo(map));
        } else {
          lines.get(n.id).setLatLngs(pts);
        }
      } else if (lines.has(n.id)) {
        lines.get(n.id).remove();
        lines.delete(n.id);
      }
    }
  }

  function focus(id) {
    const m = markers.get(id), c = circles.get(id);
    if (!m) return;
    if (c) map.flyToBounds(c.getBounds().extend(m.getLatLng()), { padding: [60, 60], maxZoom: 19, duration: 0.8 });
    else map.flyTo(m.getLatLng(), Math.max(map.getZoom(), 15), { duration: 0.8 });
    m.openPopup();
  }

  return { init, setRegistry, updateNodes, setStation, setTrack, centerStation, focus };
})();

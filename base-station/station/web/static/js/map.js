// Mapa: kontur Polski z województwami (offline, z lokalnego GeoJSON) + szczegółowa mapa ulic
// w obszarze zasięgu stacji (kafelki OSM przez lokalną pamięć podręczną /tiles).
// Publiczne API: init, setRegistry, updateNodes, setStation, centerStation, startPick, cancelPick, focus
const StationMap = (() => {
  const STREET_MIN_ZOOM = 11;
  let map;
  const markers = new Map();          // node id -> L.marker
  const circles = new Map();          // node id -> L.circle (obszar niepewności)
  const registryMarkers = new Map();

  let stationMarker = null, accuracyCircle = null, rangeCircle = null, streetLayer = null;
  let streetBoundsKey = "";
  let pickCallback = null;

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
    map.on("click", (e) => {
      if (!pickCallback) return;
      const cb = pickCallback;
      cancelPick();
      cb(e.latlng);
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
    const popup = `<b>Stacja bazowa</b><br>${pos.lat.toFixed(5)}, ${pos.lon.toFixed(5)}<br>` +
      `<span class="muted">${pos.source === "gps" ? "GPS" : "wskazana na mapie"}` +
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

  function centerStation() {
    if (!rangeCircle) return false;
    map.flyToBounds(rangeCircle.getBounds(), { padding: [30, 30], duration: 0.9 });
    return true;
  }

  function startPick(cb) {
    pickCallback = cb;
    document.getElementById("map").classList.add("picking");
    document.getElementById("pick-hint").hidden = false;
  }

  function cancelPick() {
    pickCallback = null;
    document.getElementById("map").classList.remove("picking");
    document.getElementById("pick-hint").hidden = true;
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

  function updateNodes(nodes) {
    for (const n of nodes) {
      if (!n.estimate) continue;   // nieznany nadajnik – brak pozycji startowej
      const pos = [n.estimate.lat, n.estimate.lon];
      const kind = n.lost ? "lost" : "sos";
      const popup =
        `<b>${n.name}</b><br>${n.emergency_label}<br>` +
        `RSSI ${n.rssi} dBm · SNR ${n.snr} dB<br>` +
        `<span class="muted">Pozycja: ${n.estimate.method === "registry" ? "startowa z rejestru" : n.estimate.method}</span>`;

      if (!markers.has(n.id)) {
        markers.set(n.id, L.marker(pos, { icon: icon(kind), zIndexOffset: 1000 }).bindPopup(popup).addTo(map));
        circles.set(n.id, L.circle(pos, {
          radius: n.estimate.radius_m, color: "#ff4d4f", weight: 1, fillOpacity: 0.08, dashArray: "4 4",
          interactive: false,
        }).addTo(map));
      } else {
        const m = markers.get(n.id);
        m.setLatLng(pos).setIcon(icon(kind));
        m.getPopup().setContent(popup);
        circles.get(n.id).setLatLng(pos).setRadius(n.estimate.radius_m)
          .setStyle({ color: n.lost ? "#f5a524" : "#ff4d4f" });
      }
    }
  }

  function focus(id) {
    const m = markers.get(id);
    if (!m) return;
    map.flyTo(m.getLatLng(), Math.max(map.getZoom(), 15), { duration: 0.8 });
    m.openPopup();
  }

  return { init, setRegistry, updateNodes, setStation, centerStation, startPick, cancelPick, focus };
})();

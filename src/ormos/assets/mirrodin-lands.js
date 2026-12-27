import { showEntry, showIndex, showInfo, showSecret } from "./mirrodin-reports.js";

const map = document.getElementById("lands");
const world = document.getElementById("world");
const landscapes = JSON.parse(map.dataset.lands);
const $ = selector => map.querySelector(selector);
const frame = $(".map-window");
const strip = $(".map-strip");
const modal = $("dialog");
const range = $(".track input");
const thumb = $(".track-viewport");
const left = $(".go-left");
const right = $(".go-right");
const visibility = $(".map-visibility");
const reduced = matchMedia("(prefers-reduced-motion: reduce)");
const saved = new Map();
const homeTitle = document.title;
let land, opener;
let pins = [];
let faction = "";
let hidden = false;

// Use fractions of the available travel so resizing keeps the same view.
const clamp = v => Math.max(0, Math.min(v, 1));
const travel = () => Math.max(1, strip.offsetWidth - frame.clientWidth);
const centered = x => (x * strip.offsetWidth / 100 - frame.clientWidth / 2) / travel();
let pan = .5, target = .5, y = 0, targetY = 0;
let edge = 0, drift = 0, drag, last, animation;

function paint() {
  strip.style.transform = `translate3d(${-pan * travel()}px, ${y}px, 0)`;
  const ratio = Math.min(1, frame.clientWidth / strip.offsetWidth);
  thumb.style.width = ratio * 100 + "%";
  thumb.style.left = (1 - ratio) * pan * 100 + "%";
  range.value = Math.round(pan * range.max);
  left.disabled = pan < .001;
  right.disabled = pan > .999;
}

function animate(now) {
  const dt = Math.max(0, Math.min(50, now - last));
  last = now;
  // Follow the pointer gently in the middle and keep panning near each edge.
  target = clamp(target + edge * dt * .00024);
  const lag = Math.pow(.95, dt / 15);
  pan = target + (pan - target) * lag;
  y = targetY + (y - targetY) * lag;
  if (Math.abs(target - pan) < .0001) pan = target;
  if (Math.abs(targetY - y) < .03) y = targetY;
  paint();
  const moving = pan !== target || y !== targetY || (edge && target > 0 && target < 1);
  animation = moving ? requestAnimationFrame(animate) : null;
}

function move(to, immediate = false) {
  target = clamp(to);
  if (immediate || reduced.matches) {
    cancelAnimationFrame(animation);
    animation = null;
    edge = drift = 0;
    pan = target;
    y = targetY;
    paint();
  } else if (!animation) {
    last = performance.now();
    animation = requestAnimationFrame(animate);
  }
}

function stop() {
  if (land) move(pan, true);
}

function step(direction) {
  edge = 0;
  move(target + direction * frame.clientWidth * .65 / travel());
}

frame.addEventListener("pointerdown", event => {
  if (event.button !== 0 || !event.isPrimary) return;
  stop();
  drag = { start: event.clientX, pan, id: event.pointerId };
});

frame.addEventListener("pointermove", event => {
  if (drag) {
    if (event.pointerId !== drag.id) return;
    const dx = event.clientX - drag.start;
    if (!frame.hasPointerCapture(drag.id) && Math.abs(dx) > 5) {
      frame.setPointerCapture(drag.id);
      frame.classList.add("dragging");
    }
    if (frame.hasPointerCapture(drag.id)) move(drag.pan - dx / travel(), true);
    return;
  }
  if (event.pointerType !== "mouse" || reduced.matches || modal.open || event.target.closest("button")) return;
  const box = frame.getBoundingClientRect();
  const x = (event.clientX - box.left) / box.width;
  targetY = (.5 - (event.clientY - box.top) / box.height) * box.height * .052;
  edge = x < .09 ? (x - .09) / .09 : x > .91 ? (x - .91) / .09 : 0;
  const offset = (x - .5) * .02;
  move(target + offset - drift);
  drift = offset;
});

function release(event) {
  if (event.pointerId !== drag?.id) return;
  frame.classList.remove("dragging");
  drag = null;
}

window.addEventListener("pointerup", release);
window.addEventListener("pointercancel", release);
frame.addEventListener("pointerleave", () => {
  if (drag) return;
  edge = drift = targetY = 0;
  move(pan);
});
frame.addEventListener("wheel", event => {
  const delta = event.shiftKey ? event.deltaY : event.deltaX;
  if (event.ctrlKey || !delta || (!event.shiftKey && Math.abs(event.deltaY) > Math.abs(delta))) return;
  event.preventDefault();
  move(pan + delta / travel(), true);
}, { passive: false });
range.addEventListener("input", () => move(range.valueAsNumber / range.max, true));
left.addEventListener("click", () => step(-1));
right.addEventListener("click", () => step(1));
reduced.addEventListener("change", () => {
  targetY = 0;
  stop();
});
new ResizeObserver(() => { if (land) paint(); }).observe(frame);

function entries(marker) {
  return marker.entries.filter(entry => !faction || !entry.faction || entry.faction === faction);
}

function showMarkers() {
  for (const { marker, button } of pins) {
    const rows = entries(marker);
    button.hidden = hidden || !rows.length;
    button.firstChild.textContent = rows.map(entry => entry.title).join(" · ");
  }
  visibility.textContent = hidden ? "Show markers" : "Hide markers";
  visibility.toggleAttribute("data-hidden", hidden);
}

// A phone can fit entirely between two markers.
function ensureMarker() {
  const visible = pins.filter(pin => !pin.button.hidden);
  if (!visible.length) return;
  const middle = frame.clientWidth / 2 + travel() * pan;
  const distance = pin => Math.abs(pin.marker.x * strip.offsetWidth / 100 - middle);
  const nearest = visible.sort((a, b) => distance(a) - distance(b))[0];
  if (distance(nearest) > frame.clientWidth / 2 - 65) move(centered(nearest.marker.x), true);
}

function setSide(side) {
  map.dataset.faction = faction = side;
  for (const button of map.querySelectorAll("[data-side]")) {
    button.setAttribute("aria-pressed", String(side === button.dataset.side));
  }
  showMarkers();
  ensureMarker();
}

function pinFor(marker) {
  const button = document.createElement("button");
  button.className = "mark";
  button.style.left = marker.x + "%";
  button.style.top = marker.y + "%";
  button.setAttribute("aria-haspopup", "dialog");
  button.append(document.createElement("span"));
  button.addEventListener("click", () => openEntry(marker, entries(marker)[0], button));
  button.addEventListener("pointerenter", stop);
  button.addEventListener("focus", () => {
    if (button.matches(":focus-visible") && !modal.open) move(centered(marker.x), true);
  });
  return { marker, button };
}

function landscape(scene) {
  if (land) saved.set(land.name, pan);
  land = scene;
  world.hidden = true;
  map.hidden = false;
  strip.style.aspectRatio = land.width + " / 454";
  $(".map-strip img").src = $(".track img").src = land.src;
  pins = land.markers.map(pinFor);
  $(".markers").replaceChildren(...pins.map(pin => pin.button));
  showMarkers();
  for (const a of map.querySelectorAll("[data-land]")) {
    if (a.dataset.land === land.name) {
      a.setAttribute("aria-current", "page");
      $(".land-caption h1").textContent = a.textContent;
      document.title = a.textContent + " · " + homeTitle;
    } else a.removeAttribute("aria-current");
  }
  $(".land-caption p").textContent = "Art by " + land.artist;
  targetY = 0;
  // The Besieged extension is on the right of the original Plains.
  move(saved.get(land.name) ?? centered(land.name === "plains" ? 31 : 50), true);
  if (!saved.has(land.name)) ensureMarker();
}

function address(marker, entry, expanded = false) {
  const index = marker.entries.indexOf(entry);
  return `#${land.name},hotspots;${marker.key};${index};${expanded ? "expanded" : ""}`;
}

function openEntry(marker, entry, origin) {
  opener = origin;
  location.hash = address(marker, entry);
}

function dismiss() {
  if (location.hash.includes(",hotspots;")) history.replaceState(null, "", "#" + land.name);
  modal.close();
  if (opener?.isConnected && !opener.hidden) opener.focus({ preventScroll: true });
  opener = null;
}

// Accept the original links, including lower-case marker IDs and the expanded view.
function route() {
  const [, name, key, index, expanded] = location.hash.match(
    /^#!?([a-z]+)(?:,hotspots;([\w-]+);(\d+);(expanded)?)?$/i
  ) ?? [];
  const scene = landscapes.find(item => item.name === name?.toLowerCase());
  if (!scene) {
    if (land) saved.set(land.name, pan);
    modal.close();
    stop();
    land = opener = null;
    map.hidden = true;
    world.hidden = false;
    document.title = homeTitle;
    return;
  }
  if (scene !== land) landscape(scene);
  // Keep old Ormos links working when a forum post identifies the original marker.
  const pin = key && pins.find(({ marker }) =>
    [marker.key, marker.alias].some(id => id?.toLowerCase() === key.toLowerCase())
  );
  if (!pin) {
    modal.close();
    opener = null;
    return;
  }
  const { marker, button } = pin;
  const row = marker.entries[index] || marker.entries[0];
  if (!entries(marker).includes(row)) setSide("");
  opener ??= button;
  move(centered(marker.x), true);
  showEntry(marker, entries(marker), row, !!expanded, faction, (entry, full) => {
    history.replaceState(null, "", address(marker, entry, full));
    route();
  });
}

// Without JavaScript each land link still opens the complete painting.
for (const a of document.querySelectorAll("a[data-land]")) a.href = "#" + a.dataset.land;
for (const button of map.querySelectorAll("[data-side]")) {
  button.addEventListener("click", () => setSide(button.dataset.side === faction ? "" : button.dataset.side));
}
visibility.addEventListener("click", () => {
  hidden = !hidden;
  showMarkers();
  ensureMarker();
});
function popup(selector, show) {
  $(selector).addEventListener("click", event => {
    stop();
    opener = event.currentTarget;
    show();
  });
}
popup(".notes-link", () => showInfo(land));
popup(".secret", showSecret);
$(".secret").addEventListener("focus", () => {
  if ($(".secret").matches(":focus-visible")) move(1, true);
});
popup(".open-index", () => showIndex(land, entries, (marker, row) => {
  const pin = pins.find(p => p.marker === marker);
  openEntry(marker, row, pin.button.hidden ? $(".open-index") : pin.button);
}));
$(".pop-close").addEventListener("click", dismiss);
modal.addEventListener("click", event => { if (event.target === modal) dismiss(); });
modal.addEventListener("cancel", event => {
  event.preventDefault();
  dismiss();
});
window.addEventListener("keydown", event => {
  if (!land || modal.open || event.target === range || event.altKey || event.metaKey || event.ctrlKey) return;
  if (event.target !== document.body && !map.contains(event.target)) return;
  if (event.key === "ArrowRight" || event.key === "ArrowLeft") {
    event.preventDefault();
    step(event.key === "ArrowRight" ? 1 : -1);
  } else if (event.key === "Home" || event.key === "End") {
    event.preventDefault();
    move(event.key === "Home" ? 0 : 1, true);
  } else if (event.key === "Escape") location.hash = "excerpts";
});
window.addEventListener("hashchange", route);
route();

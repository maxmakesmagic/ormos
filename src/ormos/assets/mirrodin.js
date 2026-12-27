// The original parallax.js moved each layer 5% closer to its target every 30 ms.
// Use elapsed time so the motion stays the same on faster displays.
const panorama = document.querySelector(".panorama");
const artwork = panorama.querySelector("svg");
const layers = panorama.querySelectorAll("[data-depth]");
const reduced = matchMedia("(prefers-reduced-motion: reduce)");
let x = 0, y = 0, targetX = 0, targetY = 0;
let frame, last;

function move(now) {
  const lag = Math.pow(.95, Math.max(0, now - last) / 30);
  last = now;
  x = targetX + (x - targetX) * lag;
  y = targetY + (y - targetY) * lag;
  for (const layer of layers) {
    const depth = Number(layer.dataset.depth);
    layer.setAttribute("transform", `translate(${x * depth} ${y * depth})`);
  }
  frame = Math.hypot(targetX - x, targetY - y) > .0001 ? requestAnimationFrame(move) : null;
}

function aim(horizontal, vertical) {
  if (reduced.matches) return;
  targetX = (.5 - horizontal) / 10;
  targetY = (.5 - vertical) / 10;
  if (!frame) {
    last = performance.now();
    frame = requestAnimationFrame(move);
  }
}

panorama.addEventListener("pointermove", event => {
  const box = artwork.getBoundingClientRect();
  if (event.clientY < box.top || event.clientY > box.bottom) {
    if (targetX || targetY) aim(.5, .5);
    return;
  }
  aim((event.clientX - box.left) / box.width, (event.clientY - box.top) / box.height);
});
panorama.addEventListener("pointerleave", () => aim(.5, .5));
reduced.addEventListener("change", () => {
  if (!reduced.matches) return;
  cancelAnimationFrame(frame);
  frame = null;
  x = y = 0;
  for (const layer of layers) layer.removeAttribute("transform");
});

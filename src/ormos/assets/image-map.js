// Position ordinary links over the image. The original coordinates are in pixels.
function position(link, width, height) {
  const coords = link.dataset.coords.split(",").map(Number);
  if (coords.length < 4 || coords.length % 2 || !coords.every(Number.isFinite)) return false;
  const xs = [];
  const ys = [];
  for (let i = 0; i < coords.length; i += 2) {
    xs.push(Math.max(0, Math.min(coords[i], width)));
    ys.push(Math.max(0, Math.min(coords[i + 1], height)));
  }
  const x = Math.min(...xs);
  const y = Math.min(...ys);
  const w = Math.max(...xs) - x;
  const h = Math.max(...ys) - y;
  if (!w || !h) return false;

  const percent = (n, total) => (100 * n / total) + "%";
  link.style.left = percent(x, width);
  link.style.top = percent(y, height);
  link.style.width = percent(w, width);
  link.style.height = percent(h, height);
  if (xs.length > 2) {
    const points = xs.map((px, i) => percent(px - x, w) + " " + percent(ys[i] - y, h));
    link.style.clipPath = "polygon(" + points.join(",") + ")";
  }
  return true;
}

// The list gives small or overlapping regions a second way in.
function addIndex(map, links) {
  const details = document.createElement("details");
  details.className = "map-index";
  const summary = document.createElement("summary");
  summary.textContent = map.dataset.listLabel;
  const list = document.createElement("ul");
  for (const link of [...links].sort((a, b) => a.textContent.localeCompare(b.textContent))) {
    const item = document.createElement("li");
    if (link.href) {
      const copy = document.createElement("a");
      copy.href = link.getAttribute("href");
      copy.textContent = link.textContent;
      item.append(copy);
    } else {
      item.textContent = link.textContent;
    }
    list.append(item);
  }
  details.append(summary, list);
  (map.closest("p") || map).after(details);
}

function activate(map, image) {
  const links = map.querySelectorAll(":scope > [data-coords]");
  const pair = map.closest(".image-map-pair");
  const preview = pair?.querySelector(":scope > img");
  const label = document.createElement("span");
  label.className = "map-label";
  label.setAttribute("aria-hidden", "true");
  label.style.zIndex = links.length + 1;
  map.append(label);

  // As in a native image map, the first area wins where two areas overlap.
  let order = links.length;
  for (const link of links) {
    if (!position(link, image.naturalWidth, image.naturalHeight)) {
      map.classList.add("map-fallback");
      return;
    }
    link.style.zIndex = order--;
    if (!link.href) link.tabIndex = 0;
    function show() {
      if (!link.dataset.cardImage) {
        label.textContent = link.textContent;
        const bottom = link.offsetTop + link.offsetHeight;
        const above = link.offsetTop - label.offsetHeight;
        const fits = bottom + label.offsetHeight <= map.clientHeight;
        label.style.top = (fits ? bottom : Math.max(0, above)) + "px";
        label.style.left = Math.min(link.offsetLeft, map.clientWidth - label.offsetWidth) + "px";
      }
      if (preview) {
        const src = link.querySelector("img")?.src || link.href;
        if (src?.startsWith("https://i.ormos.uk/")) {
          preview.src = src;
          preview.alt = link.textContent;
        }
      }
    }
    function hide() {
      label.textContent = "";
    }
    link.addEventListener("pointerenter", show);
    link.addEventListener("pointerleave", hide);
    link.addEventListener("focus", show);
    link.addEventListener("blur", hide);
  }
  map.classList.add("mapped");
  if (map.dataset.listLabel) addIndex(map, links);
}

for (const map of document.querySelectorAll(".article-body .image-map")) {
  const image = map.querySelector(":scope > img");
  function ready() {
    if (image?.naturalWidth) activate(map, image);
    else map.classList.add("map-fallback");
  }
  if (!image || image.complete) ready();
  else {
    image.addEventListener("load", ready, { once: true });
    image.addEventListener("error", ready, { once: true });
  }
}

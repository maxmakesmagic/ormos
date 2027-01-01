const selector = ".article-body a[data-card-image][data-card-name]";
const preview = document.createElement("div");
preview.id = "ormos-card-preview";
preview.className = "card-preview";
preview.setAttribute("role", "tooltip");
preview.hidden = true;
const image = document.createElement("img");
preview.append(image);
document.body.append(preview);

let activeLink = null;
let hoveredLink = null;
let focusedLink = null;
let dismissedLink = null;
let insidePreview = false;
let timer;

function cardLink(target) {
  return target instanceof Element ? target.closest(selector) : null;
}

function requestedLink() {
  return hoveredLink || (insidePreview ? activeLink : null) || focusedLink;
}

function hidePreview() {
  activeLink?.removeAttribute("aria-describedby");
  preview.hidden = true;
  activeLink = null;
  insidePreview = false;
}

function positionPreview() {
  if (!activeLink || !image.complete || !image.naturalWidth) return;
  const anchor = activeLink.getBoundingClientRect();
  const { clientWidth, clientHeight } = document.documentElement;
  if (anchor.bottom <= 0 || anchor.top >= clientHeight) {
    activeLink.removeAttribute("aria-describedby");
    preview.hidden = true;
    return;
  }
  const margin = 8;
  const gap = 4;
  const below = clientHeight - anchor.bottom - gap - margin;
  const above = anchor.top - gap - margin;
  image.style.maxHeight = `${Math.max(1, below, above)}px`;
  preview.hidden = false;
  activeLink.setAttribute("aria-describedby", preview.id);
  const { offsetWidth, offsetHeight } = preview;
  // Keep the rest of a puzzle reachable when there is room beside it.
  const map = activeLink.closest(".image-map")?.getBoundingClientRect();
  if (map && (clientWidth - map.right >= offsetWidth + margin + gap ||
              map.left >= offsetWidth + margin + gap)) {
    const left = clientWidth - map.right >= offsetWidth + margin + gap
      ? map.right + gap : map.left - offsetWidth - gap;
    const top = anchor.top + (anchor.height - offsetHeight) / 2;
    preview.style.left = left + "px";
    preview.style.top = Math.max(margin, Math.min(top, clientHeight - offsetHeight - margin)) + "px";
    return;
  }
  const centered = anchor.left + (anchor.width - offsetWidth) / 2;
  const left = Math.max(margin, Math.min(centered, clientWidth - margin - offsetWidth));
  const top = below >= offsetHeight ? anchor.bottom + gap : anchor.top - gap - offsetHeight;
  preview.style.left = `${left}px`;
  preview.style.top = `${Math.max(margin, top)}px`;
}

async function showPreview(link) {
  hidePreview();
  activeLink = link;
  image.alt = link.dataset.cardName;
  image.src = link.dataset.cardImage;
  try {
    await image.decode();
  } catch {
    if (activeLink === link) hidePreview();
    return;
  }
  if (activeLink === link) positionPreview();
}

function updatePreview() {
  clearTimeout(timer);
  const link = requestedLink();
  if (dismissedLink !== link) dismissedLink = null;
  if (!link) {
    // Allow the pointer to cross the space between the link and the preview.
    timer = setTimeout(hidePreview, 180);
  } else if (link !== activeLink && link !== dismissedLink) {
    timer = setTimeout(() => showPreview(link), link === focusedLink ? 0 : 120);
  }
}

document.addEventListener("pointerover", (event) => {
  if (event.pointerType !== "mouse") return;
  const link = cardLink(event.target);
  if (!link || link === hoveredLink) return;
  hoveredLink = link;
  updatePreview();
});

document.addEventListener("pointerout", (event) => {
  if (event.pointerType !== "mouse") return;
  const link = cardLink(event.target);
  if (!link || link !== hoveredLink || link === cardLink(event.relatedTarget)) return;
  hoveredLink = null;
  updatePreview();
});

preview.addEventListener("pointerenter", (event) => {
  if (event.pointerType !== "mouse") return;
  insidePreview = true;
  updatePreview();
});

preview.addEventListener("pointerleave", () => {
  insidePreview = false;
  updatePreview();
});

document.addEventListener("focusin", (event) => {
  const link = cardLink(event.target);
  if (link?.matches(":focus-visible")) {
    focusedLink = link;
    updatePreview();
  }
});

document.addEventListener("focusout", (event) => {
  if (focusedLink && cardLink(event.target) === focusedLink) {
    focusedLink = null;
    updatePreview();
  }
});

document.addEventListener("keydown", (event) => {
  if (event.key !== "Escape") return;
  dismissedLink = requestedLink();
  clearTimeout(timer);
  hidePreview();
});

window.addEventListener("resize", positionPreview);
window.addEventListener("scroll", positionPreview, { capture: true, passive: true });

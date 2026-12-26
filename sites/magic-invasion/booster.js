import { sheets } from "./cards.js";

// The captured packs have a single layout. All cards within a rarity have
// equal weight, so each draw can remove its choice from a copy of that sheet.
const rotateLeft = (value, count) => ((value << count) | (value >>> (32 - count))) >>> 0;

function seededRandom(bytes) {
  const view = new DataView(bytes.buffer, bytes.byteOffset, bytes.byteLength);
  const state = [0, 4, 8, 12].map(offset => view.getUint32(offset, false));
  const next = () => {
    const result = Math.imul(rotateLeft(Math.imul(state[1], 5), 7), 9) >>> 0;
    const temporary = state[1] << 9;
    state[2] ^= state[0];
    state[3] ^= state[1];
    state[1] ^= state[2];
    state[0] ^= state[3];
    state[2] ^= temporary;
    state[3] = rotateLeft(state[3], 11);
    return result / 0x100000000;
  };
  for (let step = 0; step < 64; step++) next();
  return next;
}

export function deal(seed = crypto.getRandomValues(new Uint8Array(16))) {
  const random = seededRandom(seed);
  // Reserve the first draw for the pack layout, then draw sheets alphabetically.
  random();
  function draw(sheet, count) {
    const available = sheet.map(([id]) => id);
    return Array.from({ length: count }, () => {
      const index = Math.floor(random() * available.length);
      return available.splice(index, 1)[0];
    });
  }
  const commons = draw(sheets.common, 11);
  return [...draw(sheets.rare, 1), ...draw(sheets.uncommon, 3), ...commons];
}

export const cards = new Map(Object.values(sheets).flat().map(
  ([id, name, image, thumbnail = image]) => [id, { name, image, thumbnail }]
));
const storageKey = "ormos:magic-invasion:apocalypse:v1";

export function readCollection() {
  let state;
  try {
    state = JSON.parse(localStorage.getItem(storageKey));
  } catch {
    // Storage is optional. Ignore damaged entries or blocked access.
  }
  const valid = ids => Array.isArray(ids) && ids.every(id => cards.has(id));
  const have = new Set(valid(state?.have) ? state.have : []);
  const pack = valid(state?.pack) && state.pack.length === 15 &&
    new Set(state.pack).size === 15 && state.pack.every(id => have.has(id)) ? state.pack : [];
  const fresh = valid(state?.fresh) ? state.fresh.filter(id => pack.includes(id)) : [];
  return { have, pack, fresh };
}

export function openPack(collection) {
  const pack = deal();
  const fresh = pack.filter(id => !collection.have.has(id));
  for (const id of pack) collection.have.add(id);
  collection.pack = pack;
  collection.fresh = fresh;
  try {
    localStorage.setItem(storageKey, JSON.stringify({ have: [...collection.have], pack, fresh }));
  } catch {
    document.querySelector("#storage").textContent =
      "Your browser could not save this collection. Your cards will last until you leave this page.";
  }
}

export function progress(collection) {
  const remaining = cards.size - collection.have.size;
  const count = document.querySelector("#count");
  count.setAttribute("role", "status");
  count.textContent = remaining ? remaining + " to go" : "You collected all " + cards.size + " cards!";
  document.querySelector("#reward").classList.toggle("complete", !remaining);
  return count;
}

export function cardButton(card, thumbnail = false) {
  const button = document.createElement("button");
  button.type = "button";
  button.setAttribute("aria-pressed", "false");
  if (thumbnail) {
    const image = new Image(72, 100);
    image.src = card.thumbnail;
    image.alt = "";
    button.append(image);
  }
  const name = document.createElement("span");
  name.textContent = card.name;
  button.append(name);
  button.addEventListener("click", () => inspect(button, card));
  return button;
}

export function inspect(button, card) {
  const selected = document.querySelector('#virtual [aria-pressed="true"]');
  if (selected) selected.setAttribute("aria-pressed", "false");
  button.setAttribute("aria-pressed", "true");
  const image = document.querySelector("#inspect img");
  image.alt = card.name;
  image.src = card.image;
  if (matchMedia("(max-width: 680px)").matches && document.activeElement === button) {
    image.scrollIntoView({ block: "nearest" });
  }
}

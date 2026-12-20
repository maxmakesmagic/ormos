import { cardInfo, decklist, isHidden, sortCards, suggestLands } from "./cards.js";
import { enableDragging, position } from "./drag.js";

const byId = (id) => document.getElementById(id);
const app = byId("SealedDraftSimulator");
const deck = byId("MainDeck");
const pool = byId("CardPoolWindow");
const side = byId("SideboardTray");
const lands = byId("LandsTray");
const basics = [...lands.querySelectorAll("input")];
const trayTops = new Map([[pool, 400], [side, 400], [lands, 550]]);
let activeTray;

function fit() {
  const scale = Math.min(1, innerWidth / 1024, innerHeight / 800);
  document.documentElement.style.setProperty("--scale", scale);
}

// A printing has a single text preview. Each physical copy gets one movable
// element, so moving a card never creates a copy or changes the original pool.
const printings = new Map();
for (const row of byId("pool-list").querySelectorAll("li")) {
  const { card, image } = row.dataset;
  printings.set(Number(card), {
    ...cardInfo(row.dataset),
    name: row.querySelector("a").textContent,
    text: row.querySelector("template").content,
    image: `front/${image[0]}/${image[1]}/${image}.jpg`,
  });
}
const cards = JSON.parse(app.dataset.pool).map((id, i) => {
  const printing = printings.get(id);
  const node = byId("card-template").content.firstElementChild.cloneNode(true);
  node.id = `MCard_${i}`;
  node.dataset.card = id;
  node.querySelector(".card-name").textContent = printing.name;
  const image = node.querySelector("img");
  image.addEventListener("error", () => { image.hidden = true; });
  image.src = `https://cards.scryfall.io/small/${printing.image}`;
  return { ...printing, id, node };
});
const inTray = (tray) => cards.filter((card) => tray.contains(card.node));

function updateCounters() {
  const main = inTray(deck);
  const nonbasic = main.filter((card) => card.kind === "Land").length;
  const creatures = main.filter((card) => card.kind === "Creature").length;
  const spells = main.length - nonbasic - creatures;
  let size = main.length;
  byId("MDeckLands").querySelectorAll("div").forEach((icon, i) => {
    const count = Number(basics[i].value);
    size += count;
    icon.hidden = !count;
    icon.firstElementChild.textContent = count;
  });
  byId("MDeckStats-CardTotals").firstElementChild.textContent = size;
  byId("MDeckStats-NonBasicLands").firstElementChild.textContent = nonbasic;
  byId("MDeckStats-Creatures").firstElementChild.textContent = creatures;
  byId("MDeckStats-OtherSpells").firstElementChild.textContent = spells;
  byId("MDeckStats").ariaLabel = `${size} cards: ${creatures} creatures, ${spells} other spells, ${nonbasic} nonbasic lands`;
  byId("CPool_Counter").textContent = `| ${inTray(pool).length}`;
  byId("SBoard_Counter").textContent = `| ${inTray(side).length}`;
}

function resize(tray, top) {
  trayTops.set(tray, top);
  tray.style.top = `${top}px`;
  byId("MainDeckBody").style.height = `${top - 87}px`;
}

function openTray(target) {
  activeTray = target;
  byId("suggestions").hidden = true;
  trayTops.set(lands, 550);
  for (const button of byId("navigationBar").querySelectorAll("[aria-controls]")) {
    const tray = byId(button.getAttribute("aria-controls"));
    const open = tray === target;
    button.classList.toggle(`${button.id}_on`, open);
    button.ariaExpanded = String(open);
    tray.inert = !open;
    if (open) resize(tray, trayTops.get(tray));
    else tray.style.top = "800px";
  }
  if (!target) byId("MainDeckBody").style.height = "663px";
}
for (const button of byId("navigationBar").querySelectorAll("[aria-controls]")) {
  const tray = byId(button.getAttribute("aria-controls"));
  button.addEventListener("click", () => openTray(tray === activeTray ? null : tray));
}

function sort(tray, by) {
  tray.dataset.order = by;
  for (const button of tray.querySelectorAll(".sortButton")) {
    const active = button.dataset.sort === by;
    button.classList.toggle(`${button.classList[1]}_on`, active);
    button.ariaPressed = String(active);
  }
  if (!by) return; // Dropping onto a particular column switches to manual order.
  const columns = sortCards(inTray(tray), by);
  tray.querySelectorAll(".StackContainer").forEach((stack, i) => {
    stack.append(...columns[i].map((card) => card.node));
  });
  tray.querySelector(".stacks").scrollTop = 0;
}

function select(node, on) {
  node.classList.toggle("cardSelected", on);
  node.querySelector("button").ariaPressed = String(on);
}

function filter(tray) {
  const hidden = new Set();
  for (const button of tray.querySelectorAll(".hideButton")) {
    const hide = button.ariaPressed === "true";
    if (hide) hidden.add(button.dataset.hide);
    button.classList.toggle(`toggle${button.dataset.hide}_on`, hide);
  }
  for (const card of inTray(tray)) {
    card.node.hidden = isHidden(card, hidden);
    if (card.node.hidden) select(card.node, false);
  }
}

for (const button of app.querySelectorAll(".sortButton")) {
  button.addEventListener("click", () => sort(button.closest(".tray"), button.dataset.sort));
}
for (const button of app.querySelectorAll(".hideButton")) {
  button.addEventListener("click", (event) => {
    const tray = button.closest(".tray");
    if (event.shiftKey || event.ctrlKey || event.metaKey) {
      const isColor = (item) => "WUBRGC".includes(item.dataset.hide);
      for (const item of tray.querySelectorAll(".hideButton")) {
        if (event.shiftKey || isColor(item) === isColor(button)) {
          item.ariaPressed = String(!event.shiftKey && item !== button);
        }
      }
    } else {
      button.ariaPressed = String(button.ariaPressed !== "true");
    }
    filter(tray);
  });
}

function group(node, shift) {
  if (shift) {
    for (const selected of app.querySelectorAll(".cardSelected")) select(selected, false);
    const column = [...node.parentElement.querySelectorAll(".MCard:not([hidden])")];
    return column.slice(column.indexOf(node));
  }
  return [...new Set([node, ...app.querySelectorAll(".cardSelected")])];
}

function move(nodes, target) {
  const tray = target.closest(".tray") || byId(target.getAttribute("aria-controls"));
  const manual = target.classList.contains("StackContainer");
  const stack = manual ? target : tray.querySelector(".StackContainer");
  stack.append(...nodes);
  for (const node of nodes) select(node, false);
  sort(tray, manual ? "" : tray.dataset.order);
  filter(tray);
  updateCounters();
}

function transfer(event) {
  const node = event.target.closest(".MCard");
  if (!node || event.ctrlKey || event.metaKey) return;
  const back = activeTray === side ? side : pool;
  move(group(node, event.shiftKey), deck.contains(node) ? back : deck);
  if (event.detail === 0) node.querySelector("button").focus();
}
app.addEventListener("dblclick", transfer);
app.addEventListener("click", (event) => {
  const node = event.target.closest(".MCard");
  if (!node) return;
  if (event.ctrlKey || event.metaKey) select(node, !node.classList.contains("cardSelected"));
  else if (event.detail === 0) transfer(event); // Enter or Space
});
enableDragging(app, { group, move, resize });

const preview = byId("previewcardContainer");
const image = byId("previewcard");
const text = byId("previewCardMini");
function previewCard(id) {
  const card = printings.get(id);
  if (image.alt === card.name) return;
  image.alt = card.name;
  image.src = `https://cards.scryfall.io/normal/${card.image}`;
  text.replaceChildren(card.text.cloneNode(true));
}
function textMode(on) {
  image.closest(".bigcardContainer").hidden = on;
  text.hidden = !on;
  byId("previewcardText").classList.toggle("previewcardText_on", on);
  byId("previewcardImage").classList.toggle("previewcardImage_on", !on);
}
function collapsePreview() {
  const collapsed = preview.classList.toggle("collapsed");
  byId("previewcardArrowUp").hidden = collapsed;
  byId("previewcardArrowDown").hidden = !collapsed;
}
for (const type of ["pointerover", "focusin"]) {
  app.addEventListener(type, (event) => {
    const card = event.target.closest(".MCard");
    if (card && !preview.classList.contains("collapsed") && !app.classList.contains("dragging")) {
      previewCard(Number(card.dataset.card));
    }
  });
}
byId("previewcardText").addEventListener("click", () => textMode(true));
byId("previewcardImage").addEventListener("click", () => textMode(false));
image.addEventListener("error", () => textMode(true));
byId("previewcardArrowUp").addEventListener("click", collapsePreview);
byId("previewcardArrowDown").addEventListener("click", collapsePreview);
preview.addEventListener("dblclick", (event) => {
  if (!event.target.closest("button")) collapsePreview();
});

for (const input of basics) {
  input.addEventListener("input", () => {
    const n = Number(input.value);
    if (!Number.isSafeInteger(n) || n < 0) input.value = 0;
    updateCounters();
  });
  for (const button of input.closest(".LandsBlock").querySelectorAll("button")) {
    button.addEventListener("click", () => {
      const delta = button.classList.contains("LandDown") ? -1 : 1;
      input.value = Math.max(0, Number(input.value) + delta);
      updateCounters();
    });
  }
}
const suggestions = byId("suggestions");
function closeSuggestions() {
  suggestions.hidden = true;
  resize(lands, 550);
}
byId("SuggestLands").addEventListener("click", () => {
  if (!suggestions.hidden) return closeSuggestions();
  const counts = suggestLands(inTray(deck));
  basics.forEach((input, i) => { byId(`Land_${input.name}_PreCounter`).textContent = counts[i]; });
  suggestions.hidden = false;
  resize(lands, 450);
});
byId("AutoLandsYes").addEventListener("click", () => {
  for (const input of basics) input.value = byId(`Land_${input.name}_PreCounter`).textContent;
  updateCounters();
  closeSuggestions();
});
byId("AutoLandsNo").addEventListener("click", closeSuggestions);

// The forum export includes building time, paused while the Share window is open.
let started;
let elapsed;
function reset({ cards: ids = [], lands: counts = {} } = {}) {
  started = performance.now();
  elapsed = 0;
  const remaining = [...ids];
  for (const { id, node } of cards) {
    const i = remaining.indexOf(id);
    if (i >= 0) remaining.splice(i, 1);
    byId(i >= 0 ? "MD_1" : "CPL_1").append(node);
    select(node, false);
  }
  for (const input of basics) input.value = counts[input.name] || 0;
  for (const button of app.querySelectorAll(".hideButton")) button.ariaPressed = "false";
  for (const tray of [pool, deck, side]) {
    sort(tray, "COL");
    filter(tray);
  }
  openTray(pool);
  updateCounters();
}
byId("Reset").addEventListener("click", () => reset());

const dialog = byId("FinishedWindow");
const copyList = byId("copy-list");
const copyStatus = byId("copy-status");
dialog.addEventListener("close", () => { started = performance.now(); });
byId("Share").addEventListener("click", () => {
  elapsed += performance.now() - started;
  const seconds = Math.floor(elapsed / 1000);
  const twoDigits = (value) => String(value % 60).padStart(2, "0");
  const time = `${Math.floor(seconds / 3600)}:${twoDigits(Math.floor(seconds / 60))}:${twoDigits(seconds)}`;
  const counts = Object.fromEntries(basics.map((input) => [input.name, Number(input.value)]));
  const lists = decklist(inTray(deck), counts);
  const sections = [byId("Finished_Lands"), byId("Finished_SideRight"), byId("Finished_SideLeft")];
  const lines = [];
  const forum = [
    `[b]This Deck was built in ${time}[/b]`, "",
    `[b]Total Deck Size: ${byId("MDeckStats-CardTotals").firstElementChild.textContent}[/b]`,
  ];
  Object.entries(lists).forEach(([label, rows], i) => {
    const section = sections[i];
    section.replaceChildren();
    if (i && !rows.size) return;
    const table = document.createElement("table");
    const summary = document.createElement("span");
    summary.className = "FinishedCounts";
    summary.textContent = `${[...rows.values()].reduce((n, count) => n + count, 0)} ${label}`;
    if (rows.size) forum.push("", summary.textContent, "---------------");
    for (const [name, count] of rows) {
      const row = table.insertRow();
      row.insertCell().textContent = count;
      row.insertCell().textContent = name;
      lines.push(`${count} ${name}`);
      forum.push(`${count} [card]${name}[/card]`);
    }
    section.append(table, document.createElement("hr"), summary);
  });
  byId("TextCodeCopy").onclick = () => copy(lines.join("\n"));
  byId("ForumCodeCopy").onclick = () => copy(forum.join("\n"));
  copyList.hidden = true;
  copyStatus.textContent = "";
  dialog.showModal();
});
async function copy(value) {
  try {
    await navigator.clipboard.writeText(value);
    copyStatus.textContent = "Decklist copied.";
  } catch {
    copyList.hidden = false;
    copyList.value = value;
    copyList.select();
    copyStatus.textContent = "Copy the selected text.";
  }
}
byId("ExitFinished").addEventListener("click", () => dialog.close());
byId("load")?.addEventListener("click", () => {
  reset(JSON.parse(byId("examples").value));
  dialog.close();
});

const help = {
  card: "Drag or double-click a card to move it. Hold Shift to move it and all cards below it. Control-click or Command-click to select cards to move together.",
  cardpool: "Click to open or close the card pool. Drag cards onto this button to return them to the pool.",
  sideboard: "Drag cards here to set them aside. Click to open or close this tray.",
  addland: "Add basic lands to your deck or use Suggest Lands to get a recommendation.",
  help: "Click to turn help on or off.",
  hidebutton: "Click to hide or show matching cards. Control-click or Command-click to show just those cards. Shift-click to clear the filters.",
  cardpreview: "Hover over a card to preview it. Choose an image or text view. Drag the preview to move it, or double-click to collapse it.",
  maindeck: "Drag cards into these columns to build your main deck.",
  reset: "Return all cards to the pool and remove basic lands.",
  share: "View and copy your decklist.",
  deckstats: "Total cards, nonbasic lands, creatures and other spells in your deck.",
  algorithm: "The number of nonland cards determines how many basic lands to add. Mana symbols in your cards’ costs determine the share for each color.",
};
const tips = byId("Nav_Tips");
const tip = byId("ToolTip");
tips.addEventListener("click", () => {
  tips.ariaPressed = String(tips.classList.toggle("Nav_Tips_on"));
  tip.hidden = true;
});
app.addEventListener("pointermove", (event) => {
  const key = event.target.closest("[data-help]")?.dataset.help;
  const control = event.target.closest(".sortButton, .hideButton");
  const message = tips.ariaPressed === "true" || key === "algorithm"
    ? help[key] : control?.ariaLabel;
  tip.hidden = !message || Boolean(event.buttons) || event.pointerType === "touch";
  if (tip.hidden) return;
  if (tip.textContent !== message) tip.textContent = message;
  const { x, y } = position(app, event);
  tip.style.left = `${x < 600 ? x + 20 : x - tip.offsetWidth - 20}px`;
  tip.style.top = `${y < 400 ? y + 20 : y - tip.offsetHeight - 20}px`;
});
app.addEventListener("pointerleave", () => { tip.hidden = true; });

reset();
previewCard((cards[1] || cards[0]).id);
textMode(false);
fit();
window.addEventListener("resize", fit);
byId("pool-list").hidden = true;
app.hidden = false;

// Cache alternate button states and the Share window after the first view
// loads, so the controls don't disappear briefly on their first use.
window.addEventListener("load", () => {
  const assets = new URL(".", import.meta.url).href;
  for (const sheet of document.styleSheets) {
    if (!sheet.href?.startsWith(assets)) continue;
    for (const rule of sheet.cssRules) {
      const src = rule.style?.backgroundImage.match(/^url\("([^"]+)"\)$/)?.[1];
      if (!src) continue;
      const image = new Image();
      image.fetchPriority = "low";
      image.src = src;
    }
  }
});

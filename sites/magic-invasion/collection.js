import { cards, cardButton, progress, readCollection } from "./booster.js";

const alphabetical = [...cards].sort(([, a], [, b]) => a.name.localeCompare(b.name, "en"));
function showCollection() {
  const collection = readCollection();
  const collected = document.querySelector("#collected");
  const missing = document.querySelector("#missing");
  collected.replaceChildren();
  missing.replaceChildren();
  for (const [id, card] of alphabetical) {
    const item = document.createElement("li");
    if (collection.have.has(id)) {
      item.append(cardButton(card));
      collected.append(item);
    } else {
      item.textContent = card.name;
      missing.append(item);
    }
  }
  document.querySelector("#last-pack").hidden = !collection.pack.length;
  document.querySelector("#again span").textContent = collection.pack.length
    ? "Open Another Booster" : "Open a Booster";
  document.querySelector("#got").textContent = collection.have.size;
  document.querySelector("#left").textContent = cards.size - collection.have.size;
  progress(collection);
}

showCollection();
window.addEventListener("storage", showCollection);
window.addEventListener("pageshow", event => {
  if (event.persisted) showCollection();
});

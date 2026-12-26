import { cards, cardButton, inspect, openPack, progress, readCollection } from "./booster.js";

const grid = document.querySelector("#deal");
const url = new URL(location.href);
const collection = readCollection();

function showPack() {
  const pack = collection.pack.map(id => cards.get(id));
  grid.replaceChildren(...pack.map(card => cardButton(card, true)));
  inspect(grid.firstElementChild, pack[0]);
  const count = progress(collection);
  if (collection.have.size < cards.size) count.append(" · " + collection.fresh.length + " new in this pack");
}

// Reloading a pack or coming back from the collection keeps the same cards.
if (!collection.pack.length || url.searchParams.has("open")) openPack(collection);
if (url.searchParams.has("open")) {
  url.searchParams.delete("open");
  history.replaceState(history.state, "", url);
}
showPack();

document.querySelector("#again").addEventListener("click", event => {
  if (event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
  event.preventDefault();
  // Keep cards collected in other tabs since this pack opened.
  for (const id of readCollection().have) collection.have.add(id);
  openPack(collection);
  showPack();
  grid.scrollIntoView({ block: "nearest" });
});

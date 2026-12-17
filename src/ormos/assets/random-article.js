const message = document.getElementById("random-article");
const count = Number(message.dataset.count);
const batchSize = Number(message.dataset.batchSize);

// Pick the article first so a shorter final batch has the right probability.
const index = Math.floor(Math.random() * count);
const batch = Math.floor(index / batchSize);
message.textContent = "Choosing an article…";
try {
  const response = await fetch(`/assets/random-articles/${batch}.json`);
  if (!response.ok) throw new Error(response.statusText);
  const ids = await response.json();
  const id = ids[index % batchSize];
  if (!id) throw new Error("Missing article");
  location.replace(`/id/${id}`);
} catch {
  message.textContent = "Couldn’t load a random article. Reload the page to try again.";
}

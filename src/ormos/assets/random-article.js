const button = document.getElementById("random-article");
const status = document.getElementById("random-article-status");
const count = Number(button.dataset.count);
const batchSize = Number(button.dataset.batchSize);

button.hidden = false;
button.addEventListener("click", async () => {
  button.disabled = true;
  status.textContent = "";
  // Pick the article first so a shorter final batch has the right probability.
  const index = Math.floor(Math.random() * count);
  const batch = Math.floor(index / batchSize);
  try {
    const response = await fetch(`/assets/random-articles/${batch}.json`);
    if (!response.ok) throw new Error(response.statusText);
    const paths = await response.json();
    const path = paths[index % batchSize];
    if (!path) throw new Error("Missing article");
    location.assign(path);
  } catch {
    status.textContent = "Couldn’t load a random article. Please try again.";
  } finally {
    button.disabled = false;
  }
});

function choose(items) {
  return items[Math.floor(Math.random() * items.length)];
}

const message = document.getElementById("random-article");
const prefix = choose(message.dataset.prefixes);
message.textContent = "Choosing an article…";
try {
  const response = await fetch(`/assets/random-articles/${prefix}.json`);
  if (!response.ok) throw new Error(response.statusText);
  const id = choose(await response.json());
  if (!id) throw new Error("Missing article");
  location.replace(`/id/${id}`);
} catch {
  message.textContent = "Couldn’t load a random article. Reload the page to try again.";
}

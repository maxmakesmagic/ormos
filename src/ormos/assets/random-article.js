function chooseGroup(groups) {
  const total = Object.values(groups).reduce((sum, size) => sum + size, 0);
  let ticket = Math.floor(Math.random() * total);
  for (const [name, size] of Object.entries(groups)) {
    if (ticket < size) return name;
    ticket -= size;
  }
}

const message = document.getElementById("random-article");
message.textContent = "Choosing a page…";
try {
  const prefix = chooseGroup(JSON.parse(message.dataset.groups));
  const response = await fetch(`/assets/random-articles/${prefix}.json`);
  if (!response.ok) throw new Error(response.statusText);
  const pages = await response.json();
  const page = pages[Math.floor(Math.random() * pages.length)];
  if (!page) throw new Error("Missing page");
  location.replace(prefix === "sites" ? page : `/id/${page}`);
} catch {
  message.textContent = "Couldn’t load a random page. Reload the page to try again.";
}

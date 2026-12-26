const search = document.querySelector("#entry-search");
const entries = document.querySelectorAll("#subjects a");
const input = document.createElement("input");
input.type = "search";
input.placeholder = "Find a person, place or subject";
input.setAttribute("aria-label", "Find an entry");
const matches = document.createElement("span");
matches.setAttribute("role", "status");
search.append(input, matches);

function normalize(text) {
  return text.toLowerCase().replace(/[’']/g, "");
}

function filterEntries() {
  const query = normalize(input.value.trim());
  let count = 0;
  for (const entry of entries) {
    entry.hidden = !normalize(entry.textContent).includes(query);
    if (!entry.hidden) count++;
  }
  matches.textContent = query ? (count === 1 ? "1 match" : count + " matches") : "";
}

input.addEventListener("input", filterEntries);
window.addEventListener("pageshow", filterEntries);

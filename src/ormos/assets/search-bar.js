const input = document.querySelector("#query");
const menu = document.querySelector(".nav-toggle");
const suggestions = document.createElement("div");
suggestions.className = "search-suggestions";
suggestions.id = "search-suggestions";
suggestions.hidden = true;
suggestions.setAttribute("role", "listbox");
suggestions.setAttribute("aria-label", "Authors and columns");
input.form.append(suggestions);
input.setAttribute("role", "combobox");
input.setAttribute("aria-controls", suggestions.id);
input.setAttribute("aria-expanded", "false");
input.setAttribute("aria-autocomplete", "list");

let directory;
let active = -1;

function dismiss() {
  active = -1;
  suggestions.hidden = true;
  input.removeAttribute("aria-activedescendant");
  input.setAttribute("aria-expanded", "false");
}

function highlight(index) {
  const options = suggestions.children;
  options[active]?.setAttribute("aria-selected", "false");
  active = index;
  const option = options[active];
  if (option) {
    option.setAttribute("aria-selected", "true");
    input.setAttribute("aria-activedescendant", option.id);
    option.scrollIntoView({ block: "nearest" });
  } else {
    input.removeAttribute("aria-activedescendant");
  }
}

async function loadDirectory() {
  const response = await fetch("/assets/search-suggestions.json");
  if (!response.ok) throw new Error("Directory unavailable");
  const entries = await response.json();
  return Object.entries(entries)
    .filter(([path]) => /^\/(authors|columns)\/[^/]+$/.test(path))
    .map(([path, name]) => ({ path, name, key: name.toLowerCase() }));
}

async function suggest() {
  dismiss();
  const term = input.value.trim().toLowerCase();
  if (term.length < 2 || term.includes(":") || term.startsWith("/")) return;
  // Only the local directory is used as you type. Submit to search the archive.
  let entries;
  try {
    directory ??= loadDirectory();
    entries = await directory;
  } catch {
    directory = null;
    return;
  }
  if (document.activeElement !== input || input.value.trim().toLowerCase() !== term) return;
  const matches = entries.filter(({ key }) => key.includes(term))
    .sort((a, b) => a.key.indexOf(term) - b.key.indexOf(term) || a.name.localeCompare(b.name))
    .slice(0, 6);
  if (!matches.length) return;
  suggestions.replaceChildren(...matches.map(({ path, name }, index) => {
    const option = document.createElement("a");
    option.id = "suggestion-" + index;
    option.href = path;
    option.tabIndex = -1;
    option.setAttribute("role", "option");
    option.setAttribute("aria-selected", "false");
    const label = document.createElement("span");
    label.textContent = path.startsWith("/authors/") ? "Author" : "Column";
    option.append(name, label);
    option.addEventListener("pointermove", () => highlight(index));
    return option;
  }));
  suggestions.hidden = false;
  input.setAttribute("aria-expanded", "true");
}

input.addEventListener("input", suggest);
input.addEventListener("focus", () => menu?.setAttribute("aria-expanded", "false"));
input.addEventListener("keydown", (event) => {
  if (suggestions.hidden || event.isComposing) return;
  const size = suggestions.children.length;
  if (event.key === "ArrowDown" || event.key === "ArrowUp") {
    event.preventDefault();
    const next = active + (event.key === "ArrowDown" ? 1 : -1);
    highlight(next < -1 ? size - 1 : next === size ? -1 : next);
  } else if (event.key === "Enter" && active >= 0) {
    event.preventDefault();
    suggestions.children[active].click();
  } else if (event.key === "Escape") {
    event.preventDefault();
    dismiss();
  }
});
suggestions.addEventListener("mousedown", (event) => event.preventDefault());
input.form.addEventListener("focusout", (event) => {
  if (!input.form.contains(event.relatedTarget)) dismiss();
});
input.form.addEventListener("submit", dismiss);
document.addEventListener("pointerdown", (event) => {
  if (!input.form.contains(event.target)) dismiss();
});
document.addEventListener("keydown", (event) => {
  if (event.defaultPrevented || event.isComposing || event.altKey || event.ctrlKey || event.metaKey) return;
  if (event.key === "Escape" && menu?.getAttribute("aria-expanded") === "true") {
    menu.setAttribute("aria-expanded", "false");
    menu.focus();
  }
  if (event.key !== "/" || event.target.isContentEditable ||
      event.target.closest("input, textarea, select, [role=textbox]")) return;
  event.preventDefault();
  input.focus();
  input.select();
});

if (menu) {
  menu.hidden = false;
  menu.addEventListener("click", () => {
    menu.setAttribute("aria-expanded", String(menu.getAttribute("aria-expanded") !== "true"));
  });
}

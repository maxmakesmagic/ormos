const form = document.querySelector("#search");
const input = document.querySelector("#query");
const scope = document.querySelector("#search-scope");
const language = document.querySelector("#search-language");
const sort = document.querySelector("#search-sort");
const filters = document.querySelector("#search-filters");
const toggle = document.querySelector("#filter-toggle");
const status = document.querySelector("#search-status");
const results = document.querySelector("#search-results");
const more = document.querySelector("#search-more");
const tips = document.querySelector(".search-tips");
const locale = document.documentElement.lang.toLowerCase();
const filterOptions = new Map([...filters.querySelectorAll("select")].map((select) =>
  [select, [...select.options]]
));
const columnLabels = new Map(Array.from(document.querySelectorAll("#search-column option"),
  (option) => [option.value, option.textContent]));
const mediaLabels = new Map([["podcast", "Podcast"], ["video", "Video"]]);
const dateFormat = new Intl.DateTimeFormat("en-GB", { dateStyle: "long", timeZone: "UTC" });
let current;

function resultRow(item, titlesOnly) {
  if (typeof item.url !== "string" || !item.url.startsWith("/")) return null;
  const destination = new URL(item.url, location.origin);
  if (destination.origin !== location.origin || destination.pathname.startsWith("//")) return null;
  const row = document.createElement("li");
  const link = document.createElement("a");
  link.href = destination.pathname;
  link.textContent = item.title || "Archived document";
  row.append(link);

  const details = [
    mediaLabels.get(item.kind),
    item.authors.join(", "),
    (item.column && columnLabels.get(item.column)) || item.event,
    item.lang !== locale ? item.lang.toUpperCase() : "",
  ].filter(Boolean);
  const meta = document.createElement("p");
  meta.className = "record-meta";
  if (details.length) meta.append(details.join(" · ") + " · ");
  if (item.date && Number.isFinite(Date.parse(item.date))) {
    const date = document.createElement("time");
    date.dateTime = item.date;
    date.textContent = dateFormat.format(new Date(item.date));
    meta.append(date);
  } else {
    meta.append("Undated");
  }
  row.append(meta);
  if (item.excerpt && !titlesOnly) {
    const excerpt = document.createElement("p");
    excerpt.textContent = item.excerpt;
    row.append(excerpt);
  }
  return row;
}

function activeFilters() {
  return Object.fromEntries([...filterOptions.keys()]
    .filter((select) => !select.disabled && select.value)
    .map((select) => [select.name, select.value]));
}

function expandFilters(open) {
  filters.hidden = !open || toggle.hidden;
  toggle.setAttribute("aria-expanded", String(!filters.hidden));
}

function showFilters() {
  for (const [select, options] of filterOptions) {
    const value = select.value;
    const available = options.filter((option) =>
      !option.value || option.dataset.scopes.split(" ").includes(scope.value)
    );
    select.replaceChildren(...available);
    select.value = available.some((option) => option.value === value) ? value : "";
    select.disabled = available.length < 2;
    select.parentElement.hidden = select.disabled;
  }
  toggle.hidden = [...filterOptions.keys()].every((select) => select.disabled);
  expandFilters(!filters.hidden);
}

async function loadPage(state) {
  const page = state.page + 1;
  const controller = new AbortController();
  state.controller = controller;
  const timer = setTimeout(() => controller.abort(), 65000);
  results.setAttribute("aria-busy", "true");
  status.textContent = page === 1 ? "Searching…" : "Loading more results…";
  more.disabled = true;
  try {
    const response = await fetch(results.dataset.endpoint, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ ...state.request, page, revision: state.revision }),
      signal: controller.signal,
    });
    const data = await response.json();
    if (state !== current) return;
    if (response.status === 400 || response.status === 409) {
      status.textContent = data.error;
      more.hidden = response.status === 400;
      if (response.status === 409) {
        more.textContent = "Restart search";
        state.expired = true;
      }
      return;
    }
    if (!response.ok || data.page !== page || !data.revision ||
        (state.revision && state.revision !== data.revision)) throw new Error("Search unavailable");
    const rows = data.items.map((item) => resultRow(item, state.request.scope === "titles")).filter(Boolean);
    results.append(...rows);
    state.page = page;
    state.revision = data.revision;
    const count = results.children.length;
    status.textContent = count
      ? (data.more ? "Showing the first " : "") + count + (count === 1 ? " result" : " results")
      : "No results. Try a different search or remove a filter.";
    sort.parentElement.hidden = count === 0;
    more.hidden = !data.more;
    more.textContent = "Show more results";
  } catch {
    if (state !== current) return;
    status.textContent = controller.signal.aborted ? "Search timed out." : "Could not load results.";
    more.textContent = "Try again";
    more.hidden = false;
  } finally {
    clearTimeout(timer);
    if (state === current) {
      results.setAttribute("aria-busy", "false");
      more.disabled = false;
    }
  }
}

function search() {
  current?.controller?.abort();
  const request = {
    q: input.value, lang: locale, scope: scope.value, sort: sort.value, filters: activeFilters(),
  };
  current = { request, page: 0 };
  results.replaceChildren();
  results.setAttribute("aria-busy", "false");
  more.hidden = true;
  status.textContent = "";
  const empty = !request.q.trim() && !Object.keys(request.filters).length;
  sort.parentElement.hidden = empty;
  tips.open = empty;
  if (!empty) return loadPage(current);
}

function restoreQuery() {
  const query = new URLSearchParams(location.search);
  input.value = query.get("q") || "";
  for (const control of [scope, sort]) {
    const selected = query.get(control.name);
    control.value = [...control.options].some((option) => option.value === selected)
      ? selected : control.options[0].value;
  }
  language.value = locale;
  showFilters();
  for (const select of filterOptions.keys()) {
    const value = query.get(select.name);
    const match = [...select.options].find((option) =>
      option.value === value || option.dataset.aliases?.split(" ").includes(value)
    );
    select.value = match?.value || "";
  }
  expandFilters(!input.value || Object.keys(activeFilters()).length > 0);
  return search();
}

function updateQuery() {
  const query = new URLSearchParams(activeFilters());
  if (scope.value !== "text") query.set("scope", scope.value);
  if (sort.value !== "relevance") query.set("sort", sort.value);
  if (input.value.trim()) query.set("q", input.value);
  const url = new URL(language.selectedOptions[0].dataset.path, location.origin);
  url.search = query;
  if (language.value !== locale) {
    location.assign(url);
    return;
  }
  if (location.href !== url.href) history.pushState(null, "", url);
  return search();
}

form.addEventListener("submit", (event) => {
  event.preventDefault();
  updateQuery();
});
const languageNames = new Intl.DisplayNames(["en"], { type: "language" });
for (const option of language.options) {
  const name = languageNames.of(option.value);
  const label = name === option.value ? option.value.toUpperCase() : name;
  option.textContent = "transcriptsOnly" in option.dataset ? label + " (transcripts only)" : label;
}
toggle.addEventListener("click", () => expandFilters(filters.hidden));
scope.addEventListener("change", () => {
  showFilters();
  updateQuery();
});
language.addEventListener("change", updateQuery);
sort.addEventListener("change", updateQuery);
filters.addEventListener("change", updateQuery);
more.addEventListener("click", () => current.expired ? search() : loadPage(current));
window.addEventListener("popstate", restoreQuery);
window.addEventListener("pageshow", (event) => {
  if (!event.persisted || results.getAttribute("aria-busy") === "true") restoreQuery();
});

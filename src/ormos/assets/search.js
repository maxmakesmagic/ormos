const input = document.querySelector("#query");
const advanced = document.querySelector("#advanced-search");
const fields = advanced.elements;
const language = document.querySelector("#search-language");
const sort = document.querySelector("#search-sort");
const view = document.querySelector("#search-view");
const edit = document.querySelector("#edit-search");
const cancel = document.querySelector("#search-cancel");
const status = document.querySelector("#search-status");
const results = document.querySelector("#search-results");
const more = document.querySelector("#search-more");
const locale = document.documentElement.lang.toLowerCase();
const filterOptions = new Map([...advanced.querySelectorAll("input[list], #search-year")].map((field) =>
  [field, [...(field.list || field).options]]
));
const columnLabels = new Map(Array.from(document.querySelectorAll("#search-column-options option"),
  (option) => [option.dataset.key, option.value]));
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

function showFields() {
  const scope = fields.kind.value || "text";
  fields.title.disabled = mediaLabels.has(scope);
  fields.title.parentElement.hidden = fields.title.disabled;
  for (const [field, options] of filterOptions) {
    const available = options.filter((option) =>
      !option.value || option.dataset.scopes.split(" ").includes(scope)
    );
    const value = field.value;
    (field.list || field).replaceChildren(...available);
    field.disabled = !available.some((option) => option.value);
    field.parentElement.hidden = field.disabled;
    field.value = available.some((option) => option.value === value) ? value : "";
  }
}

function filterOption(field, value) {
  if (!value) return;
  const options = [...(field.list || field).options];
  return options.find((option) =>
    option.dataset.key === value || option.dataset.aliases?.split(" ").includes(value)
  ) || options.find((option) => option.value.toLowerCase() === value.toLowerCase());
}

// Only an OR outside quotes, regexes and groups can separate a filter from a branch.
function hasTopLevelOr(text) {
  let depth = 0;
  const syntax = /"(?:[^"\\]|\\.)*"|\/(?:[^/\\]|\\.)*\/i?|[()]|(?<=^|[\s)])or(?=$|[\s(])/gi;
  for (const [token] of text.matchAll(syntax)) {
    if (token === "(") depth++;
    else if (token === ")") depth--;
    else if (depth === 0 && token.toLowerCase() === "or") return true;
  }
  return false;
}

function withKeywords(terms, keywords) {
  if (keywords.trim()) {
    terms.push(terms.length && hasTopLevelOr(keywords) ? "(" + keywords + ")" : keywords);
  }
  return terms.join(" ");
}

// The advanced form writes the same query that a reader can type into the header.
function buildQuery() {
  const terms = [];
  if (fields.kind.value) terms.push("kind:" + fields.kind.value);
  for (const field of [fields.title, fields.body, ...filterOptions.keys()]) {
    if (field.disabled || !field.value.trim()) continue;
    let value = field.value.trim();
    if (field.name === "event") value = filterOption(field, value)?.dataset.key || value;
    terms.push(field.name + ":" + (field.name === "year" ? value : JSON.stringify(value)));
  }
  if (language.value !== "en") terms.push("lang:" + language.value);
  return withKeywords(terms, fields.q.value.trim());
}

function fillForm(q) {
  advanced.reset();
  showFields();
  if (hasTopLevelOr(q)) {
    fields.q.value = q;
    return;
  }
  // Read just the literal fields the form writes. Keep regular expressions,
  // repeated fields and other hand-written syntax intact in Keywords.
  const prefix = /^(kind|title|body|author|column|year|event|lang):(?:"((?:[^"\\]|\\.)+)"|([a-z0-9-]+))(?=\s|$)/;
  const seen = new Set();
  let rest = q;
  while (rest) {
    const match = prefix.exec(rest);
    if (!match) break;
    const [, name, phrase, word] = match;
    const field = fields[name];
    if (!field || field.disabled || seen.has(name)) break;
    const value = phrase ? phrase.replace(/\\(["\\])/g, "$1") : word;
    if (name === "kind") {
      if (seen.size || ![...field].some((radio) => radio.value === value)) break;
      field.value = value;
      showFields();
    } else {
      if (field.options && ![...field.options].some((option) => option.value === value)) break;
      field.value = field.list ? filterOption(field, value)?.value || value : value;
    }
    seen.add(name);
    rest = rest.slice(match[0].length).trimStart();
  }
  fields.q.value = rest;
}

function showForm(open) {
  view.hidden = open;
  advanced.hidden = !open;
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
  const query = new URLSearchParams(location.search);
  sort.value = query.get("sort") || "relevance";
  if (!sort.value) sort.value = "relevance";

  // Older links stored the scope and directory slugs outside the query.
  const scope = ["article", "titles", "video", "podcast"].includes(query.get("scope"))
    ? query.get("scope") : "text";
  const terms = [];
  for (const [field, options] of filterOptions) {
    const key = query.get(field.name);
    if (!key) continue;
    const option = options.find((item) => item.dataset.scopes?.split(" ").includes(scope) &&
      ((item.dataset.key || item.value) === key || item.dataset.aliases?.split(" ").includes(key)));
    if (option) terms.push(field.name + ":" + JSON.stringify(option.dataset.key || option.value));
  }
  input.value = withKeywords(terms, query.get("q") || "");
  const request = { q: input.value, lang: locale, scope, sort: sort.value };
  current = { request, page: 0 };
  results.replaceChildren();
  results.setAttribute("aria-busy", "false");
  more.hidden = true;
  status.textContent = "";
  const empty = !request.q;
  sort.parentElement.hidden = empty;
  cancel.hidden = empty;
  showForm(empty);
  if (empty) fillForm("");
  else return loadPage(current);
}

const languageNames = new Intl.DisplayNames(["en"], { type: "language" });
for (const option of language.options) {
  if (option.value === "any") continue;
  const name = languageNames.of(option.value);
  const label = name === option.value ? option.value.toUpperCase() : name;
  option.textContent = "transcriptsOnly" in option.dataset ? label + " (transcripts only)" : label;
}
advanced.addEventListener("input", (event) => {
  if (event.target.name === "kind") showFields();
  input.value = buildQuery();
});
advanced.addEventListener("submit", (event) => {
  event.preventDefault();
  input.value = buildQuery();
  const url = new URL(language.selectedOptions[0].dataset.path, location.origin);
  url.searchParams.set("q", input.value);
  location.assign(url);
});
document.querySelector("#search-clear").addEventListener("click", () => {
  fillForm("");
  input.value = "";
  fields.q.focus();
});
edit.addEventListener("click", () => {
  fillForm(input.value);
  showForm(true);
  fields.q.focus();
});
cancel.addEventListener("click", () => {
  input.value = current.request.q;
  showForm(false);
  edit.focus();
});
sort.addEventListener("change", () => {
  const url = new URL(location.href);
  if (sort.value === "relevance") url.searchParams.delete("sort");
  else url.searchParams.set("sort", sort.value);
  if (location.href !== url.href) history.pushState(null, "", url);
  return search();
});
more.addEventListener("click", () => current.expired ? search() : loadPage(current));
window.addEventListener("popstate", search);
window.addEventListener("pageshow", (event) => {
  if (!event.persisted || !current || results.getAttribute("aria-busy") === "true") {
    return search();
  }
  // Back and Forward can restore the results with the next search still in the bar.
  if (!view.hidden) input.value = current.request.q;
});

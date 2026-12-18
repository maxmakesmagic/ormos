const form = document.querySelector("#search");
const input = document.querySelector("#query");
const scope = form.elements.namedItem("scope");
const language = document.querySelector("#search-language");
const sortControl = document.querySelector("#search-sort");
const sortLabel = sortControl?.parentElement;
const filterPanel = document.querySelector("#search-filters");
const filterInputs = [...(filterPanel?.querySelectorAll("select") || [])];
const status = document.querySelector("#search-status");
const results = document.querySelector("#search-results");

const pagingStatus = document.createElement("p");
pagingStatus.setAttribute("role", "status");
pagingStatus.hidden = true;
const more = document.createElement("button");
more.type = "button";
more.textContent = "Show more results";
more.hidden = true;
results.after(pagingStatus, more);

const batchSize = 25;
const resultTimeout = 15_000;
const locale = document.documentElement.lang.toLowerCase();
const engines = new Map();
const mediaLabels = new Map([["podcast", "Podcast"], ["video", "Video"]]);
const manifests = {
  articles: "/pagefind/shards.json",
  titles: "/pagefind/titles/shards.json",
  media: "/pagefind/media/shards.json",
};
const filterOptions = new Map(
  filterInputs.map((select) => [select, [...select.options]]),
);
const facetLabels = Object.fromEntries(
  [...filterOptions].map(([select, options]) => [
    select.name,
    new Map(options.map((option) => [option.value, option.textContent])),
  ]),
);
let searchVersion = 0;
let matches = [];
let processed = 0;
let unavailable = 0;
let orderRequest;

function excerpt(html) {
  const source = document.createElement("template");
  source.innerHTML = html;
  const summary = document.createElement("p");
  for (const node of source.content.childNodes) {
    if (node.nodeName === "MARK") {
      const highlighted = document.createElement("mark");
      highlighted.textContent = node.textContent;
      summary.append(highlighted);
    } else {
      summary.append(node.textContent || "");
    }
  }
  return summary;
}

function resultRow(documentResult, titlesOnly, date) {
  if (typeof documentResult?.url !== "string" || !documentResult.url.trim()) return null;
  const { url, meta, filters, excerpt: snippet } = documentResult;
  const destination = new URL(url, location.origin);
  if (destination.origin !== location.origin) return null;
  const item = document.createElement("li");
  const link = document.createElement("a");
  link.href = destination.pathname.replace(/\/index\.html$/, "/");
  const mediaLabel = mediaLabels.get(meta.kind);
  link.textContent = meta.title || mediaLabel || "Archived document";
  item.append(link);
  if (mediaLabel) {
    const label = document.createElement("span");
    label.className = "count";
    label.textContent = mediaLabel;
    item.append(" · ", label);
  }
  if (date !== undefined) {
    const publication = document.createElement(date ? "time" : "span");
    if (date) publication.dateTime = date;
    publication.className = "count";
    publication.textContent = date || "Undated";
    item.append(" · ", publication);
  }
  if (titlesOnly) {
    const details = ["author", "column", "year"].flatMap((field) =>
      (filters?.[field] || []).map((value) => facetLabels[field]?.get(value)).filter(Boolean)
    );
    if (details.length) {
      const byline = document.createElement("p");
      byline.className = "record-meta";
      byline.textContent = details.join(" · ");
      item.append(byline);
    }
  } else if (snippet) {
    item.append(excerpt(snippet));
  }
  return item;
}

async function loadResult(result) {
  const data = Promise.resolve()
    .then(() => result.data())
    .catch(() => result.data());
  let timeout;
  try {
    return await Promise.race([
      data,
      new Promise((_, reject) => {
        timeout = setTimeout(() => reject(new Error("Search result timed out")), resultTimeout);
      }),
    ]);
  } finally {
    clearTimeout(timeout);
  }
}

async function showMore(version) {
  if (version !== searchVersion || more.disabled || processed >= matches.length) return;
  const batch = matches.slice(processed, processed + batchSize);
  const titlesOnly = scope.value === "titles";
  more.disabled = true;
  try {
    const loaded = await Promise.allSettled(batch.map(async (result) =>
      resultRow(await loadResult(result), titlesOnly, result.date)
    ));
    if (version !== searchVersion) return;
    const rows = loaded.flatMap(({ status, value }) =>
      status === "fulfilled" && value ? [value] : []
    );
    const failed = batch.length - rows.length;
    results.append(...rows);
    processed += batch.length;
    unavailable += failed;
    status.textContent = `Showing ${(processed - unavailable).toLocaleString()} of ${matches.length.toLocaleString()} results.`;
    if (failed) {
      const label = unavailable === 1 ? "result" : "results";
      pagingStatus.hidden = false;
      pagingStatus.textContent = `${unavailable.toLocaleString()} ${label} could not load. Reload the page to retry.`;
    }
    more.hidden = processed >= matches.length;
  } finally {
    if (version === searchVersion) more.disabled = false;
  }
}

async function loadEngine(source) {
  const response = await fetch(manifests[source]);
  if (!response.ok) throw new Error("Search index unavailable");
  const shards = await response.json();
  const paths = shards[locale];
  if (!paths?.length) return null;
  const [primary, ...remaining] = paths;
  // Pagefind shares a WASM instance within a module. Isolate each source.
  const module = await import(`/pagefind/pagefind.js?index=${source}`);
  const instance = module.createInstance({ basePath: primary });
  await instance.init();
  await Promise.all(remaining.map((path) => instance.mergeIndex(path)));
  return instance;
}

function engineFor(source) {
  if (!engines.has(source)) {
    engines.set(source, loadEngine(source).catch((error) => {
      engines.delete(source);
      throw error;
    }));
  }
  return engines.get(source);
}

function loadSortKeys() {
  if (!orderRequest) {
    orderRequest = fetch(`/pagefind/order/${locale}.json`).then((response) => {
      if (!response.ok) throw new Error("Search sort index unavailable");
      return response.json();
    }).catch((error) => {
      orderRequest = null;
      throw error;
    });
  }
  return orderRequest;
}

async function sortMatches(results, order) {
  const keys = await loadSortKeys();
  const entries = results.map((result) => ({ result, key: keys[result.id] }));
  await Promise.all(entries.filter(({ key }) => !Array.isArray(key)).map(async (entry) => {
    const page = await loadResult(entry.result).catch(() => null);
    entry.key = entry.key?.[page?.url] || [page?.meta?.title || "Archived document", ""];
  }));
  const byDate = order === "newest" || order === "oldest";
  const dateDirection = order === "newest" ? -1 : 1;
  const titleDirection = order === "title-desc" ? -1 : 1;
  const collator = new Intl.Collator(locale, { sensitivity: "base", numeric: true });
  entries.sort((a, b) => {
    const [titleA, dateA] = a.key;
    const [titleB, dateB] = b.key;
    if (byDate && dateA !== dateB) {
      if (!dateA) return 1;
      if (!dateB) return -1;
      return (dateA < dateB ? -1 : 1) * dateDirection;
    }
    return collator.compare(titleA, titleB) * titleDirection;
  });
  return entries.map(({ result, key }) => {
    // Pagefind releases data callbacks when the original results are collected.
    if (byDate) result.date = key[1];
    return result;
  });
}

function activeFilters() {
  return Object.fromEntries(
    filterInputs
      .filter((select) => !select.disabled && select.value)
      .map((select) => [select.name, select.value]),
  );
}

function showFilters() {
  if (!filterPanel) return;
  for (const [select, options] of filterOptions) {
    const value = select.value;
    const available = options.filter((option) =>
      !option.value || (option.dataset.scopes || "titles").split(" ").includes(scope.value)
    );
    select.replaceChildren(...available);
    select.value = available.some((option) => option.value === value) ? value : "";
    select.disabled = available.length < 2;
    select.parentElement.hidden = select.disabled;
  }
  filterPanel.hidden = filterInputs.every((select) => select.disabled);
}

async function search() {
  const version = ++searchVersion;
  const term = input.value.trim();
  const selected = scope.value;
  const order = sortControl?.value || "relevance";
  const titlesOnly = selected === "titles";
  const filters = activeFilters();
  results.replaceChildren();
  more.hidden = true;
  more.disabled = false;
  pagingStatus.hidden = true;
  pagingStatus.textContent = "";
  matches = [];
  processed = 0;
  unavailable = 0;
  if (!term && !Object.keys(filters).length) {
    status.textContent = "";
    if (sortLabel) sortLabel.hidden = true;
    return;
  }
  status.textContent = "Searching…";
  try {
    const searchArticles = titlesOnly || selected === "text" || selected === "article";
    const mediaType = mediaLabels.has(selected) ? selected : null;
    const searchMedia = form.hasAttribute("data-media-search") && (selected === "text" || mediaType !== null);
    const [articles, media] = await Promise.all([
      searchArticles && engineFor(titlesOnly ? "titles" : "articles"),
      searchMedia && engineFor("media"),
    ]);
    if (version !== searchVersion) return;
    const mediaFilters = mediaType ? { ...filters, media: mediaType } : filters;
    const responses = await Promise.all([
      articles && articles.search(term || null, { filters }),
      media && media.search(term || null, { filters: mediaFilters }),
    ]);
    if (version !== searchVersion) return;
    let found = responses.flatMap((response) => response?.results || []);
    if (sortLabel) sortLabel.hidden = found.length === 0;
    if (order !== "relevance" && found.length) {
      found = await sortMatches(found, order);
    } else if (articles && media) {
      found.sort((a, b) => b.score - a.score);
    }
    if (version !== searchVersion) return;
    matches = found;
    if (matches.length) {
      await showMore(version);
    } else {
      status.textContent = titlesOnly ? "No matching articles." : "No matching documents.";
    }
  } catch {
    if (version === searchVersion) status.textContent = "Search could not load. Please retry.";
  }
}

function restoreQuery() {
  const query = new URLSearchParams(location.search);
  // Keep saved searches filtered after a column or author moves.
  if (query.get("author") === "alli-medwin-da9174fd") query.set("author", "alli-steele-7c90cb62");
  if (query.get("column") === "mtgo-articles") query.set("column", "magiconline");
  input.value = query.get("q") || "";
  const selected = query.get("scope");
  scope.value = [...scope.options].some((option) => option.value === selected) ? selected : "text";
  if (sortControl) {
    const order = query.get("sort");
    sortControl.value = [...sortControl.options].some((option) => option.value === order)
      ? order : "relevance";
  }
  language.value = locale;
  showFilters();
  for (const select of filterInputs) {
    const value = query.get(select.name);
    select.value = [...select.options].some((option) => option.value === value) ? value : "";
  }
  search();
}

function updateQuery() {
  const local = language.value === locale;
  const query = new URLSearchParams(activeFilters());
  if (scope.value !== "text") query.set("scope", scope.value);
  if (sortControl && sortControl.value !== "relevance") query.set("sort", sortControl.value);
  const term = input.value.trim();
  if (term) query.set("q", term);
  const url = new URL(language.selectedOptions[0].dataset.path, location.origin);
  url.search = query;
  if (!local) {
    location.assign(url);
    return;
  }
  if (location.href !== url.href) history.pushState(null, "", url);
  search();
}

form.addEventListener("submit", (event) => {
  event.preventDefault();
  updateQuery();
});
const languageNames = new Intl.DisplayNames(["en"], { type: "language" });
for (const option of language.options) {
  const name = languageNames.of(option.value);
  if (name !== option.value) option.textContent = name;
}
scope.addEventListener("change", () => {
  showFilters();
  updateQuery();
});
language.addEventListener("change", updateQuery);
sortControl?.addEventListener("change", updateQuery);
filterPanel?.addEventListener("change", updateQuery);
more.addEventListener("click", () => showMore(searchVersion));
window.addEventListener("popstate", restoreQuery);
window.addEventListener("pageshow", restoreQuery);

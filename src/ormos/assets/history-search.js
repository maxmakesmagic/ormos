(() => {
  const root = document.getElementById("history-search");
  const series = root.dataset.series;
  root.setAttribute("role", "search");
  root.innerHTML = `
    <label for="card-query">Search the tables</label>
    <div class="search-input">
      <input id="card-query" type="search" placeholder="Card name, set code or treatment" autocomplete="off">
      <button type="button" id="clear-query" hidden>Clear</button>
    </div>
    <div id="table-filters" hidden>
      <select id="table-year" aria-label="Year"><option value="">All years</option></select>
      <select id="table-scope" aria-label="Table type">
        <option value="">All tables</option>
        <option value="lists">Lists and odds</option>
        <option value="changes">Change lists</option>
        <option value="news">Announcements</option>
      </select>
    </div>
    <p id="match-count" role="status"></p>
    <ol id="matches"></ol>
    <button type="button" id="more-results" hidden>Show more</button>`;

  const query = root.querySelector("#card-query");
  const clear = root.querySelector("#clear-query");
  const filters = root.querySelector("#table-filters");
  const year = root.querySelector("#table-year");
  const scope = root.querySelector("#table-scope");
  if (root.dataset.placeholder) query.placeholder = root.dataset.placeholder;
  const count = root.querySelector("#match-count");
  const list = root.querySelector("#matches");
  const more = root.querySelector("#more-results");

  function normalize(text) {
    return text.normalize("NFD").replace(/\p{M}/gu, "").toLowerCase()
      .replaceAll("’", "'").replaceAll("æ", "ae").replace(/\s+/g, " ").trim();
  }

  async function loadTables() {
    const response = await fetch(`/assets/${series}/tables.json`);
    if (!response.ok) throw new Error("Table search unavailable");
    const tables = await response.json();
    scope.hidden = new Set(tables.map(table => table.type)).size < 2;
    const years = new Set();
    for (const table of tables) {
      table.year = table.date.slice(0, 4);
      years.add(table.year);
      table.text = table.rows.map(row => normalize(row.join(" ")));
    }
    for (const value of [...years].sort()) year.add(new Option(value, value));
    return tables;
  }

  let tables;
  let loading = false;
  let results = [];
  function showMore() {
    const end = Math.min(list.childElementCount + 40, results.length);
    for (let n = list.childElementCount; n < end; n++) {
      const [table, i] = results[n];
      const result = document.createElement("li");
      const link = document.createElement("a");
      link.href = `${table.url}-${i}`;
      link.textContent = table.label;
      const values = document.createElement("p");
      values.textContent = table.rows[i].map((value, index) => {
        const header = table.header && table.rows[0][index];
        if (index === 0) return value;
        return `${header || `Column ${index + 1}`}: ${value || "—"}`;
      }).join(" · ");
      const category = table.type === "news" ? "Announcement · " : "";
      result.append(link, ` · ${category}${table.heading}`, values);
      list.append(result);
    }
    count.textContent = results.length
      ? `Showing ${end} of ${results.length} matching ${results.length === 1 ? "row" : "rows"}.`
      : "No matching rows. Try a shorter name or a different year.";
    more.hidden = end === results.length;
  }

  async function search() {
    const term = normalize(query.value);
    results = [];
    list.replaceChildren();
    count.textContent = "";
    clear.hidden = filters.hidden = !term;
    more.hidden = true;
    if (!term) return;
    // Load the index only when a reader starts searching.
    if (!tables) {
      count.textContent = "Loading tables…";
      if (loading) return;
      loading = true;
      try {
        tables = await loadTables();
      } catch {
        if (query.value) count.textContent = "Could not load the tables. Edit the query to try again.";
        return;
      } finally {
        loading = false;
      }
      // Use the current query, even if it changed while the download ran.
      return search();
    }
    for (const table of tables) {
      if (year.value && year.value !== table.year) continue;
      if (scope.value && scope.value !== table.type) continue;
      for (let i = Number(table.header); i < table.text.length; i++) {
        if (table.text[i].includes(term)) results.push([table, i]);
      }
    }
    showMore();
  }

  query.addEventListener("input", search);
  year.addEventListener("change", search);
  scope.addEventListener("change", search);
  more.addEventListener("click", showMore);
  clear.addEventListener("click", () => {
    query.value = scope.value = year.value = "";
    search();
    query.focus();
  });
  window.addEventListener("pageshow", search);
})();

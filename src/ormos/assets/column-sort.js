const collator = new Intl.Collator(document.documentElement.lang || undefined, {
  numeric: true,
  sensitivity: "base",
});

function numericValues(values) {
  const numbers = [];
  let unit;
  for (const { value } of values) {
    const match = value && /^([$€£]?)([+−-]?(?:\d{1,3}(?:,\d{3})+|\d+)(?:\.\d+)?)(%?)$/.exec(value);
    if (value && !match) return null;
    if (match) {
      const kind = match[1] + match[3];
      if (unit !== undefined && unit !== kind) return null;
      unit = kind;
    }
    numbers.push(match ? Number(match[2].replaceAll(",", "").replace("−", "-")) : 0);
  }
  return numbers;
}

function bindSort(body, rows, columns, status, article = false) {
  for (const { button, cells } of columns) {
    const header = button.closest("th");
    button.addEventListener("click", () => {
      const ascending = header.getAttribute("aria-sort") !== "ascending";
      const values = rows.map((row, index) => {
        const cell = cells[index];
        const text = cell.dataset.sortValue ?? cell.textContent.trim();
        const value = article && /^[–—-]$/.test(text) ? "" : text;
        return { row, index, value };
      });
      const numbers = article ? numericValues(values) : null;

      values.sort((first, second) => {
        const missing = Number(!first.value) - Number(!second.value);
        if (missing) return missing;
        const comparison = numbers
          ? numbers[first.index] - numbers[second.index]
          : collator.compare(first.value, second.value);
        return (ascending ? comparison : -comparison) || first.index - second.index;
      });

      for (const column of columns) column.button.closest("th").removeAttribute("aria-sort");
      header.setAttribute("aria-sort", ascending ? "ascending" : "descending");
      body.append(...values.map(({ row }) => row));
      status.textContent = !article && button.dataset.sortKey === "date"
        ? `Sorted by publication date, ${ascending ? "earliest" : "latest"} first.`
        : `Sorted by ${article ? button.dataset.sortKey : button.textContent.trim().toLowerCase()}, ${ascending ? "ascending" : "descending"}.`;
    });
  }
}

for (const section of document.querySelectorAll("[data-column-table]")) {
  const table = section.querySelector("table");
  const body = table.tBodies[0];
  const rows = [...body.rows];
  const scope = section.querySelector("[data-sort-scope]");
  if (scope) scope.hidden = false;

  const columns = [...table.querySelectorAll("[data-sort-key]")].map((button) => {
    const header = button.closest("th");
    header.querySelector("[data-sort-label]").hidden = true;
    button.hidden = false;
    return { button, cells: rows.map((row) => row.cells[header.cellIndex]) };
  });
  bindSort(body, rows, columns, section.querySelector("[data-sort-status]"));
}

function gridCells(row) {
  return [...row.cells].flatMap((cell) =>
    cell.colSpan === 1 ? [cell] : Array(cell.colSpan).fill(null)
  );
}

function isLegacyHeader(cell) {
  const bold = cell.querySelector("b, strong");
  return bold && bold.textContent.trim() === cell.textContent.trim();
}

function articleSortButton(cell) {
  const label = cell.textContent.trim();
  let header = cell;
  if (cell.tagName === "TD") {
    header = document.createElement("th");
    for (const { name, value } of cell.attributes) header.setAttribute(name, value);
    header.scope = "col";
    header.append(...cell.childNodes);
    cell.replaceWith(header);
  }

  const button = document.createElement("button");
  button.type = "button";
  button.dataset.sortKey = label;
  button.setAttribute("aria-label", `Sort by ${label}`);
  if (header.querySelector("a[href], [tabindex]")) {
    button.classList.add("sort-icon");
  } else {
    button.append(...header.childNodes);
  }
  const indicator = document.createElement("span");
  indicator.className = "sort-indicator";
  indicator.setAttribute("aria-hidden", "true");
  button.append(indicator);
  header.append(button);
  return button;
}

for (const table of document.querySelectorAll(".article-body table")) {
  if (table.parentElement.closest("table, [data-column-table], [data-deck]")
    || table.querySelector("table, button, [data-sort-key], [aria-sort]")) continue;
  if (table.tBodies.length !== 1 || (table.tHead && table.tHead.rows.length !== 1)) continue;

  const [body] = table.tBodies;
  const rows = [...body.rows];
  const heading = table.tHead?.rows[0] ?? rows.shift();
  if (!heading || heading.cells.length < 2 || rows.length < 2) continue;
  if (!table.tHead && ![...heading.cells].every((cell) =>
    cell.tagName === "TH" || isLegacyHeader(cell) || (
      !cell.textContent.trim() && !cell.querySelector("img")
    )
  )) continue;
  if ([heading, ...rows].some((row) => [...row.cells].some((cell) =>
    cell.rowSpan !== 1 || cell.scope === "rowgroup"
  ))) continue;
  if (rows.some((row) => [...row.cells].every((cell) =>
    cell.tagName === "TH" || isLegacyHeader(cell)
  ))) continue;

  const headings = gridCells(heading);
  const grid = rows.map(gridCells);
  if (grid.some((row) => row.length !== headings.length)) continue;
  const columns = [];
  for (const [index, header] of headings.entries()) {
    if (!header?.textContent.trim()) continue;
    const cells = grid.map((row) => row[index]);
    if (cells.some((cell) => !cell)) continue;
    columns.push({ button: articleSortButton(header), cells });
  }
  if (!columns.length) continue;

  table.classList.add("article-sortable");
  const status = document.createElement("p");
  status.className = "visually-hidden";
  status.setAttribute("role", "status");
  table.after(status);
  bindSort(body, rows, columns, status, true);
}

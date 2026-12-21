const controls = document.querySelector(".product-tools");
const search = controls.querySelector("input");
const type = controls.querySelector("select");
const minisite = controls.querySelector('input[type="checkbox"]');
const count = controls.querySelector("output");
const years = [...document.querySelectorAll(".product-years a")];

function normalize(text) {
  return text.toLowerCase().normalize("NFD").replace(/[\u0300-\u036f'’:,]/g, "");
}

const sections = years.map(link => ({
  link,
  section: document.querySelector(link.hash),
  rows: [...document.querySelectorAll(link.hash + " li")].map(row => ({
    row,
    codes: row.dataset.code.toLowerCase().split(" / "),
    text: normalize(link.textContent + " " + row.textContent),
  })),
}));

function filterProducts() {
  const terms = normalize(search.value).trim().split(/\s+/);
  const code = terms.length === 1 && terms[0]
    && sections.some(section => section.rows.some(row => row.codes.includes(terms[0])));
  let visible = 0;
  for (const { link, section, rows } of sections) {
    const before = visible;
    for (const { row, text, codes } of rows) {
      row.hidden = (type.value && type.value !== row.dataset.category)
        || (minisite.checked && row.dataset.minisite !== "1")
        || !(code ? codes.includes(terms[0]) : terms.every(term => text.includes(term)));
      if (!row.hidden) visible++;
    }
    link.hidden = section.hidden = before === visible;
  }
  count.textContent = visible === 1 ? "1 release" : visible + " releases";
}

controls.hidden = false;
search.addEventListener("input", filterProducts);
type.addEventListener("change", filterProducts);
minisite.addEventListener("change", filterProducts);
filterProducts();

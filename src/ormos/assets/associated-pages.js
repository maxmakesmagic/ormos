const article = document.querySelector("[data-associated-pages]");
const startLink = article?.querySelector("a[data-random-branch]");

if (startLink) {
  const pages = JSON.parse(article.dataset.associatedPages);
  const chooseBranch = () => {
    startLink.href = pages[Math.floor(Math.random() * pages.length)];
  };
  chooseBranch();
  window.addEventListener("pageshow", (event) => {
    if (event.persisted) chooseBranch();
  });
}

// Keep each page in the article so it can be linked, searched and read without JS.
for (const book of document.querySelectorAll(".article-body .random-pages")) {
  const cover = book.querySelector("figure a");
  const all = book.querySelector(":scope > p > a");
  const pages = [...book.querySelectorAll("section[id][data-draws]")];
  if (!cover || !all || !pages.length) continue;

  // Each number is a turn that can draw this page. Repeating a number gives
  // the page another chance on that turn. Later turns reuse the last draw.
  const draws = new Map();
  for (const page of pages) {
    for (const turn of page.dataset.draws.split(" ")) {
      if (!draws.has(turn)) draws.set(turn, []);
      draws.get(turn).push(page);
    }
  }
  const pools = [...draws.keys()].sort((a, b) => a - b).map(turn => draws.get(turn));
  let index = 0;

  function show(target) {
    for (const page of pages) {
      if (target === page || target === page.parentElement) page.removeAttribute("hidden");
      else page.setAttribute("hidden", "until-found");
    }
  }

  function fromAddress() {
    show(document.getElementById(location.hash.slice(1)));
  }

  const turn = document.createElement("button");
  turn.textContent = "Turn to a random page";
  all.before(turn);
  cover.setAttribute("aria-label", turn.textContent);
  function openPage() {
    const pool = pools[index];
    index = Math.min(index + 1, pools.length - 1);
    const page = pool[Math.floor(Math.random() * pool.length)];
    if (location.hash !== "#" + page.id) history.pushState(null, "", "#" + page.id);
    show(page);
    page.tabIndex = -1;
    page.focus({ preventScroll: true });
    turn.parentElement.scrollIntoView({ block: "start" });
  }

  cover.addEventListener("click", event => {
    if (event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
    event.preventDefault();
    openPage();
  });
  turn.addEventListener("click", openPage);
  for (const page of pages) page.addEventListener("beforematch", () => show(page));
  window.addEventListener("hashchange", fromAddress);
  fromAddress();
}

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

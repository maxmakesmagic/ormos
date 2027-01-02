// Plain links still reach every answer if JavaScript is unavailable.
for (const article of document.querySelectorAll(".article-body")) {
  const panels = new Map();
  for (const panel of article.querySelectorAll("div[data-reveal][id]")) {
    panels.set(panel.id, panel);
    panel.hidden = panel.dataset.reveal === "closed";
  }

  function group(ids = "") {
    return ids.split(" ").map(id => panels.get(id)).filter(Boolean);
  }

  const controls = [];
  for (const link of article.querySelectorAll('a[href^="#"]')) {
    const target = panels.get(link.hash.slice(1));
    if (!target) continue;
    const hide = group(link.dataset.hide);
    const show = hide.includes(target) ? [] : [target, ...group(link.dataset.show)];
    const toggle = !hide.length && show.length === 1;
    controls.push({ link, target, show, hide, toggle });
  }

  function update() {
    for (const { link, show } of controls) {
      if (show.length) link.setAttribute("aria-expanded", String(show.every(p => !p.hidden)));
    }
  }

  for (const { link, target, show, hide, toggle } of controls) {
    link.setAttribute("role", "button");
    link.setAttribute("aria-controls", [...show, ...hide].map(p => p.id).join(" "));
    link.addEventListener("keydown", event => {
      if (event.key === " ") {
        event.preventDefault();
        if (!event.repeat) link.click();
      }
    });
    link.addEventListener("click", event => {
      event.preventDefault();
      for (const panel of hide) panel.hidden = true;
      for (const panel of show) panel.hidden = toggle && !panel.hidden;
      update();

      // Turning a page or closing a footnote can hide the focused control.
      if (link.closest("[hidden]")) {
        // Match a single footnote to its number and "Hide all" to "Show all".
        const next = target.hidden
          ? controls.find(c =>
              c.show.length === hide.length &&
              c.show.includes(target) &&
              !c.link.closest("[hidden]")
            )?.link
          : target;
        if (!next) return;
        if (next === target) next.tabIndex = -1;
        next.focus({ preventScroll: true });
        next.scrollIntoView({ block: "nearest" });
      } else if (!target.hidden) {
        const rect = target.getBoundingClientRect();
        if (rect.top >= innerHeight || rect.bottom <= 0) {
          target.scrollIntoView({ block: "start" });
        }
      }
    });
  }
  update();
}

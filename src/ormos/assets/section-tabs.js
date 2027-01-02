// Keep the links and all sections readable when scripts are disabled.
for (const list of document.querySelectorAll(".article-body .archive-tabs")) {
  const tabs = [...list.querySelectorAll(':scope > a[href^="#"]')];
  const panels = tabs.map(tab => document.getElementById(tab.hash.slice(1)));
  if (tabs.length < 2 || new Set(panels).size !== tabs.length ||
      !panels.every(panel => panel?.matches("section") && panel.parentNode === list.parentNode)) continue;

  function select(index) {
    tabs.forEach((tab, i) => {
      tab.setAttribute("aria-selected", String(i === index));
      tab.tabIndex = i === index ? 0 : -1;
      if (i === index) panels[i].removeAttribute("hidden");
      else panels[i].setAttribute("hidden", "until-found");
    });
  }

  function fromAddress() {
    const target = document.getElementById(location.hash.slice(1));
    const index = panels.findIndex(panel => panel.contains(target));
    select(Math.max(0, index));
  }

  list.setAttribute("role", "tablist");
  list.setAttribute("aria-label", document.title);
  tabs.forEach((tab, i) => {
    const panel = panels[i];
    tab.id = "tab-" + panel.id;
    tab.setAttribute("role", "tab");
    tab.setAttribute("aria-controls", panel.id);
    panel.tabIndex = 0;
    panel.setAttribute("role", "tabpanel");
    panel.setAttribute("aria-labelledby", tab.id);
    panel.addEventListener("beforematch", () => select(i));
    tab.addEventListener("click", event => {
      if (event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
      event.preventDefault();
      if (location.hash !== tab.hash) history.pushState(null, "", tab.hash);
      select(i);
    });
    tab.addEventListener("keydown", event => {
      let next;
      switch (event.key) {
        case "ArrowRight": next = (i + 1) % tabs.length; break;
        case "ArrowLeft": next = (i + tabs.length - 1) % tabs.length; break;
        case "Home": next = 0; break;
        case "End": next = tabs.length - 1; break;
        case " ": next = i; break;
        default: return;
      }
      event.preventDefault();
      tabs[next].focus();
      tabs[next].click();
    });
  });
  fromAddress();
  window.addEventListener("hashchange", fromAddress);
}

// Without JavaScript the map and all eight notes follow the text.
const panel = document.querySelector("#notes");
const help = document.querySelector("#note-help");
const sections = [...panel.querySelectorAll("section")];
const links = document.querySelectorAll('#history a[href^="#"]');
const close = document.createElement("button");
close.textContent = "Close";
close.type = "button";
panel.prepend(close);
panel.setAttribute("aria-live", "polite");
let opener;

function showNote(hash) {
  const current = sections.find(section => "#" + section.id === hash);
  for (const section of sections) section.hidden = section !== current;
  help.hidden = Boolean(current);
  close.hidden = !current;
  panel.hidden = !current && hash !== "#notes";
  panel.scrollTop = 0;
  for (const link of links) {
    link.setAttribute("aria-expanded", String(link.hash === hash));
  }
}

for (const link of links) {
  link.setAttribute("aria-controls", link.hash.slice(1));
  link.addEventListener("click", event => {
    if (event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
    event.preventDefault();
    opener = link;
    // Keep the reader's place in the main column when the note changes.
    history.replaceState(null, "", link.hash);
    showNote(link.hash);
  });
}

function dismiss() {
  history.replaceState(null, "", location.pathname + location.search);
  showNote("");
  opener?.focus({preventScroll: true});
}

close.addEventListener("click", dismiss);
document.addEventListener("keydown", event => {
  if (event.key === "Escape" && !panel.hidden) dismiss();
});
window.addEventListener("hashchange", () => showNote(location.hash));
showNote(location.hash || "#notes");

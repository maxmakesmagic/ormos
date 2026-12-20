// The article opened a named, 1026 × 802 window. Leave the links usable if
// the browser blocks popups or the reader chooses a different destination.
for (const link of document.querySelectorAll('.article-body a[href^="/sealed-deck-builder/"]')) {
  link.addEventListener("click", (event) => {
    if (event.button || event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
    const builder = window.open(link.href, "sdb", "popup,width=1026,height=802");
    if (builder) {
      event.preventDefault();
      builder.focus();
    }
  });
}

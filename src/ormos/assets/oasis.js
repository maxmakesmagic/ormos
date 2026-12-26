// A note or a side story can have several referring chapters. Keep the
// printed link as a fallback for bookmarks and browsers without a referrer.
const back = document.querySelector("#back");
if (back && document.referrer) {
  const from = new URL(document.referrer);
  const root = document.querySelector(".oasis").dataset.root;
  if (from.origin === location.origin && from.pathname !== location.pathname &&
      (from.pathname === root || from.pathname.startsWith(root + "/"))) {
    back.href = from.href;
    back.addEventListener("click", event => {
      if (event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
      if (window.navigation?.canGoBack ?? history.length > 1) {
        event.preventDefault();
        history.back();
      }
    });
  }
}

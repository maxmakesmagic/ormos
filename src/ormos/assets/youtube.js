// Build the frame from the ID, never from archived HTML or a supplied frame URL.
function playerUrl(link) {
  if (link.origin !== "https://www.youtube.com") return;
  const url = new URL(link.href);
  const video = url.searchParams.get("v");
  const list = url.searchParams.get("list");
  const start = url.searchParams.get("t");
  if (list !== null && !/^[\w-]+$/.test(list)) return;
  if (start !== null && !/^\d+$/.test(start)) return;
  if (url.pathname === "/watch") {
    if (!video || !/^[\w-]{11}$/.test(video)) return;
  } else if (url.pathname !== "/playlist" || !list || video !== null) return;

  const src = new URL("https://www.youtube-nocookie.com/embed/" + (video || "videoseries"));
  if (list) src.searchParams.set("list", list);
  if (start) src.searchParams.set("start", start);
  src.searchParams.set("autoplay", "1");
  return src;
}

for (const link of document.querySelectorAll("a.youtube-video[href]")) {
  const src = playerUrl(link);
  if (!src) continue;

  const player = document.createElement("span");
  player.className = "youtube-player";
  const play = document.createElement("button");
  play.type = "button";
  play.textContent = "Play";
  play.setAttribute("aria-label", "Play " + link.textContent);
  link.replaceWith(player);
  player.append(play, link);

  // Keep the direct link usable if YouTube blocks playback on other sites.
  play.addEventListener("click", () => {
    const frame = document.createElement("iframe");
    frame.title = link.textContent;
    frame.allow = "autoplay; encrypted-media; picture-in-picture";
    frame.allowFullscreen = true;
    frame.referrerPolicy = "strict-origin-when-cross-origin";
    frame.src = src;
    play.replaceWith(frame);
    frame.focus();
  });
}

// The original hotspot.js had a summary, an expanded report and a way to
// cycle through several updates at the same spot.
const modal = document.getElementById("land-overlay");
const details = modal.querySelector(".details");
const titleCase = name => name[0].toUpperCase() + name.slice(1);
const template = id => document.getElementById(id).content.cloneNode(true);

function element(tag, text = "", className = "") {
  const node = document.createElement(tag);
  node.textContent = text;
  node.className = className;
  return node;
}

function link(label, url) {
  const a = element("a", label);
  a.href = url;
  return a;
}

function action(label, run) {
  const button = element("button", label);
  button.addEventListener("click", run);
  return button;
}

function begin(layout, title, subtitle) {
  modal.className = layout;
  const heading = element("h2", title);
  heading.id = "entry-title";
  details.replaceChildren();
  if (subtitle) details.append(element("p", subtitle, "eyebrow"));
  details.append(heading);
}

function present() {
  if (!modal.open) modal.showModal();
  modal.scrollTop = 0;
  modal.querySelector(".pop-close").focus({ preventScroll: true });
}

export function showSecret() {
  begin("teaser", "A hidden image");
  details.append(template("teaser"));
  present();
}

export function showInfo(land) {
  begin("info", "Explore the lands of Mirrodin", "About this reconstruction");
  const credit = element("p");
  credit.append(link(titleCase(land.name), land.src), " by " + land.artist);
  details.append(credit, template("map-info"));
  present();
}

export function showIndex(land, entries, choose) {
  begin("index-pop", titleCase(land.name), "Map index");
  const list = element("ul");
  for (const marker of land.markers) {
    for (const row of entries(marker)) {
      const item = element("li");
      const button = action(row.title, () => choose(marker, row));
      button.append(element("small", row.faction || row.kind));
      item.append(button);
      list.append(item);
    }
  }
  details.append(list);
  present();
}

// The Mirran Orb searched Phyrexian cards, and vice versa. Counts use the
// names, type lines, rules and artist credits on watermarked Mirrodin Besieged
// cards from Scryfall. Count apostrophes and hyphens within words.
function orb(faction) {
  const panel = template("orb");
  const form = panel.querySelector("form");
  const input = form.querySelector("input");
  const side = form.querySelector("select");
  const output = form.querySelector("output");
  side.value = faction === "Phyrexian" ? "M" : "P";
  form.oninput = () => { output.textContent = ""; };
  form.onsubmit = async event => {
    event.preventDefault();
    try {
      const response = await fetch("/assets/mirrodin-words.json");
      const words = await response.json();
      const query = input.value.trim().toLowerCase();
      const counts = words[side.value];
      const count = Object.hasOwn(counts, query) ? counts[query] : 0;
      output.textContent = count + (count === 1 ? " occurrence in " : " occurrences in ") + side.selectedOptions[0].text;
    } catch {
      output.textContent = "Couldn’t load the word counts.";
    }
  };
  return panel;
}

// Read the archived transcription from its own page so corrections stay in sync.
// Only append text. The full-page link remains usable if the request fails.
async function transcript(page, target, full, source) {
  try {
    const response = await fetch(page);
    if (!response.ok) throw new Error("Report unavailable");
    const doc = new DOMParser().parseFromString(await response.text(), "text/html");
    const paragraphs = Array.from(doc.querySelectorAll('.article-body [id^="post-"] p'), p => p.textContent);
    if (!paragraphs.length) throw new Error("Empty report");
    if (full) {
      target.replaceChildren(...paragraphs.map(text => element("p", text)));
      const credit = doc.querySelector(".byline .transcriber")?.textContent;
      if (credit) source.prepend(credit + " · ");
    } else {
      const text = paragraphs.join(" ");
      target.textContent = text.length > 154 ? text.slice(0, 154).replace(/\s+\S*$/, "") + "…" : text;
    }
  } catch {
    target.replaceChildren(link("Open the report on its own page", page));
  }
}

export function showEntry(marker, entries, entry, expanded, faction, change) {
  const full = expanded && entry.page;
  const art = entry.image || entry.wallpapers?.[0].image;
  const code = /^[WUBRG]\d+$/.test(marker.key) ? marker.key : "";
  const subtitle = [entry.faction, entry.kind, code].filter(Boolean).join(" · ");
  begin(full ? "story" : art ? "illustrated" : "textual", entry.title, subtitle);

  const links = element("div", "", "pop-links");
  const source = element("div", "", "pop-source");
  source.append(link(entry.source_label || "Wizards update", entry.source));
  if (art && !full) {
    const preview = link("", art);
    preview.className = "pop-picture";
    const picture = element("picture");
    if (entry.thumbnail) {
      // Wizards cropped a detail of each sketch for the desktop hexagon.
      const thumbnail = element("source");
      thumbnail.media = "(width >= 930px) and (height >= 490px)";
      thumbnail.srcset = entry.thumbnail;
      picture.append(thumbnail);
    }
    const image = new Image();
    if (entry.kind === "Card scan") image.className = "card-scan";
    image.alt = entry.artist ? entry.title + " by " + entry.artist : entry.title;
    picture.append(image);
    image.src = art;
    preview.append(picture);
    details.append(preview);
  }
  if (entry.description) details.append(element("p", entry.description));
  if (code === "R2") {
    details.append(orb(faction));
  }
  if (entry.page) {
    const text = element(full ? "div" : "p", "Loading report…", full ? "reading" : "sample");
    if (full) text.tabIndex = 0;
    details.append(text);
    transcript(entry.page, text, full, source);
    links.append(action(full ? "Back to summary" : "Read report", () => change(entry, !full)));
    if (full) links.append(link("Full page", entry.page));
  } else if (art && entry.artist) {
    details.append(element("p", "Art by " + entry.artist, "artist"));
  }
  if (art && !full) {
    if (entry.wallpapers) {
      for (const { size, image } of entry.wallpapers) links.append(link(size, image));
    } else {
      const label = { "Wallpaper": "Open wallpaper", "Concept art": "Open sketch", "Card scan": "Open card" };
      links.append(link(label[entry.kind] || "Open card art", art));
    }
  }
  if (links.childElementCount) details.append(links);

  if (entries.length > 1 && !full) {
    const i = entries.indexOf(entry);
    const controls = element("div", "", "cycle");
    controls.append(
      action("‹ Previous", () => change(entries.at(i - 1), false)),
      element("span", (i + 1) + " / " + entries.length),
      action("Next ›", () => change(entries[(i + 1) % entries.length], false))
    );
    source.append(controls);
  }
  details.append(source);
  present();
}

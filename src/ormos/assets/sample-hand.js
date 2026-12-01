function sampleHand(cards, size) {
  const remaining = cards.map((card) => card.quantity);
  let total = remaining.reduce((sum, quantity) => sum + quantity, 0);
  const hand = [];

  for (let draw = 0; draw < size; draw++) {
    let ticket = Math.floor(Math.random() * total);
    let index = 0;
    while (ticket >= remaining[index]) {
      ticket -= remaining[index];
      index++;
    }
    hand.push(cards[index]);
    remaining[index]--;
    total--;
  }

  return hand;
}

function handItem(card) {
  const item = document.createElement("li");
  const label = document.createElement(card.href ? "a" : "span");
  if (card.href) label.href = card.href;
  if (card.image) {
    const image = document.createElement("img");
    image.alt = "";
    image.width = 488;
    image.height = 680;
    image.decoding = "async";
    image.addEventListener("error", () => image.remove(), { once: true });
    image.src = card.image;
    label.append(image);
  }
  const name = document.createElement("span");
  name.textContent = card.name;
  label.append(name);
  item.append(label);
  return item;
}

for (const deck of document.querySelectorAll("[data-deck]")) {
  const lists = deck.querySelector(".archive-deck-lists");
  const handSize = 7;
  const cards = [...deck.querySelectorAll("[data-deck-main] [data-quantity]")].map(
    (row) => {
      const label = row.querySelector(".archive-deck-card-name");
      const link = row.querySelector("a[href]");
      return {
        quantity: Number(row.dataset.quantity),
        name: label?.textContent.trim() ?? "",
        href: link?.href,
        image: link?.dataset.cardImage,
      };
    },
  );
  const total = cards.reduce((sum, card) => sum + card.quantity, 0);
  if (
    !lists ||
    !Number.isSafeInteger(total) ||
    total < handSize ||
    cards.some(({ name, quantity }) => !name || !Number.isSafeInteger(quantity) || quantity < 1)
  ) {
    continue;
  }

  const panel = document.createElement("div");
  panel.className = "archive-sample-hand";
  panel.setAttribute("data-sample-hand", "");

  const button = document.createElement("button");
  button.type = "button";
  button.textContent = "Sample hand";

  const results = document.createElement("ol");
  results.setAttribute("role", "list");
  results.setAttribute("aria-label", "Sample hand");
  results.hidden = true;

  const status = document.createElement("p");
  status.className = "visually-hidden";
  status.setAttribute("role", "status");

  panel.append(button, results, status);
  lists.before(panel);

  button.addEventListener("click", () => {
    const hand = sampleHand(cards, handSize);
    results.replaceChildren(...hand.map(handItem));
    results.hidden = false;
    button.textContent = "Deal another hand";
    status.textContent = `Sample hand: ${hand.map((card) => card.name).join(", ")}.`;
  });
}

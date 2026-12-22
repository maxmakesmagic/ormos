function play(puzzle) {
  const grid = puzzle.querySelector(".crossword-grid");
  const cells = [...grid.querySelectorAll("[data-across]")];
  const prompt = puzzle.querySelector(".crossword-prompt");
  const progress = puzzle.querySelector(".crossword-progress");
  const status = puzzle.querySelector("[role=status]");
  const reward = puzzle.querySelector(".crossword-board details");
  const modes = puzzle.querySelector(".crossword-directions");
  const clues = [];
  const key = "ormos:crossword:" + location.pathname.replace(/\/$/, "");
  let direction = "across";
  let active = cells[0];
  let current;
  let saved = "";

  try {
    const value = localStorage.getItem(key);
    if (value?.length === cells.length && /^[A-Z.]+$/.test(value)) saved = value;
  } catch {
    // Storage is optional, including in private windows.
  }

  function letters() {
    return cells.map(cell => cell.querySelector("input").value || ".").join("");
  }

  function update(save) {
    const entry = letters();
    const filled = entry.replaceAll(".", "").length;
    const counter = progress.querySelector("span");
    counter.textContent = filled + " of " + cells.length + " filled";
    puzzle.querySelector(".crossword-clear").disabled = !filled;
    if (!save) return;
    status.textContent = "";
    if (reward) {
      reward.hidden = true;
      reward.open = false;
    }
    try {
      if (filled) localStorage.setItem(key, entry);
      else localStorage.removeItem(key);
      if (filled) counter.textContent += " (saved)";
    } catch {
      status.textContent = "This browser could not save your progress.";
    }
  }

  function select(cell, mode, focus = true) {
    active.querySelector("input").tabIndex = -1;
    active.classList.remove("selected");
    active = cell;
    direction = mode;
    const input = cell.querySelector("input");
    input.tabIndex = 0;
    cell.classList.add("selected");
    const clue = clues.find(c => c.mode === mode && c.number === cell.dataset[mode]);
    if (current !== clue) {
      current = clue;
      for (const button of modes.children) {
        button.setAttribute("aria-pressed", String(button.dataset.mode === mode));
      }
      for (const section of puzzle.querySelectorAll("[data-direction]")) {
        section.hidden = section.dataset.direction !== mode;
      }
      for (const square of cells) {
        square.classList.toggle("highlight", square.dataset[mode] === clue.number);
      }
      for (const c of clues) {
        c.button.setAttribute("aria-current", String(c === clue));
      }
      const label = document.createElement("strong");
      label.textContent = clue.number + " " + clue.label;
      prompt.querySelector("div").replaceChildren(label, clue.text.cloneNode(true));
      const list = clue.button.closest("ol");
      const top = clue.button.offsetTop;
      const bottom = top + clue.button.offsetHeight;
      if (top < list.scrollTop || bottom > list.scrollTop + list.clientHeight) {
        list.scrollTop = Math.max(0, top - list.clientHeight / 3);
      }
    }
    if (focus) {
      input.focus({ preventScroll: true });
      input.select();
      input.scrollIntoView({ block: "nearest", inline: "nearest" });
    }
  }

  function start(clue) {
    const rect = prompt.getBoundingClientRect();
    if (rect.top < 0 || rect.bottom > innerHeight) prompt.scrollIntoView({ block: "start" });
    select(clue.cells[0], clue.mode);
  }

  function step(delta) {
    const i = (clues.indexOf(current) + delta + clues.length) % clues.length;
    start(clues[i]);
  }

  for (const section of puzzle.querySelectorAll("[data-direction]")) {
    const mode = section.dataset.direction;
    const label = section.querySelector("h3").textContent;
    for (const item of section.querySelectorAll("li")) {
      const button = document.createElement("button");
      button.type = "button";
      button.append(...item.childNodes);
      item.append(button);
      const number = String(item.value);
      const clue = { button, mode, number, label, text: button.lastElementChild,
        cells: cells.filter(cell => cell.dataset[mode] === number) };
      clues.push(clue);
      button.addEventListener("click", () => start(clue));
    }
  }

  function toggle() {
    select(active, direction === "across" ? "down" : "across");
  }

  const arrows = { ArrowRight: [0, 1], ArrowLeft: [0, -1], ArrowDown: [1, 0], ArrowUp: [-1, 0] };
  cells.forEach((cell, i) => {
    const x = [...cell.parentElement.children].indexOf(cell);
    const y = [...grid.children].indexOf(cell.parentElement);
    const input = document.createElement("input");
    input.type = "text";
    input.autocomplete = "off";
    input.autocapitalize = "characters";
    input.spellcheck = false;
    input.tabIndex = -1;
    input.setAttribute("aria-label", "Row " + (y + 1) + ", column " + (x + 1) +
      ", " + cell.dataset.across + " across, " + cell.dataset.down + " down");
    if (saved[i] && saved[i] !== ".") input.value = saved[i];
    cell.append(input);

    let repeat = false;
    input.addEventListener("pointerdown", () => {
      repeat = active === cell && document.activeElement === input;
    });
    input.addEventListener("focus", () => {
      select(cell, direction, false);
      input.select();
    });
    input.addEventListener("click", () => {
      if (repeat) toggle();
      repeat = false;
      input.select();
    });
    input.addEventListener("beforeinput", event => {
      if (event.data && !event.isComposing && !/[a-z]/i.test(event.data)) event.preventDefault();
    });
    function enter(text) {
      const value = text.toUpperCase().replace(/[^A-Z]/g, "");
      const word = current.cells;
      let pos = word.indexOf(cell);
      input.value = "";
      for (const letter of value) {
        if (pos === word.length) break;
        word[pos++].querySelector("input").value = letter;
      }
      update(true);
      if (value) select(word[Math.min(pos, word.length - 1)], direction);
    }
    input.addEventListener("input", event => {
      if (!event.isComposing && event.inputType !== "insertFromComposition") {
        enter(event.data || input.value);
      }
    });
    let previousValue;
    input.addEventListener("compositionstart", () => { previousValue = input.value; });
    input.addEventListener("compositionend", event => {
      if (event.data) {
        enter(event.data);
      } else {
        input.value = previousValue;
        input.select();
      }
    });
    input.addEventListener("keydown", event => {
      if (event.isComposing || event.keyCode === 229) return;
      if (event.ctrlKey || event.metaKey || event.altKey) return;
      const arrow = arrows[event.key];
      if (arrow) {
        const [dy, dx] = arrow;
        let row = y + dy;
        let col = x + dx;
        let next = grid.children[row]?.children[col];
        while (next?.classList.contains("block")) {
          row += dy;
          col += dx;
          next = grid.children[row]?.children[col];
        }
        select(next || cell, dy ? "down" : "across");
      } else if (event.key === " ") {
        toggle();
      } else if (event.key === "Enter") {
        step(event.shiftKey ? -1 : 1);
      } else if (event.key === "Backspace" || event.key === "Delete") {
        const previous = current.cells[current.cells.indexOf(cell) - 1];
        if (event.key === "Backspace" && !input.value && previous) select(previous, direction);
        active.querySelector("input").value = "";
        update(true);
      } else {
        return;
      }
      event.preventDefault();
    });
  });

  for (const button of modes.children) {
    button.addEventListener("click", () => select(active, button.dataset.mode));
  }
  prompt.firstElementChild.addEventListener("click", () => step(-1));
  prompt.lastElementChild.addEventListener("click", () => step(1));
  puzzle.querySelector(".crossword-clear").addEventListener("click", () => {
    if (!confirm("Clear all letters in this crossword?")) return;
    for (const cell of cells) cell.querySelector("input").value = "";
    update(true);
    start(clues[0]);
  });

  const check = puzzle.querySelector(".crossword-check");
  if (check && crypto.subtle) {
    check.hidden = false;
    if (reward) reward.hidden = true;
    check.addEventListener("click", async () => {
      const entry = letters();
      if (entry.includes(".")) {
        status.textContent = "Fill all the squares first.";
        return;
      }
      const digest = await crypto.subtle.digest("SHA-256", new TextEncoder().encode(entry));
      const hash = Array.from(new Uint8Array(digest), b => b.toString(16).padStart(2, "0")).join("");
      if (entry === letters()) {
        const correct = hash === puzzle.dataset.solution;
        if (reward) reward.hidden = !correct;
        status.textContent = correct
          ? "Your grid matches the reconstructed solution."
          : "Your grid differs from the reconstructed solution.";
      }
    });
  }

  puzzle.classList.add("playing");
  prompt.hidden = modes.hidden = progress.hidden = false;
  update(false);
  select(active, direction, false);
}

for (const puzzle of document.querySelectorAll(".crossword")) play(puzzle);

import { adjacent, letterInput, trackProgress, writeLetter } from "./word-puzzle.js";

function play(puzzle) {
  const grid = puzzle.querySelector(".crossword-grid");
  const cells = [...grid.querySelectorAll("[data-across]")];
  const prompt = puzzle.querySelector(".crossword-prompt");
  const modes = puzzle.querySelector(".crossword-directions");
  const clues = [];
  let direction = "across";
  let active = cells[0];
  let current;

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

  cells.forEach(cell => {
    const x = [...cell.parentElement.children].indexOf(cell);
    const y = [...grid.children].indexOf(cell.parentElement);
    const input = letterInput(cell, value => {
      const word = current.cells;
      let pos = word.indexOf(cell);
      writeLetter(input, "");
      for (const letter of value) {
        if (pos === word.length) break;
        writeLetter(word[pos++].querySelector("input"), letter);
      }
      save();
      if (value) select(word[Math.min(pos, word.length - 1)], direction);
    });
    input.setAttribute("aria-label", "Row " + (y + 1) + ", column " + (x + 1) +
      ", " + cell.dataset.across + " across, " + cell.dataset.down + " down");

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
    input.addEventListener("keydown", event => {
      if (event.isComposing || event.keyCode === 229) return;
      if (event.ctrlKey || event.metaKey || event.altKey) return;
      const next = adjacent(cell, event.key);
      if (next) {
        select(next, event.key === "ArrowUp" || event.key === "ArrowDown" ? "down" : "across");
      } else if (event.key === " ") {
        toggle();
      } else if (event.key === "Enter") {
        step(event.shiftKey ? -1 : 1);
      } else if (event.key === "Backspace" || event.key === "Delete") {
        const previous = current.cells[current.cells.indexOf(cell) - 1];
        if (event.key === "Backspace" && !input.value && previous) select(previous, direction);
        writeLetter(active.querySelector("input"), "");
        save();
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
  const save = trackProgress(puzzle, "crossword", cells, () => start(clues[0]));
  puzzle.classList.add("playing");
  prompt.hidden = modes.hidden = false;
  select(active, direction, false);
}

for (const puzzle of document.querySelectorAll(".crossword")) play(puzzle);

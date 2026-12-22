import { adjacent, letterInput, trackProgress, writeLetter } from "./word-puzzle.js";

function play(puzzle) {
  const grid = [...puzzle.querySelectorAll(".crossword-grid [data-number]")];
  const answers = [...puzzle.querySelectorAll(".acrostic-answer")];
  const pairs = new Map();
  let selected;

  function focus(cell) {
    const input = cell.querySelector("input");
    input.focus({ preventScroll: true });
    input.select();
    input.scrollIntoView({ block: "nearest", inline: "nearest" });
  }

  function setLetter(cell, value) {
    writeLetter(cell.querySelector("input"), value);
    writeLetter(pairs.get(cell).querySelector("input"), value);
  }

  function bind(cells, inGrid) {
    let active = cells[0];
    cells.forEach((cell, i) => {
      const other = pairs.get(cell);
      const answer = (inGrid ? other : cell).parentElement;
      const clue = answer.previousElementSibling;
      const input = letterInput(cell, value => {
        setLetter(cell, "");
        let pos = i;
        for (const letter of value) {
          if (pos === cells.length) break;
          setLetter(cells[pos++], letter);
        }
        save();
        if (value) focus(cells[Math.min(pos, cells.length - 1)]);
      });
      input.tabIndex = i === 0 ? 0 : -1;
      input.setAttribute("aria-label", (inGrid ? "Grid" : "Answer") +
        " square " + cell.dataset.number + ", clue " + clue.textContent[0]);
      input.setAttribute("aria-describedby", clue.id);
      input.addEventListener("focus", () => {
        active.querySelector("input").tabIndex = -1;
        active = cell;
        input.tabIndex = 0;
        input.select();
        if (selected) {
          selected.classList.remove("selected");
          pairs.get(selected).classList.remove("selected");
        }
        selected = cell;
        cell.classList.add("selected");
        other.classList.add("selected");
      });
      input.addEventListener("click", () => input.select());
      input.addEventListener("keydown", event => {
        if (event.isComposing || event.keyCode === 229) return;
        if (event.ctrlKey || event.metaKey || event.altKey) return;
        const key = event.key;
        if (key === "Enter") {
          focus(other);
        } else if (key === "Backspace" || key === "Delete") {
          const target = key === "Backspace" && !input.value && i ? cells[i - 1] : cell;
          setLetter(target, "");
          focus(target);
          save();
        } else if (inGrid && key.startsWith("Arrow")) {
          focus(adjacent(cell, key));
        } else if (key === "ArrowLeft" || key === "ArrowRight") {
          focus(cells[i + (key === "ArrowRight" ? 1 : -1)] || cell);
        } else if (key === "ArrowUp" || key === "ArrowDown") {
          const next = answers[answers.indexOf(answer) + (key === "ArrowDown" ? 1 : -1)];
          if (next) focus(next.children[i] || next.lastElementChild);
        } else {
          return;
        }
        event.preventDefault();
      });
    });
  }

  for (const answer of answers) {
    for (const cell of answer.children) {
      const square = grid[Number(cell.dataset.number) - 1];
      pairs.set(cell, square);
      pairs.set(square, cell);
    }
    bind([...answer.children], false);
  }
  bind(grid, true);
  const save = trackProgress(puzzle, "acrostic", grid, () => focus(grid[0]), pairs);
  for (const square of grid) setLetter(square, square.querySelector("input").value);
  puzzle.querySelector(".acrostic-help span").hidden = false;
}

for (const puzzle of document.querySelectorAll(".acrostic")) play(puzzle);

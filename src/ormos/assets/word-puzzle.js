// Both puzzles use one stored letter per numbered or unnumbered grid square.
export function trackProgress(puzzle, kind, cells, reset, pairs) {
  const progress = puzzle.querySelector(".crossword-progress");
  const status = puzzle.querySelector("[role=status]");
  const reward = puzzle.querySelector(".crossword-board details");
  const key = "ormos:" + kind + ":" + location.pathname.replace(/\/$/, "");
  const inputs = cells.map(cell => cell.querySelector("input"));
  try {
    const value = localStorage.getItem(key);
    if (value?.length === inputs.length && /^[A-Z.]+$/.test(value)) {
      inputs.forEach((input, i) => { if (value[i] !== ".") input.value = value[i]; });
    }
  } catch {
    // Storage is optional, including in private windows.
  }

  function letters() {
    return inputs.map(input => input.value || ".").join("");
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

  puzzle.querySelector(".crossword-clear").addEventListener("click", () => {
    if (!confirm("Clear all letters in this " + kind + "?")) return;
    for (const input of puzzle.querySelectorAll("input")) writeLetter(input, "");
    update(true);
    reset();
  });

  const check = puzzle.querySelector(".crossword-check");
  if (check) {
    check.hidden = false;
    if (reward) reward.hidden = true;
    check.addEventListener("click", () => {
      const entry = letters();
      let errors = 0;
      inputs.forEach((input, i) => {
        if (entry[i] === "." || entry[i] === puzzle.dataset.solution[i]) return;
        errors++;
        input.setAttribute("aria-invalid", "true");
        pairs?.get(cells[i]).querySelector("input").setAttribute("aria-invalid", "true");
      });
      const solved = !errors && !entry.includes(".");
      if (reward) reward.hidden = !solved;
      if (errors) {
        status.textContent = errors === 1 ? "1 incorrect letter." : errors + " incorrect letters.";
      } else if (solved) {
        status.textContent = "Your grid matches the reconstructed solution.";
      } else {
        status.textContent = /[A-Z]/.test(entry) ? "All filled squares are correct." : "Enter a letter first.";
      }
    });
  }

  progress.hidden = false;
  update(false);
  return () => update(true);
}

export function writeLetter(input, value) {
  input.value = value;
  input.removeAttribute("aria-invalid");
}

export function letterInput(cell, onInput) {
  const input = document.createElement("input");
  input.type = "text";
  input.autocomplete = "off";
  input.autocapitalize = "characters";
  input.spellcheck = false;
  input.tabIndex = -1;
  cell.append(input);
  function enter(text) {
    onInput(text.toUpperCase().replace(/[^A-Z]/g, ""));
  }
  input.addEventListener("beforeinput", event => {
    if (event.data && !event.isComposing && !/[a-z]/i.test(event.data)) event.preventDefault();
  });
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
  return input;
}

const arrows = { ArrowRight: [0, 1], ArrowLeft: [0, -1], ArrowDown: [1, 0], ArrowUp: [-1, 0] };

export function adjacent(cell, key) {
  const arrow = arrows[key];
  if (!arrow) return null;
  const [dy, dx] = arrow;
  const grid = cell.parentElement.parentElement;
  let row = [...grid.children].indexOf(cell.parentElement);
  let col = [...cell.parentElement.children].indexOf(cell);
  let next;
  do {
    row += dy;
    col += dx;
    next = grid.children[row]?.children[col];
  } while (next?.classList.contains("block"));
  return next || cell;
}

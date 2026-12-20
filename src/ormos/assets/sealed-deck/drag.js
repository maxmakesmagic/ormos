// Pointer coordinates are in the browser's viewport, while columns, trays
// and the floating card preview all use the original 1024 × 800 canvas.
export function position(app, event) {
  const box = app.getBoundingClientRect();
  const scale = box.width / app.offsetWidth;
  return { x: (event.clientX - box.left) / scale, y: (event.clientY - box.top) / scale };
}

export function enableDragging(app, { group, move, resize }) {
  let drag;

  app.addEventListener("pointerdown", (event) => {
    if (event.button || !event.isPrimary || drag) return;
    const card = event.target.closest(".MCard");
    if (!card && event.target.closest("button, input")) return;
    const bar = event.target.closest(".tray-handle");
    const source = card || bar?.parentElement || event.target.closest("#previewcardContainer");
    if (!source) return;
    const start = position(app, event);
    const box = source.getBoundingClientRect();
    const origin = position(app, { clientX: box.left, clientY: box.top });
    drag = { source, card, bar, start, origin, id: event.pointerId, shift: event.shiftKey };
  });

  // A fast drag can otherwise start a fling that swallows the next tap.
  app.addEventListener("touchmove", (event) => {
    if (drag && event.touches.length === 1 && event.cancelable) event.preventDefault();
  }, { passive: false });

  function startDrag() {
    app.setPointerCapture(drag.id);
    drag.started = true;
    if (drag.bar) drag.source.classList.add("resizing");
    if (!drag.card) return;
    drag.nodes = group(drag.card, drag.shift);
    drag.helper = document.createElement("ul");
    drag.helper.id = "DragHelper";
    drag.helper.inert = true;
    for (const node of drag.nodes) {
      const copy = node.cloneNode(true);
      copy.removeAttribute("id");
      drag.helper.append(copy);
      node.hidden = true;
    }
    app.append(drag.helper);
    app.classList.add("dragging");
  }

  function highlight(target) {
    drag.target?.classList.remove("StackContainerOver", "NavDropOver");
    drag.target = target;
    if (target) {
      target.classList.add(target.matches("ul") ? "StackContainerOver" : "NavDropOver");
    }
  }

  app.addEventListener("pointermove", (event) => {
    if (drag?.id !== event.pointerId) return;
    const point = position(app, event);
    const dx = point.x - drag.start.x;
    const dy = point.y - drag.start.y;
    if (!drag.started) {
      if (Math.hypot(dx, dy) < 5) return;
      startDrag();
    }
    const left = drag.origin.x + dx;
    const top = drag.origin.y + dy;
    if (drag.card) {
      drag.helper.style.left = `${left}px`;
      drag.helper.style.top = `${top}px`;
      highlight(document.elementFromPoint(event.clientX, event.clientY)
        ?.closest(".StackContainer, #Nav_Cardpool, #Nav_SideBoard"));
    } else if (drag.bar) {
      resize(drag.source, Math.min(710, Math.max(120, top)));
    } else {
      drag.source.style.left = `${Math.min(774, Math.max(0, left))}px`;
      drag.source.style.top = `${Math.min(710, Math.max(0, top))}px`;
    }
  });

  function endDrag(drop) {
    if (!drag) return;
    if (drag.helper) {
      const destination = drag.target;
      highlight(null);
      drag.helper.remove();
      app.classList.remove("dragging");
      for (const node of drag.nodes) node.hidden = false;
      if (drop && destination) move(drag.nodes, destination);
    }
    drag.source.classList.remove("resizing");
    if (app.hasPointerCapture(drag.id)) app.releasePointerCapture(drag.id);
    drag = null;
  }

  window.addEventListener("pointerup", (event) => {
    if (drag?.id === event.pointerId) endDrag(true);
  });
  window.addEventListener("pointercancel", () => endDrag(false));
  window.addEventListener("blur", () => endDrag(false));
  window.addEventListener("keydown", (event) => {
    if (event.key === "Escape") endDrag(false);
  });
}

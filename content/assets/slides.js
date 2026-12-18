// Slide viewer for carousels: arrow buttons, tap or click on either side of a slide,
// arrow keys anywhere on the page, swipe, and a live slide counter.
document.querySelectorAll("[data-slides]").forEach((root) => {
  const track = root.querySelector(".slides-track");
  const slides = [...track.querySelectorAll("img")];
  const prev = root.querySelector(".slides-prev");
  const next = root.querySelector(".slides-next");
  const count = root.querySelector(".slides-count");
  // Keep the slide index ourselves; reading it from scrollLeft is wrong mid-animation.
  let index = 0;
  let target = null; // set while a button, tap, or key scroll is still moving

  const update = () => {
    count.textContent = `${index + 1} / ${slides.length}`;
    prev.disabled = index === 0;
    next.disabled = index === slides.length - 1;
  };
  const go = (i) => {
    index = target = Math.max(0, Math.min(slides.length - 1, i));
    track.scrollTo({ left: index * track.clientWidth });
    update();
  };
  const backHalf = (e) => e.clientX - track.getBoundingClientRect().left < track.clientWidth / 3;

  prev.addEventListener("click", () => go(index - 1));
  next.addEventListener("click", () => go(index + 1));

  // Tap or click the left third of a slide to go back, anywhere else to go forward.
  track.addEventListener("click", (e) => go(index + (backHalf(e) ? -1 : 1)));
  track.addEventListener("mousemove", (e) => {
    const back = backHalf(e);
    track.style.cursor = (back ? index === 0 : index === slides.length - 1) ? "default" : back ? "w-resize" : "e-resize";
  });

  // Arrow keys work anywhere on the page (one carousel per page), except while typing.
  document.addEventListener("keydown", (e) => {
    if (e.altKey || e.ctrlKey || e.metaKey || e.target.closest("input, textarea, select, [contenteditable]")) return;
    if (e.key === "ArrowRight") { e.preventDefault(); go(index + 1); }
    if (e.key === "ArrowLeft") { e.preventDefault(); go(index - 1); }
  });

  // After a swipe or trackpad scroll settles, sync the index to where it landed.
  // Our own scrolls are left alone until they arrive; a new swipe cancels that.
  for (const type of ["wheel", "touchstart", "pointerdown"]) {
    track.addEventListener(type, () => { target = null; }, { passive: true });
  }
  let settle;
  track.addEventListener("scroll", () => {
    clearTimeout(settle);
    settle = setTimeout(() => {
      const landed = Math.round(track.scrollLeft / track.clientWidth);
      if (target !== null) { if (landed === target) target = null; return; }
      if (landed !== index) { index = landed; update(); }
    }, 150);
  }, { passive: true });
  window.addEventListener("resize", () => track.scrollTo({ left: index * track.clientWidth, behavior: "instant" }));
  update();
});

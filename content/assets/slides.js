// Slide viewer for carousels: arrow buttons, keyboard arrows, and a live slide counter.
document.querySelectorAll("[data-slides]").forEach((root) => {
  const track = root.querySelector(".slides-track");
  const slides = [...track.querySelectorAll("img")];
  const prev = root.querySelector(".slides-prev");
  const next = root.querySelector(".slides-next");
  const count = root.querySelector(".slides-count");
  const current = () => Math.round(track.scrollLeft / track.clientWidth);
  const go = (i) => track.scrollTo({ left: Math.max(0, Math.min(slides.length - 1, i)) * track.clientWidth });
  const update = () => {
    const i = current();
    count.textContent = `${i + 1} / ${slides.length}`;
    prev.disabled = i === 0;
    next.disabled = i === slides.length - 1;
  };
  prev.addEventListener("click", () => go(current() - 1));
  next.addEventListener("click", () => go(current() + 1));
  track.addEventListener("keydown", (e) => {
    if (e.key === "ArrowRight") { e.preventDefault(); go(current() + 1); }
    if (e.key === "ArrowLeft") { e.preventDefault(); go(current() - 1); }
  });
  track.addEventListener("scroll", () => requestAnimationFrame(update), { passive: true });
  window.addEventListener("resize", update);
  update();
});

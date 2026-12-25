// Writes <visual>-still.png: the finished frame of an animated SVG's loop, used when a page is printed
// (browsers print an animated SVG at its first frame, before anything has happened).
//
// "Finished" = the latest frame in which the most animated elements are visible. Many loops fade
// everything out in their last moments so they can restart cleanly, so the literal last frame can be
// blank; this picks the moment just before that reset.
import path from "node:path";
import { pathToFileURL } from "node:url";

export const stillPath = (svgPath) => svgPath.replace(/\.svg$/, "-still.png");

// `page` is a Puppeteer page; the loop length is the longest animation in the SVG (CLAUDE.md: every
// duration divides the loop).
export async function writeStill(page, svgPath, { size = 1080, fps = 30 } = {}) {
  await page.setViewport({ width: size, height: size });
  await page.goto(pathToFileURL(path.resolve(svgPath)).href);
  const loop = await page.evaluate((s) => {
    const svg = document.documentElement;
    svg.setAttribute("width", s);
    svg.setAttribute("height", s);
    const anims = document.getAnimations();
    anims.forEach((a) => a.pause());
    return Math.max(0, ...anims.map((a) => Number(a.effect.getComputedTiming().duration) || 0));
  }, size);
  if (!loop) return null; // not animated: the SVG already prints as it looks
  await page.evaluate(
    ({ loop, fps }) => {
      const anims = document.getAnimations();
      const targets = [...new Set(anims.map((a) => a.effect.target).filter(Boolean))];
      const set = (ms) => anims.forEach((a) => (a.currentTime = ms));
      let best = 0, bestCount = -1;
      const frames = Math.floor((loop * fps) / 1000); // whole frames only: never sample the wrap point
      for (let i = 0; i < frames; i++) {
        const ms = (i * 1000) / fps;
        set(ms);
        const visible = targets.filter((el) => Number(getComputedStyle(el).opacity) > 0.01).length;
        if (visible >= bestCount) { bestCount = visible; best = ms; }
      }
      set(best);
    },
    { loop, fps },
  );
  // Let the page paint the chosen frame before the screenshot (otherwise it can catch a stale frame).
  await page.evaluate(() => new Promise((r) => requestAnimationFrame(() => requestAnimationFrame(r))));
  const out = stillPath(svgPath);
  await page.screenshot({ path: out });
  return out;
}

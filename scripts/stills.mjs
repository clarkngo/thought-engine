// Writes a print still (<visual>-still.png, the loop's last frame) for animated SVG visuals.
//
//   npm run stills                                  # every post and article whose `visual:` is an SVG
//   npm run stills -- content/posts/<slug>/visual.svg
//
// `npm run render` writes the still too, so this is for backfilling or for SVGs you don't render.
import { existsSync, readdirSync, readFileSync } from "node:fs";
import path from "node:path";
import puppeteer from "puppeteer-core";
import { writeStill } from "./lib/still.mjs";

let svgs = process.argv.slice(2);
if (!svgs.length) {
  for (const section of ["posts", "articles"]) {
    const dir = path.join("content", section);
    if (!existsSync(dir)) continue;
    for (const folder of readdirSync(dir)) {
      const index = path.join(dir, folder, "index.md");
      if (!existsSync(index)) continue;
      const front = readFileSync(index, "utf8").split(/^---$/m)[1] || "";
      const visual = (front.match(/^visual:\s*["']?([^"'\s#]+)/m) || [])[1];
      if (visual && visual.endsWith(".svg")) svgs.push(path.join(dir, folder, visual));
    }
  }
}

const browser = await puppeteer.launch({
  executablePath: process.env.CHROME_PATH || "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
  headless: true,
});
try {
  for (const svg of svgs) {
    if (!existsSync(svg)) { console.warn(`Missing ${svg}`); continue; }
    const page = await browser.newPage(); // a fresh page per SVG: a reused one can carry stale animation state
    const out = await writeStill(page, svg);
    await page.close();
    console.log(out ? `Wrote ${out}` : `Skipped ${svg} (not animated)`);
  }
} finally {
  await browser.close();
}

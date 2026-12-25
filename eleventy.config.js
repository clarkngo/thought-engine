import { readdirSync, readFileSync, existsSync } from "node:fs";
import path from "node:path";
import { HtmlBasePlugin } from "@11ty/eleventy";
import { collectSources } from "./scripts/lib/sources.mjs";

// Drafts are visible locally and left out of the production build (ELEVENTY_ENV=production).
const isProduction = process.env.ELEVENTY_ENV === "production";

// Posts and articles share one folder layout: content/<section>/<YYYY-MM-DD-slug>/index.md + visual files.
const SECTIONS = ["posts", "articles"];

const slugify = (text) =>
  text
    .toLowerCase()
    .replace(/<[^>]+>/g, "")
    .replace(/&[a-z]+;/g, "")
    .replace(/[^a-z0-9]+/g, "-")
    .replace(/^-|-$/g, "");

const contentFolders = (section) => {
  const dir = path.join("content", section);
  return existsSync(dir) ? readdirSync(dir).filter((f) => existsSync(path.join(dir, f, "index.md"))) : [];
};

// True when the folder's index.md front matter says `draft: true`.
function isDraftFolder(section, folder) {
  const text = readFileSync(path.join("content", section, folder, "index.md"), "utf8");
  const frontMatter = text.match(/^---\n([\s\S]*?)\n---/);
  return Boolean(frontMatter && /^draft:\s*true\s*$/m.test(frontMatter[1]));
}

// Reads content/<section>/*/linkedin.md into { post, firstComment } blocks for the local Studio page.
function readLinkedInCopy() {
  const entries = [];
  for (const section of SECTIONS) {
    const dir = path.join("content", section);
    if (!existsSync(dir)) continue;
    for (const slug of readdirSync(dir)) {
      const file = path.join(dir, slug, "linkedin.md");
      if (!existsSync(file)) continue;
      const text = readFileSync(file, "utf8");
      const sections = {};
      for (const part of text.split(/^## /m).slice(1)) {
        const [heading, ...body] = part.split("\n");
        sections[heading.trim().toLowerCase()] = body.join("\n").trim();
      }
      const title = (text.match(/^# LinkedIn copy: (.+)$/m) || [])[1] || slug;
      const files = readdirSync(path.join(dir, slug));
      const indexFile = path.join(dir, slug, "index.md");
      const front = existsSync(indexFile) ? readFileSync(indexFile, "utf8").split(/^---$/m)[1] || "" : "";
      const isoDate = (front.match(/^date:\s*(\d{4}-\d{2}-\d{2})/m) || [])[1] || slug.slice(0, 10);
      entries.push({
        slug,
        title,
        url: `/${section}/${slug}/`,
        kind: section === "articles" ? "Article" : "Post",
        date: new Date(isoDate).toLocaleDateString("en-US", {
          weekday: "short", month: "short", day: "numeric", year: "numeric", timeZone: "UTC",
        }),
        draft: /^draft:\s*true\s*$/m.test(front),
        post: sections["post"] || "",
        firstComment: sections["first comment"] || "",
        downloads: files.filter((f) => /\.(gif|mp4|pdf)$/.test(f)).sort(),
      });
    }
  }
  return entries.sort((a, b) => b.slug.localeCompare(a.slug));
}

export default function (eleventyConfig) {
  // Rewrites root-relative URLs ("/visuals/") to include pathPrefix.
  eleventyConfig.addPlugin(HtmlBasePlugin);

  for (const section of SECTIONS) {
    // Copy each folder's visuals, but in production skip drafts so unposted work isn't reachable by URL.
    for (const folder of contentFolders(section)) {
      if (isProduction && isDraftFolder(section, folder)) continue;
      eleventyConfig.addPassthroughCopy(`content/${section}/${folder}/*.{gif,png,jpg,jpeg,webp,svg,mp4,webm,pdf}`);
      // Carousel slides (slides/slide-N.svg) feed the on-page slide viewer.
      eleventyConfig.addPassthroughCopy(`content/${section}/${folder}/slides/*.svg`);
    }
    // linkedin.md holds the copy-paste LinkedIn text; it isn't a site page.
    eleventyConfig.ignores.add(`content/${section}/*/linkedin.md`);
  }
  eleventyConfig.addPassthroughCopy("content/assets");

  eleventyConfig.addPreprocessor("drafts", "md,njk", (data) => {
    if (data.draft && isProduction) return false;
  });

  eleventyConfig.addGlobalData("linkedinCopy", readLinkedInCopy);
  // Every cited source, merged across posts and articles (drafts only in local builds).
  eleventyConfig.addGlobalData("sourcesIndex", () => {
    const sources = collectSources({ includeDrafts: !isProduction });
    const seen = new Set();
    return sources.map((s) => {
      let id = slugify(s.name).slice(0, 60) || slugify(s.key);
      while (seen.has(id)) id += "-2";
      seen.add(id);
      return { ...s, id, pillars: [...new Set(s.uses.map((u) => u.pillar).filter(Boolean))] };
    });
  });

  const byDate = (a, b) => b.date - a.date;
  eleventyConfig.addCollection("posts", (api) => api.getFilteredByGlob("content/posts/*/index.md").sort(byDate));
  eleventyConfig.addCollection("articles", (api) => api.getFilteredByGlob("content/articles/*/index.md").sort(byDate));
  eleventyConfig.addCollection("visuals", (api) =>
    api
      .getFilteredByGlob(SECTIONS.map((s) => `content/${s}/*/index.md`))
      .filter((item) => item.data.visual)
      .sort(byDate)
  );

  // Folder name of a post/article (fileSlug drops the date prefix, so it can't be used to match `related`).
  eleventyConfig.addFilter("folder", (inputPath) => path.basename(path.dirname(inputPath)));
  // Series (content/_data/series.json): a series' posts in order, skipping any not in this build (drafts in production).
  eleventyConfig.addFilter("seriesItems", (entry, posts) => {
    const byFolder = new Map(posts.map((p) => [path.basename(path.dirname(p.inputPath)), p]));
    return (entry?.posts || []).map((f) => byFolder.get(f)).filter(Boolean);
  });
  // The series a post folder belongs to, if any.
  eleventyConfig.addFilter("seriesOf", (folder, seriesList) => (seriesList || []).find((s) => s.posts.includes(folder)));
  // For a post folder: its series, the series' built posts, its 1-based part number, and its neighbors.
  eleventyConfig.addFilter("seriesNav", (folder, seriesList, posts) => {
    const entry = (seriesList || []).find((s) => s.posts.includes(folder));
    if (!entry) return null;
    const byFolder = new Map(posts.map((p) => [path.basename(path.dirname(p.inputPath)), p]));
    const items = entry.posts.map((f) => byFolder.get(f)).filter(Boolean);
    const i = items.findIndex((p) => path.basename(path.dirname(p.inputPath)) === folder);
    if (i < 0) return null;
    return { entry, total: items.length, part: i + 1, prev: items[i - 1], next: items[i + 1] };
  });
  // Articles whose `related:` list includes any of these post folders.
  eleventyConfig.addFilter("articlesFor", (folders, articles) =>
    articles.filter((a) => (a.data.related || []).some((f) => folders.includes(f))));
  // Carousel slide files beside a post or article, in slide order (slide-2 before slide-10).
  eleventyConfig.addFilter("slideFiles", (inputPath) => {
    const dir = path.join(path.dirname(inputPath), "slides");
    if (!existsSync(dir)) return [];
    const num = (f) => Number((f.match(/(\d+)/) || [0, 0])[1]);
    return readdirSync(dir).filter((f) => /^slide-\d+\.svg$/.test(f)).sort((a, b) => num(a) - num(b));
  });
  // Print still beside an animated SVG visual (<name>-still.png, written by `npm run render` / `npm run stills`).
  eleventyConfig.addFilter("printStill", (inputPath, visual) => {
    if (!visual || !visual.endsWith(".svg")) return null;
    const still = visual.replace(/\.svg$/, "-still.png");
    return existsSync(path.join(path.dirname(inputPath), still)) ? still : null;
  });
  eleventyConfig.addFilter("head", (items, n) => items.slice(0, n));
  // Number of distinct posts/articles that cite at least one source.
  eleventyConfig.addFilter("citingCount", (sources) => new Set(sources.flatMap((s) => s.uses.map((u) => u.url))).size);
  eleventyConfig.addFilter("isoDate", (date) => date.toISOString().slice(0, 10));
  eleventyConfig.addFilter("citationDate", (date) => date.toISOString().slice(0, 10).replaceAll("-", "/"));
  eleventyConfig.addFilter("year", (date) => date.getUTCFullYear());
  eleventyConfig.addFilter("monthAbbr", (date) =>
    date.toLocaleDateString("en-US", { month: "short", timeZone: "UTC" }).toLowerCase()
  );
  eleventyConfig.addFilter("apaDate", (date) =>
    `${date.getUTCFullYear()}, ${date.toLocaleDateString("en-US", { month: "long", day: "numeric", timeZone: "UTC" })}`
  );
  eleventyConfig.addFilter("readableDate", (date) =>
    date.toLocaleDateString("en-US", { year: "numeric", month: "long", day: "numeric", timeZone: "UTC" })
  );
  eleventyConfig.addFilter("readingMinutes", (html) => {
    const words = String(html).replace(/<[^>]+>/g, " ").split(/\s+/).filter(Boolean).length;
    return Math.max(1, Math.round(words / 230));
  });

  // Articles: give every <h2> an id, and list them for the table of contents.
  eleventyConfig.addFilter("headingIds", (html) =>
    String(html).replace(/<h2>(.*?)<\/h2>/g, (_, inner) => `<h2 id="${slugify(inner)}">${inner}</h2>`)
  );
  eleventyConfig.addFilter("toc", (html) =>
    [...String(html).matchAll(/<h2>(.*?)<\/h2>/g)].map(([, inner]) => ({
      id: slugify(inner),
      text: inner.replace(/<[^>]+>/g, ""),
    }))
  );

  return {
    dir: { input: "content", includes: "_includes", data: "_data", output: "_site" },
    markdownTemplateEngine: "njk",
    // GitHub Pages project site: https://clarkngo.github.io/thought-engine/
    pathPrefix: "/thought-engine/",
  };
}

// Collects every source cited across posts and articles, merged by DOI / arXiv id / URL.
// Used by the site (/sources/ page) and by `npm run sources -- <query>` (overlap check before drafting).
//
// Where sources come from, in order of how good their names are:
//   1. front matter `source: {name, url}` and optional `sources: [{name, url}]`
//   2. article reference lists (<ol class="references"> <li>…</li>)
//   3. the first comment in linkedin.md ("Name: https://…" lines)
//   4. external Markdown links in the post body
// Links to this site and Clark's own projects (clarkngo.github.io) are not sources.
import { existsSync, readdirSync, readFileSync } from "node:fs";
import path from "node:path";
import matter from "gray-matter";

const SECTIONS = ["posts", "articles"];
const OWN_HOSTS = ["clarkngo.github.io"];
const URL_RE = /https?:\/\/[^\s<>()"'\]]+[^\s<>()"'\].,;:]/g;

const decode = (s) =>
  s.replace(/&amp;/g, "&").replace(/&lt;/g, "<").replace(/&gt;/g, ">").replace(/&quot;/g, '"').replace(/&#39;/g, "'");
const stripTags = (s) => decode(s.replace(/<[^>]+>/g, "")).replace(/\s+/g, " ").trim();

// Preprints that were later published: merge them with the published version.
const ALIASES = {
  "arxiv:2505.02428": "doi:10.1145/3772318.3791821", // Louie et al., CHI 2026
  "arxiv:2309.12309": "doi:10.1145/3613904.3642159", // Shaikh et al., CHI 2024
};

// One key per work, so the DOI link and the publisher link merge.
export function sourceKey(url) {
  let key;
  const doi = url.match(/10\.\d{4,9}\/[^\s?#]+/);
  const arxiv = url.match(/arxiv\.org\/(?:abs|html|pdf)\/(\d{4}\.\d{4,5})/);
  const ssrn = url.match(/ssrn\.com\/.*abstract_?id=(\d+)/i);
  if (doi) {
    // Trim trailing punctuation, and a closing paren only when it's unbalanced.
    let d = doi[0].replace(/[.,;]+$/, "");
    while (d.endsWith(")") && (d.match(/\(/g) || []).length < (d.match(/\)/g) || []).length) d = d.slice(0, -1);
    key = "doi:" + d.toLowerCase();
  } else if (arxiv) key = "arxiv:" + arxiv[1];
  else if (ssrn) key = "doi:10.2139/ssrn." + ssrn[1];
  else {
    try {
      const u = new URL(url);
      [...u.searchParams.keys()].filter((k) => k.startsWith("utm_")).forEach((k) => u.searchParams.delete(k));
      key = (u.hostname.replace(/^www\./, "") + u.pathname.replace(/\/+$/, "") + u.search).toLowerCase();
    } catch {
      key = url.toLowerCase();
    }
  }
  return ALIASES[key] || key;
}

// APA reference → "Surname (2025), Title", "A & B (2025), Title", or "A et al. (2025), Title".
// Corporate authors ("Digital Education Council.") are kept whole. Unparseable entries fall back to the first clause.
function apaName(citation) {
  const m = citation.match(/^(.+?)\s\((\d{4})[^)]*\)\.\s+(.+?[^A-Z])[.?](?:\s|$)/);
  if (!m) return citation.replace(URL_RE, "").replace(/(?<![A-Z]|\b[A-Z][a-z]?)\.\s[\s\S]*$/, "").replace(/[.\s]+$/, "");
  const [, authors, year, title] = m;
  const surnames = [...authors.matchAll(/([\p{Lu}][\p{L}'’-]+(?:\s[\p{Lu}][\p{L}'’-]+)*),\s[\p{Lu}]\./gu)].map((x) => x[1]);
  const who =
    surnames.length === 0 ? authors.replace(/\.$/, "")
    : surnames.length === 1 ? surnames[0]
    : surnames.length === 2 ? `${surnames[0]} & ${surnames[1]}`
    : `${surnames[0]} et al.`;
  return `${who} (${year}), ${title}`;
}

const host = (url) => {
  try {
    return new URL(url).hostname.replace(/^www\./, "");
  } catch {
    return "";
  }
};
const isOwn = (url) => OWN_HOSTS.includes(host(url)) || !/^https?:/.test(url);

// "🔗 1. Name (detail): https://…" → "Name (detail)"
function commentName(before) {
  return before
    .replace(/^[^\p{L}\p{N}"“]+/u, "")
    .replace(/^\d+(?:[–-]\d+)?\.\s*/, "")
    .replace(/^(?:link to (?:the )?research(?:\/source)?|sources?(?:, one per move)?|also cited|main sources?)\s*:?\s*/i, "")
    .replace(/[\s:–-]+$/, "")
    .trim();
}

function refsFor(folderPath, data, body) {
  const refs = [];
  const add = (name, url, rank, citation) => {
    if (!url || isOwn(url)) return;
    refs.push({ name: (name || "").trim(), url, rank, citation });
  };

  if (data.source?.url) add(data.source.name, data.source.url, 4);
  for (const s of data.sources || []) add(s.name, s.url, 4);

  for (const list of body.matchAll(/<ol class="references">([\s\S]*?)<\/ol>/g)) {
    for (const [, li] of list[1].matchAll(/<li>([\s\S]*?)<\/li>/g)) {
      const href = li.match(/href="([^"]+)"/)?.[1] || stripTags(li).match(URL_RE)?.[0];
      const citation = stripTags(li);
      add(apaName(citation), href, 3, citation);
    }
  }

  const linkedin = path.join(folderPath, "linkedin.md");
  if (existsSync(linkedin)) {
    const text = readFileSync(linkedin, "utf8");
    const comment = text.split(/^## First comment\s*$/m)[1]?.split(/^## /m)[0] || "";
    for (const line of comment.split("\n")) {
      const urls = line.match(URL_RE);
      if (!urls) continue;
      // Only the first URL on a line names a source; later ones are mirrors ("open access: …").
      add(commentName(line.slice(0, line.indexOf(urls[0]))), urls[0], 2);
    }
  }

  // Allows one level of parentheses inside the URL (DOIs like 10.1016/0005-1098(83)90046-8).
  for (const [, text, url] of body.matchAll(/\[([^\]]+)\]\((https?:\/\/(?:[^()\s]|\([^()\s]*\))+)\)/g)) add(text, url, 1);
  return refs;
}

// Returns [{ key, name, url, host, citation, uses: [{ title, url, date, section, pillar, draft, folder }] }].
export function collectSources({ includeDrafts = true } = {}) {
  const byKey = new Map();
  for (const section of SECTIONS) {
    const dir = path.join("content", section);
    if (!existsSync(dir)) continue;
    for (const folder of readdirSync(dir)) {
      const file = path.join(dir, folder, "index.md");
      if (!existsSync(file)) continue;
      const { data, content } = matter(readFileSync(file, "utf8"));
      if (data.draft && !includeDrafts) continue;
      const date = new Date(data.date || folder.slice(0, 10));
      const use = {
        title: data.title || folder,
        url: `/${section}/${folder}/`,
        date,
        section,
        pillar: data.pillar || "",
        draft: Boolean(data.draft),
        folder,
      };
      for (const ref of refsFor(path.join(dir, folder), data, content)) {
        const key = sourceKey(ref.url);
        let s = byKey.get(key);
        if (!s) {
          s = { key, name: "", rank: -1, url: ref.url, host: host(ref.url), citation: "", uses: [] };
          byKey.set(key, s);
        }
        // Keep the best name: higher rank wins; on a tie, the longer (more descriptive) one.
        if (ref.name && (ref.rank > s.rank || (ref.rank === s.rank && ref.name.length > s.name.length))) {
          s.name = ref.name;
          s.rank = ref.rank;
          if (ref.rank >= 3) s.url = ref.url;
        }
        if (ref.citation && !s.citation) s.citation = ref.citation;
        if (!s.uses.some((u) => u.url === use.url)) s.uses.push(use);
      }
    }
  }
  const sources = [...byKey.values()].map(({ rank, ...s }) => ({
    ...s,
    name: s.name || s.host,
    uses: s.uses.sort((a, b) => b.date - a.date),
  }));
  return sources.sort((a, b) => b.uses.length - a.uses.length || b.uses[0].date - a.uses[0].date);
}

// Overlap check before drafting: which posts already cite a source?
//   npm run sources -- deslauriers          (search names, citations, URLs, post titles)
//   npm run sources -- 10.1073/pnas.1821936116
//   npm run sources                          (every source, most-cited first)
import { collectSources, sourceKey } from "./lib/sources.mjs";

const query = process.argv.slice(2).join(" ").toLowerCase();
const queryKey = /^https?:|^10\.\d{4,}/.test(query) ? sourceKey(query.startsWith("10.") ? `https://doi.org/${query}` : query) : null;
const sources = collectSources().filter((s) => {
  if (!query) return true;
  if (queryKey && s.key === queryKey) return true;
  const text = [s.name, s.citation, s.url, s.key, ...s.uses.map((u) => u.title)].join(" ").toLowerCase();
  return query.split(/\s+/).every((t) => text.includes(t));
});

if (!sources.length) {
  console.log(`No posted or drafted content cites "${query}". Fresh source.`);
  process.exit(0);
}
for (const s of sources) {
  console.log(`\n${s.name}  [${s.uses.length} ${s.uses.length === 1 ? "use" : "uses"}]\n  ${s.url}`);
  for (const u of s.uses) {
    console.log(`  - ${u.date.toISOString().slice(0, 10)}  ${u.title}${u.draft ? "  (draft)" : ""}`);
  }
}

// Sources page: filter the list, and draw the source ↔ post map (no libraries; a small force layout).
(() => {
  const data = JSON.parse(document.getElementById("sources-data").textContent);
  const base = data.base.replace(/\/$/, "");
  const svg = document.getElementById("source-graph");
  const NS = "http://www.w3.org/2000/svg";
  const W = 1000, H = 620;

  // ---- graph model ----
  const nodes = [];
  const links = [];
  const postByUrl = new Map();
  for (const s of data.sources) {
    const sn = {
      kind: "source", id: s.id, name: s.name, uses: s.uses.length, pillars: s.pillars,
      r: 4 + Math.sqrt(s.uses.length) * 3.6, links: [],
    };
    nodes.push(sn);
    for (const u of s.uses) {
      let pn = postByUrl.get(u.url);
      if (!pn) {
        pn = { kind: "post", url: u.url, name: u.title, pillar: u.pillar, r: 7, links: [] };
        postByUrl.set(u.url, pn);
        nodes.push(pn);
      }
      const link = { a: sn, b: pn };
      links.push(link);
      sn.links.push(pn);
      pn.links.push(sn);
    }
  }

  // ---- layout: seeded start, then a few hundred steps of repulsion + springs + gravity ----
  let seed = 7;
  const rand = () => ((seed = (seed * 16807) % 2147483647) / 2147483647);
  for (const n of nodes) {
    n.x = W / 2 + (rand() - 0.5) * W * 0.8;
    n.y = H / 2 + (rand() - 0.5) * H * 0.8;
  }
  for (let step = 0, heat = 1; step < 320; step++, heat *= 0.988) {
    for (const n of nodes) { n.vx = 0; n.vy = 0; }
    for (let i = 0; i < nodes.length; i++) {
      for (let j = i + 1; j < nodes.length; j++) {
        const a = nodes[i], b = nodes[j];
        let dx = a.x - b.x, dy = a.y - b.y;
        const d2 = Math.max(dx * dx + dy * dy, 25);
        const f = 1500 / d2;
        const d = Math.sqrt(d2);
        dx /= d; dy /= d;
        a.vx += dx * f; a.vy += dy * f;
        b.vx -= dx * f; b.vy -= dy * f;
      }
    }
    for (const { a, b } of links) {
      const dx = b.x - a.x, dy = b.y - a.y;
      const d = Math.sqrt(dx * dx + dy * dy) || 1;
      const f = (d - 48) * 0.05;
      a.vx += (dx / d) * f; a.vy += (dy / d) * f;
      b.vx -= (dx / d) * f; b.vy -= (dy / d) * f;
    }
    for (const n of nodes) {
      n.vx += (W / 2 - n.x) * 0.004;
      n.vy += (H / 2 - n.y) * 0.006;
      const v = Math.hypot(n.vx, n.vy), max = 12 * heat + 0.5;
      if (v > max) { n.vx *= max / v; n.vy *= max / v; }
      n.x = Math.min(W - 20, Math.max(20, n.x + n.vx));
      n.y = Math.min(H - 20, Math.max(20, n.y + n.vy));
    }
  }

  // ---- render ----
  const el = (tag, attrs, parent) => {
    const e = document.createElementNS(NS, tag);
    for (const k in attrs) e.setAttribute(k, attrs[k]);
    parent.appendChild(e);
    return e;
  };
  const pillarIndex = (p) => Math.max(0, data.pillars.indexOf(p));
  const short = (name) => {
    const s = name.split(/,|\s\(|:/)[0];
    return s.length > 28 ? s.slice(0, 27) + "…" : s;
  };

  const gLinks = el("g", { class: "g-links" }, svg);
  const gNodes = el("g", { class: "g-nodes" }, svg);
  const gLabels = el("g", { class: "g-labels" }, svg);
  for (const l of links) {
    l.el = el("line", { x1: l.a.x, y1: l.a.y, x2: l.b.x, y2: l.b.y, class: "g-link" }, gLinks);
  }
  for (const n of nodes) {
    if (n.kind === "source") {
      n.el = el("circle", { cx: n.x, cy: n.y, r: n.r, class: "g-node g-source", tabindex: 0 }, gNodes);
    } else {
      const s = n.r * 1.6;
      n.el = el("rect", { x: n.x - s / 2, y: n.y - s / 2, width: s, height: s, class: `g-node g-post p${pillarIndex(n.pillar)}`, tabindex: 0 }, gNodes);
    }
    el("title", {}, n.el).textContent = n.kind === "source" ? `${n.name} (${n.uses} ${n.uses === 1 ? "use" : "uses"})` : n.name;
  }

  // Label the most-cited sources; try right, left, above, below, and skip a label that would overlap another.
  const placed = [];
  const fits = (b, avoidNodes) =>
    b.x >= 2 && b.x + b.w <= W - 2 && b.y >= 2 && b.y + b.h <= H - 2 &&
    placed.every((p) => b.x > p.x + p.w || b.x + b.w < p.x || b.y > p.y + p.h || b.y + b.h < p.y) &&
    (!avoidNodes || nodes.every((m) => m.x + m.r < b.x || m.x - m.r > b.x + b.w || m.y + m.r < b.y || m.y - m.r > b.y + b.h));
  for (const n of nodes.filter((m) => m.kind === "source" && m.uses >= 2).sort((a, b) => b.uses - a.uses)) {
    const text = short(n.name), w = text.length * 7.4, h = 14;
    const spots = [
      { x: n.x + n.r + 4, y: n.y - h / 2 },
      { x: n.x - n.r - 4 - w, y: n.y - h / 2 },
      { x: n.x - w / 2, y: n.y - n.r - 4 - h },
      { x: n.x - w / 2, y: n.y + n.r + 4 },
    ];
    const boxes = spots.map((p) => ({ ...p, w, h }));
    // Prefer a clear spot; the most-cited sources may sit over a node rather than go unlabeled.
    const spot = boxes.find((b) => fits(b, true)) || (n.uses >= 3 ? boxes.find((b) => fits(b, false)) : null);
    if (!spot) continue;
    placed.push(spot);
    n.label = el("text", { x: spot.x, y: spot.y + h - 3, class: "g-label" }, gLabels);
    n.label.textContent = text;
  }
  const hover = el("text", { class: "g-label g-hover", visibility: "hidden" }, gLabels);

  // ---- interaction ----
  function focus(n) {
    svg.classList.add("focusing");
    const near = new Set([n, ...n.links]);
    for (const m of nodes) m.el.classList.toggle("near", near.has(m));
    for (const l of links) l.el.classList.toggle("near", l.a === n || l.b === n);
    hover.textContent = n.kind === "source" ? short(n.name) : n.name.length > 40 ? n.name.slice(0, 39) + "…" : n.name;
    hover.setAttribute("x", Math.min(n.x + n.r + 4, W - 8 * hover.textContent.length));
    hover.setAttribute("y", n.y - n.r - 6);
    hover.setAttribute("visibility", "visible");
  }
  function blur() {
    svg.classList.remove("focusing");
    hover.setAttribute("visibility", "hidden");
  }
  for (const n of nodes) {
    n.el.addEventListener("mouseenter", () => focus(n));
    n.el.addEventListener("focus", () => focus(n));
    n.el.addEventListener("mouseleave", blur);
    n.el.addEventListener("blur", blur);
    const go = () => {
      if (n.kind === "post") location.href = base + n.url;
      else document.getElementById(n.id)?.scrollIntoView({ behavior: "smooth", block: "start" });
    };
    n.el.addEventListener("click", go);
    n.el.addEventListener("keydown", (e) => { if (e.key === "Enter") go(); });
  }

  // ---- filter: list and map together ----
  const input = document.getElementById("source-filter");
  const chips = [...document.querySelectorAll(".chip")];
  const items = [...document.querySelectorAll("#source-list .source-item")];
  const empty = document.getElementById("source-empty");
  const byId = new Map(nodes.filter((n) => n.kind === "source").map((n) => [n.id, n]));
  let pillar = "";

  function apply() {
    const terms = input.value.toLowerCase().split(/\s+/).filter(Boolean);
    const filtering = terms.length > 0 || pillar !== "";
    let shown = 0;
    const visiblePosts = new Set();
    for (const item of items) {
      const match = (!pillar || item.dataset.pillars.split("|").includes(pillar)) &&
        terms.every((t) => item.dataset.text.includes(t));
      item.hidden = !match;
      const n = byId.get(item.id);
      if (n) {
        n.el.classList.toggle("dim", filtering && !match);
        if (match) n.links.forEach((p) => visiblePosts.add(p));
      }
      if (match) shown++;
    }
    for (const n of nodes) if (n.kind === "post") n.el.classList.toggle("dim", filtering && !visiblePosts.has(n));
    for (const l of links) l.el.classList.toggle("dim", filtering && (l.a.el.classList.contains("dim") || l.b.el.classList.contains("dim")));
    for (const n of nodes) if (n.label) n.label.classList.toggle("dim", n.el.classList.contains("dim"));
    empty.hidden = shown > 0;
  }
  input.addEventListener("input", apply);
  for (const chip of chips) {
    chip.addEventListener("click", () => {
      pillar = chip.dataset.pillar;
      chips.forEach((c) => c.setAttribute("aria-pressed", String(c === chip)));
      apply();
    });
  }
  const q = new URLSearchParams(location.search).get("q");
  if (q) { input.value = q; apply(); }
})();

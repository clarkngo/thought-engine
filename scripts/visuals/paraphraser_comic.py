"""Visual for "Afraid of the Detector, Rewritten by the Paraphraser" (2026-12-17, practice). Writes visual.svg.

Layout: three-panel comic, fear → paraphraser → cost. Panel 1: a student wonders if the detector robot will flag the
writing. Panel 2: a paraphraser robot swaps technical terms for synonyms, one row at a time (strike, then the red
synonym). Panel 3: the paper now carries the wrong terms. Below: the fix, a shared glossary of the standard terms.
Terms are from Clark's real team paper (Dec 2026). Detector claim: Weber-Wulff et al., IJEI 2023. No takeaway panel.
"""
from pathlib import Path

from handoff import ROBOT
from people import PROFESSOR, QUESTION, STUDENT
from pixel import ACCENT, ALERT, INK, SUCCESS, document, sprite, title

OUT = Path(__file__).resolve().parents[2] / "content/posts/2026-12-17-afraid-of-the-detector/visual.svg"
GRAY = "#5d6470"
TOP, PW, PH = 290, 300, 440
XS = [60, 390, 720]
SWAPS = [("fraud", "scams"), ("allow-listed", "white-listed"), ("investigation", "detective")]

STYLE = """    .q { animation: q 6s steps(1) infinite; }
    @keyframes q { 0% { opacity: 0; } 8% { opacity: 1; } }
""" + "".join(
    f"""    .s{i} {{ animation: s{i} 6s steps(1) infinite; }}
    @keyframes s{i} {{ 0% {{ opacity: 0; }} {20 + i * 10}% {{ opacity: 1; }} }}
""" for i in range(3)
) + """    .cost { animation: cost 6s steps(1) infinite; }
    @keyframes cost { 0% { opacity: 0.15; } 55% { opacity: 1; } }
    .huh { animation: huh 6s steps(1) infinite; }
    @keyframes huh { 0% { opacity: 0; } 65% { opacity: 1; } }
    .fix { animation: fix 6s steps(1) infinite; }
    @keyframes fix { 0% { opacity: 0.15; } 78% { opacity: 1; } }
"""


def panel(x, kicker, color):
    return f"""
  <rect x="{x + 8}" y="{TOP + 8}" width="{PW}" height="{PH}" fill="{color}"/>
  <rect x="{x}" y="{TOP}" width="{PW}" height="{PH}" fill="#fff" stroke="{INK}" stroke-width="4"/>
  <text x="{x + 22}" y="{TOP + 42}" font-size="22" font-weight="800" fill="{color}" letter-spacing="2">{kicker}</text>"""


def caption(x, l1, l2):
    return f"""
  <text x="{x + 22}" y="{TOP + PH - 62}" font-size="23" font-weight="800" fill="{INK}">{l1}</text>
  <text x="{x + 22}" y="{TOP + PH - 30}" font-size="23" font-weight="800" fill="{INK}">{l2}</text>"""


def main():
    body = title("Afraid of the detector.", "Rewritten by the paraphraser.", "A real team paper: the tool swapped our technical terms for synonyms")

    a, b, c = XS
    # 1 · the fear
    body += panel(a, "1 · THE FEAR", INK)
    body += f"""
  {sprite(STUDENT, a + 30, TOP + 190, 8)}
  <g class="q">{sprite(QUESTION, a + 52, TOP + 80, 7)}</g>
  {sprite(ROBOT, a + 170, TOP + 190, 8)}
  <rect x="{a + 154}" y="{TOP + 150}" width="134" height="32" fill="{INK}"/>
  <text x="{a + 221}" y="{TOP + 173}" font-size="22" font-weight="800" fill="#fff" text-anchor="middle">DETECTOR</text>"""
    body += caption(a, "Will it flag", "my writing?")

    # 2 · the paraphraser: strike the term, then the synonym appears
    body += panel(b, "2 · PARAPHRASER", ALERT)
    for i, (term, swap) in enumerate(SWAPS):
        y = TOP + 96 + i * 72
        w = len(term) * 11.5
        body += f"""
  <text x="{b + 22}" y="{y}" font-size="23" font-weight="800" fill="{INK}">{term}</text>
  <g class="s{i}"><rect x="{b + 18}" y="{y - 10}" width="{w:.0f}" height="4" fill="{ALERT}"/>
  <text x="{b + 22}" y="{y + 30}" font-size="23" font-weight="800" fill="{ALERT}">→ {swap}</text></g>"""
    body += f"\n  {sprite(ROBOT, b + 200, TOP + 246, 7)}"
    body += caption(b, "Swaps the terms", "for synonyms.")

    # 3 · the cost
    body += panel(c, "3 · THE COST", ACCENT)
    body += f"""
  <g class="cost"><rect x="{c + 22}" y="{TOP + 66}" width="256" height="150" fill="#f7f5f0" stroke="{INK}" stroke-width="3"/>
  <text x="{c + 36}" y="{TOP + 104}" font-size="22" font-weight="800" fill="{ALERT}">home-installed LLM</text>
  <text x="{c + 36}" y="{TOP + 142}" font-size="22" font-weight="800" fill="{ALERT}">detective agent</text>
  <text x="{c + 36}" y="{TOP + 180}" font-size="22" font-weight="800" fill="{ALERT}">white-listed tools</text></g>
  {sprite(PROFESSOR, c + 110, TOP + 240, 7)}
  <g class="huh">{sprite(QUESTION, c + 200, TOP + 222, 5)}</g>"""
    body += caption(c, "Not more human.", "Less precise.")

    # the fix: a shared glossary
    body += f"""
  <text x="60" y="800" font-size="22" font-weight="800" fill="{GRAY}" letter-spacing="2">THE FIX: A SHARED GLOSSARY, NOT A VERDICT</text>
  <g class="fix">"""
    x = 60
    for term in ["fraud", "locally hosted LLM", "allow-listed", "investigation agent"]:
        w = len(term) * 13 + 32
        body += f"""
  <rect x="{x}" y="822" width="{w}" height="48" fill="{SUCCESS}"/>
  <text x="{x + 16}" y="854" font-size="23" font-weight="800" fill="#fff">{term}</text>"""
        x += w + 14
    body += f"""</g>
  <text x="60" y="934" font-size="26" font-weight="800" fill="{INK}">Detectors tested: "neither accurate nor reliable."</text>
  <text x="60" y="1010" font-size="22" fill="{GRAY}">Weber-Wulff et al., International Journal for Educational Integrity 2023 (14 tools).</text>"""

    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(document(body, STYLE, "Generated by scripts/visuals/paraphraser_comic.py. One 6s loop."))
    print(f"Wrote {OUT}")


if __name__ == "__main__":
    main()

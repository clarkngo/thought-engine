"""Visual for "Diligence: AI Helped Me Gather. My Name Went on the Briefing." (2026-12-24, practice). Writes visual.svg.

Layout: a stage flow in three columns, Gather -> Verify -> Publish, from Clark's own briefing process (personal and
institutional details left out). Gather: a robot surfaces a vendor claim card. Verify: a person checks it; the card
gets an UNVERIFIED stamp and an independent-trial card appears. Publish: the briefing headline flips from EFFICIENCY
to ACCOUNTABILITY, with a disclosure line. Trial: Adams et al., Journal of Experimental Criminology (2024).
4D tracker highlights Diligence. No takeaway panel.
"""
from pathlib import Path

from fourd import tracker
from handoff import ROBOT
from people import STUDENT
from pixel import ACCENT, ALERT, INK, SUCCESS, document, pixel_arrow, sprite, title

OUT = Path(__file__).resolve().parents[2] / "content/posts/2026-12-24-diligence-my-name-on-the-briefing/visual.svg"
GRAY = "#5d6470"
COLS = [(60, "1 · GATHER", INK), (400, "2 · VERIFY", ACCENT), (740, "3 · PUBLISH", SUCCESS)]
W, TOP, H = 280, 330, 520

STYLE = """    .claim { animation: claim 6s steps(1) infinite; }
    @keyframes claim { 0% { opacity: 0; } 8% { opacity: 1; } }
    .stamp { animation: stamp 6s steps(1) infinite; }
    @keyframes stamp { 0% { opacity: 0; } 30% { opacity: 1; } }
    .trial { animation: trial 6s steps(1) infinite; }
    @keyframes trial { 0% { opacity: 0; } 42% { opacity: 1; } }
    .old { animation: old 6s steps(1) infinite; }
    @keyframes old { 0% { opacity: 1; } 60% { opacity: 0; } }
    .new { animation: new 6s steps(1) infinite; }
    @keyframes new { 0% { opacity: 0; } 60% { opacity: 1; } }
    .disc { animation: disc 6s steps(1) infinite; }
    @keyframes disc { 0% { opacity: 0; } 72% { opacity: 1; } }
"""


def column(x, label, color):
    return f"""
  <rect x="{x + 8}" y="{TOP + 8}" width="{W}" height="{H}" fill="{color}"/>
  <rect x="{x}" y="{TOP}" width="{W}" height="{H}" fill="#fff" stroke="{INK}" stroke-width="4"/>
  <text x="{x + 20}" y="{TOP + 40}" font-size="22" font-weight="800" fill="{color}" letter-spacing="2">{label}</text>"""


def main():
    body = title("AI helped me gather.", "My name went on the briefing.", "Briefings on AI for first responders and maritime operations")
    body += tracker("Diligence")
    body += "".join(column(*c) for c in COLS)
    body += pixel_arrow(346, 382, TOP + 260) + pixel_arrow(686, 722, TOP + 260)

    # 1 gather: robot + vendor claim
    x = 60
    body += f"""
  {sprite(ROBOT, x + 92, TOP + 70, 8)}
  <g class="claim"><rect x="{x + 20}" y="{TOP + 200}" width="240" height="120" fill="#f7f5f0" stroke="{INK}" stroke-width="3"/>
  <text x="{x + 36}" y="{TOP + 232}" font-size="22" font-weight="800" fill="{GRAY}">VENDOR CLAIM</text>
  <text x="{x + 36}" y="{TOP + 268}" font-size="24" font-weight="800" fill="{INK}">Police reports in</text>
  <text x="{x + 36}" y="{TOP + 300}" font-size="24" font-weight="800" fill="{INK}">under a minute</text></g>
  <text x="{x + 20}" y="{TOP + 380}" font-size="23" font-weight="800" fill="{INK}">AI search surfaces</text>
  <text x="{x + 20}" y="{TOP + 410}" font-size="23" font-weight="800" fill="{INK}">claims fast.</text>"""

    # 2 verify: person, UNVERIFIED stamp, independent trial
    x = 400
    body += f"""
  {sprite(STUDENT, x + 100, TOP + 64, 8)}
  <g class="stamp"><rect x="{x + 30}" y="{TOP + 200}" width="220" height="50" fill="#fff" stroke="{ALERT}" stroke-width="5" transform="rotate(-5 {x + 140} {TOP + 225})"/>
  <text x="{x + 140}" y="{TOP + 234}" font-size="26" font-weight="800" fill="{ALERT}" text-anchor="middle" letter-spacing="2" transform="rotate(-5 {x + 140} {TOP + 225})">UNVERIFIED</text></g>
  <g class="trial"><rect x="{x + 20}" y="{TOP + 272}" width="240" height="186" fill="{ACCENT}"/>
  <text x="{x + 36}" y="{TOP + 304}" font-size="22" font-weight="800" fill="#fff">INDEPENDENT RCT</text>
  <text x="{x + 36}" y="{TOP + 340}" font-size="24" font-weight="800" fill="#fff">85 officers,</text>
  <text x="{x + 36}" y="{TOP + 370}" font-size="24" font-weight="800" fill="#fff">755 reports:</text>
  <text x="{x + 36}" y="{TOP + 408}" font-size="24" font-weight="800" fill="#fff">no significant</text>
  <text x="{x + 36}" y="{TOP + 438}" font-size="24" font-weight="800" fill="#fff">time saved</text></g>"""

    # 3 publish: briefing headline flips, disclosure line
    x = 740
    body += f"""
  <rect x="{x + 20}" y="{TOP + 70}" width="240" height="300" fill="#f7f5f0" stroke="{INK}" stroke-width="3"/>
  <text x="{x + 36}" y="{TOP + 104}" font-size="22" font-weight="800" fill="{GRAY}">BRIEFING</text>
  <g class="old"><text x="{x + 36}" y="{TOP + 150}" font-size="28" font-weight="800" fill="{GRAY}">EFFICIENCY</text></g>
  <g class="new"><text x="{x + 36}" y="{TOP + 150}" font-size="22" font-weight="800" fill="{SUCCESS}">ACCOUNTABILITY</text>
  <text x="{x + 36}" y="{TOP + 190}" font-size="22" fill="{INK}">Who reviews</text>
  <text x="{x + 36}" y="{TOP + 220}" font-size="22" fill="{INK}">Who signs</text>
  <text x="{x + 36}" y="{TOP + 250}" font-size="22" fill="{INK}">What's off-limits</text></g>
  <g class="disc"><rect x="{x + 36}" y="{TOP + 284}" width="208" height="68" fill="{SUCCESS}"/>
  <text x="{x + 50}" y="{TOP + 312}" font-size="22" font-weight="800" fill="#fff">Says which AI</text>
  <text x="{x + 50}" y="{TOP + 340}" font-size="22" font-weight="800" fill="#fff">did what</text></g>
  <text x="{x + 20}" y="{TOP + 410}" font-size="23" font-weight="800" fill="{INK}">Every claim traced</text>
  <text x="{x + 20}" y="{TOP + 440}" font-size="23" font-weight="800" fill="{INK}">to its source.</text>"""

    body += f"""
  <text x="60" y="934" font-size="30" font-weight="800" fill="{INK}">Diligence: own what goes out, <tspan fill="{ACCENT}">and say how it was made.</tspan></text>
  <text x="60" y="1010" font-size="22" fill="{GRAY}">Trial: Adams et al., Journal of Experimental Criminology (2024). Preregistered RCT.</text>"""

    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(document(body, STYLE, "Generated by scripts/visuals/diligence_flow.py. One 6s loop."))
    print(f"Wrote {OUT}")


if __name__ == "__main__":
    main()

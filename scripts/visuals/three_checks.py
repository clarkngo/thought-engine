"""Visual for "My AI Agents Did What I Asked. I Still Added Three Checks." (2027-01-07). Writes visual.svg.

Layout: three-panel comic (practice post; Mon timeline, Tue giant number, Wed office, Fri carousel).
Each panel: it looked done → the gap shows → the check added.
  1 · The record: the schedule file says DONE; the robot checks the real queue and finds it empty.
  2 · The approval: one robot relays "approved"; the other won't act on a relayed approval and asks Clark directly.
  3 · The render: the frame builds with no errors, but the robot covers a label; a frame check moves it.
Moments are Clark's own (confirmed Dec 23). No takeaway panel. One 6s loop.
"""
from pathlib import Path

from handoff import ROBOT
from people import CHECK
from pixel import ACCENT, ALERT, INK, SUCCESS, document, sprite, title

OUT = Path(__file__).resolve().parents[2] / "content/posts/2027-01-07-three-checks-i-added/visual.svg"
GRAY = "#5d6470"
TOP, PW, PH = 290, 300, 460
XS = [60, 390, 720]


def reveal(name, at):
    """Hidden until `at`% of the loop, then shown to the end (resets each loop)."""
    return f"""    .{name} {{ animation: {name} 6s steps(1) infinite; }}
    @keyframes {name} {{ 0% {{ opacity: 0; }} {at}% {{ opacity: 1; }} }}
"""


STYLE = (
    reveal("p1", 10) + reveal("f1", 24)
    + reveal("p2", 38) + reveal("f2", 52)
    + reveal("f3", 80)
    + """    .move { animation: move 6s steps(1) infinite; }
    @keyframes move { 0% { transform: translateX(0); } 80% { transform: translateX(80px); } }
    .p3 { animation: p3 6s steps(1) infinite; }
    @keyframes p3 { 0% { opacity: 0; } 66% { opacity: 1; } 80% { opacity: 0; } }
    .stale { animation: stale 6s steps(1) infinite; }
    @keyframes stale { 0% { opacity: 1; } 24% { opacity: 0.3; } }
"""
)


def panel(x, kicker, color):
    return f"""
  <rect x="{x + 8}" y="{TOP + 8}" width="{PW}" height="{PH}" fill="{color}"/>
  <rect x="{x}" y="{TOP}" width="{PW}" height="{PH}" fill="#fff" stroke="{INK}" stroke-width="4"/>
  <text x="{x + 22}" y="{TOP + 42}" font-size="22" font-weight="800" fill="{color}" letter-spacing="2">{kicker}</text>"""


def caption(x, l1, l2, cls):
    return f"""
  <text x="{x + 22}" y="{TOP + PH - 66}" font-size="23" font-weight="800" fill="{INK}">{l1}</text>
  <g class="{cls}"><text x="{x + 22}" y="{TOP + PH - 30}" font-size="23" font-weight="800" fill="{SUCCESS}">{l2}</text></g>"""


def tag(x, y, w, text, fill, color="#fff"):
    return f"""<rect x="{x}" y="{y}" width="{w}" height="44" fill="{fill}"/>
  <text x="{x + w / 2}" y="{y + 30}" font-size="22" font-weight="800" fill="{color}" text-anchor="middle">{text}</text>"""


def main():
    body = title("My agents did what I asked.", "I still added three checks.",
                 "Three moments from my own AI workflow this week.")
    a, b, c = XS

    # 1 · the record
    body += panel(a, "1 · THE RECORD", INK)
    body += f"""
  <rect x="{a + 22}" y="{TOP + 70}" width="256" height="60" fill="#fff" stroke="{INK}" stroke-width="3"/>
  <text x="{a + 36}" y="{TOP + 108}" font-size="22" font-weight="800" fill="{INK}">Schedule file:</text>
  <g class="stale"><rect x="{a + 190}" y="{TOP + 82}" width="76" height="36" fill="{SUCCESS}"/>
  <text x="{a + 228}" y="{TOP + 108}" font-size="20" font-weight="800" fill="#fff" text-anchor="middle">DONE</text></g>
  <g class="bob">{sprite(ROBOT, a + 22, TOP + 170, 8)}</g>
  <text x="{a + 150}" y="{TOP + 166}" font-size="20" font-weight="800" fill="{GRAY}" letter-spacing="1">REAL QUEUE</text>
  <rect x="{a + 150}" y="{TOP + 178}" width="128" height="96" fill="#fff" stroke="{INK}" stroke-width="3" stroke-dasharray="10 8"/>
  <g class="p1"><text x="{a + 214}" y="{TOP + 234}" font-size="24" font-weight="800" fill="{ALERT}" text-anchor="middle">empty</text></g>"""
    body += caption(a, "The record said done.", "Now: check the queue.", "f1")

    # 2 · the approval
    body += panel(b, "2 · THE APPROVAL", ALERT)
    body += f"""
  {tag(b + 22, TOP + 70, 220, "Relayed: approved", ACCENT)}
  <rect x="{b + 40}" y="{TOP + 114}" width="16" height="16" fill="{ACCENT}"/>
  {sprite(ROBOT, b + 22, TOP + 178, 8)}
  {sprite(ROBOT, b + 182, TOP + 178, 8)}
  <g class="p2">{tag(b + 98, TOP + 126, 180, "Not from Clark.", ALERT)}</g>
  <g class="f2">{tag(b + 70, TOP + 292, 208, "Asks me directly", SUCCESS)}</g>"""
    body += caption(b, "A secondhand yes.", "Now: I approve directly.", "f2")

    # 3 · the render
    fx, fy = c + 22, TOP + 70
    body += panel(c, "3 · THE RENDER", ACCENT)
    body += f"""
  <rect x="{fx}" y="{fy}" width="256" height="200" fill="#f7f5f0" stroke="{INK}" stroke-width="3"/>
  <text x="{fx + 12}" y="{fy + 30}" font-size="20" font-weight="800" fill="{SUCCESS}">Built: 0 errors</text>
  <path d="M{fx + 16} {fy + 176} L{fx + 120} {fy + 120} L{fx + 236} {fy + 64}" stroke="{ACCENT}" stroke-width="6" fill="none"/>
  <text x="{fx + 96}" y="{fy + 104}" font-size="22" font-weight="800" fill="{INK}">label</text>
  <g class="move">{sprite(ROBOT, fx + 90, fy + 80, 5)}</g>
  <g class="p3"><rect x="{fx + 80}" y="{fy + 70}" width="80" height="80" fill="none" stroke="{ALERT}" stroke-width="5"/></g>
  <g class="f3">{sprite(CHECK, fx + 200, fy + 226, 6)}</g>"""
    body += caption(c, "No errors. Still wrong.", "Now: check every frame.", "f3")

    body += f"""
  <text x="60" y="838" font-size="30" font-weight="800" fill="{INK}">None of these was the agent being incapable.</text>
  <text x="60" y="884" font-size="30" font-weight="800" fill="{ACCENT}">Each needed a check in the right place.</text>
  <text x="60" y="1010" font-size="22" fill="{GRAY}">Part of a week on AI that is capable once vs. reliable every time.</text>"""

    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(document(body, STYLE, "Generated by scripts/visuals/three_checks.py. One 6s loop."))
    print(f"Wrote {OUT}")


if __name__ == "__main__":
    main()

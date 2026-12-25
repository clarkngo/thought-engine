"""Visual for "AI Can Finish a Two-Hour Task. Half the Time." (2027-01-04, research). Writes visual.svg.

Layout: a timeline (2019 -> 2025) on a log scale of task length (human time). A blue line for the 50% time horizon
climbs from GPT-2 (2 seconds) to o3 (about 110 minutes), the two anchor points METR reports. A parallel orange line
for the 80% horizon sits about 5x lower (METR: 4-6x shorter, similar doubling time). The lines are schematic trends
between real anchors, not plotted model data. A pixel robot at the top of the blue line flips a coin.
Source: Kwa, West, Becker et al. (METR), arXiv 2503.14499 v4 (2026). No takeaway panel.
"""
from math import log10
from pathlib import Path

from handoff import ROBOT
from pixel import ACCENT, ALERT, INK, document, sprite, title

OUT = Path(__file__).resolve().parents[2] / "content/posts/2027-01-04-two-hour-task-half-the-time/visual.svg"
GRAY = "#5d6470"
L, R, T, B = 150, 820, 300, 820           # plot box
T0, T1 = 2019.0, 2025.4                   # years on x
S0, S1 = 0.5, 4 * 3600                    # seconds on y (log): 0.5 s .. 4 h

COIN = """
.XXXX.
XAAAAX
XAYAAX
XAAAAX
XAAAAX
.XXXX.
"""


def x(year):
    return L + (year - T0) / (T1 - T0) * (R - L)


def y(seconds):
    return B - (log10(seconds) - log10(S0)) / (log10(S1) - log10(S0)) * (B - T)


STYLE = """    .l50 { stroke-dasharray: 900; animation: l50 6s steps(12) infinite; }
    @keyframes l50 { 0% { stroke-dashoffset: 900; } 40%, 100% { stroke-dashoffset: 0; } }
    .l80 { animation: l80 6s steps(1) infinite; }
    @keyframes l80 { 0% { opacity: 0; } 50% { opacity: 1; } }
    .gap { animation: gap 6s steps(1) infinite; }
    @keyframes gap { 0% { opacity: 0; } 62% { opacity: 1; } }
    .coin { animation: coin 1s steps(1) infinite; }
    @keyframes coin { 0% { transform: translateY(0); } 50% { transform: translateY(-14px); } }
"""


def main():
    body = title("AI can finish a two-hour task.", "Half the time.",
                 "Length of tasks AI agents complete, measured in skilled-human time")

    # gridlines for readable task lengths
    for sec, label in [(1, "1 sec"), (60, "1 min"), (600, "10 min"), (3600, "1 hour")]:
        body += (f'\n  <line x1="{L}" y1="{y(sec):.0f}" x2="{R}" y2="{y(sec):.0f}" stroke="#dcd8cd" stroke-width="2"/>'
                 f'<text x="{L - 12}" y="{y(sec) + 8:.0f}" font-size="22" fill="{GRAY}" text-anchor="end">{label}</text>')
    for yr in (2019, 2021, 2023, 2025):
        body += f'\n  <text x="{x(yr):.0f}" y="{B + 36}" font-size="22" fill="{GRAY}" text-anchor="middle">{yr}</text>'
    body += f'\n  <line x1="{L}" y1="{B}" x2="{R}" y2="{B}" stroke="{INK}" stroke-width="3"/>'

    # anchors: GPT-2 2 s (2019), o3 ~110 min (2025); 80% line ~5x lower
    x0, y0 = x(2019.15), y(2)
    x1, y1 = x(2025.3), y(110 * 60)
    f = log10(5) / (log10(S1) - log10(S0)) * (B - T)
    xs = x(2019.6)                                   # start the 80% line inside the plot
    ys = y0 + f + (y1 - y0) * (xs - x0) / (x1 - x0)
    body += f"""
  <line class="l50" x1="{x0:.0f}" y1="{y0:.0f}" x2="{x1:.0f}" y2="{y1:.0f}" stroke="{ACCENT}" stroke-width="8"/>
  <g class="l80"><line x1="{xs:.0f}" y1="{ys:.0f}" x2="{x1:.0f}" y2="{y1 + f:.0f}" stroke="{ALERT}" stroke-width="8" stroke-dasharray="18 10"/></g>
  <rect x="{x0 - 8:.0f}" y="{y0 - 8:.0f}" width="16" height="16" fill="{ACCENT}"/>
  <text x="{x0 - 12:.0f}" y="{y0 - 96:.0f}" font-size="22" font-weight="800" fill="{INK}">GPT-2: 2 sec</text>
  <rect x="{x1 - 8:.0f}" y="{y1 - 8:.0f}" width="16" height="16" fill="{ACCENT}"/>
  <text x="{x1 - 18:.0f}" y="{y1 - 22:.0f}" font-size="22" font-weight="800" fill="{INK}" text-anchor="end">o3: ~110 min</text>"""

    # gap bracket at the right end
    gx = x1 + 30
    body += f"""
  <g class="gap"><line x1="{gx:.0f}" y1="{y1:.0f}" x2="{gx:.0f}" y2="{y1 + f:.0f}" stroke="{INK}" stroke-width="4"/>
  <line x1="{gx - 10:.0f}" y1="{y1:.0f}" x2="{gx + 10:.0f}" y2="{y1:.0f}" stroke="{INK}" stroke-width="4"/>
  <line x1="{gx - 10:.0f}" y1="{y1 + f:.0f}" x2="{gx + 10:.0f}" y2="{y1 + f:.0f}" stroke="{INK}" stroke-width="4"/>
  <text x="{gx + 20:.0f}" y="{y1 + f / 2 - 6:.0f}" font-size="26" font-weight="800" fill="{ALERT}">4–6x</text>
  <text x="{gx + 20:.0f}" y="{y1 + f / 2 + 24:.0f}" font-size="22" font-weight="800" fill="{ALERT}">shorter</text></g>"""

    # robot + coin above the top of the 50% line
    body += f"""
  {sprite(ROBOT, 600, 660, 6)}
  <g class="coin">{sprite(COIN, 684, 640, 6)}</g>"""

    # legend
    body += f"""
  <rect x="{L + 20}" y="{T + 10}" width="40" height="8" fill="{ACCENT}"/>
  <text x="{L + 72}" y="{T + 22}" font-size="22" font-weight="800" fill="{ACCENT}">Done 50% of the time</text>
  <g class="l80"><rect x="{L + 20}" y="{T + 46}" width="40" height="8" fill="{ALERT}"/>
  <text x="{L + 72}" y="{T + 58}" font-size="22" font-weight="800" fill="{ALERT}">Done 80% of the time</text></g>
  <text x="60" y="934" font-size="28" font-weight="800" fill="{INK}">The headline is a coin flip. <tspan fill="{ACCENT}">Plan around the 80% line.</tspan></text>
  <text x="60" y="1012" font-size="22" fill="{GRAY}">METR, arXiv 2503.14499 (v4, 2026). Anchors from the paper; lines schematic.</text>"""

    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(document(body, STYLE, "Generated by scripts/visuals/half_the_time.py. One 6s loop."))
    print(f"Wrote {OUT}")


if __name__ == "__main__":
    main()

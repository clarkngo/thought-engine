"""Shared 4D tracker for the AI Fluency week (Dec 21-25, 2026).

The 4D AI Fluency Framework is by Rick Dakan and Joseph Feller (with Anthropic, 2025; CC BY-NC-SA 4.0).
`tracker(active)` draws four small tiles under the title, in the framework's order, with the day's D filled in.
"""
from pixel import ACCENT, INK

DS = ["Delegation", "Description", "Discernment", "Diligence"]
GRAY = "#5d6470"


def tracker(active, y=262, x0=100):
    out, x = "", x0
    for i, d in enumerate(DS):
        w = 56 + len(d) * 13
        on = d == active
        out += (f'\n  <rect x="{x}" y="{y}" width="{w}" height="38" fill="{ACCENT if on else "#fff"}" stroke="{ACCENT if on else "#c9c4b8"}" stroke-width="3"/>'
                f'<text x="{x + w / 2:.0f}" y="{y + 27}" font-size="22" font-weight="800" fill="{"#fff" if on else GRAY}" text-anchor="middle">{i + 1} · {d}</text>')
        x += w + 10
    return out

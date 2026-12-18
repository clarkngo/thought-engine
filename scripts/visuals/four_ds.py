"""Carousel for "The 4Ds of AI Fluency, and How You'd Show Each" (2026-12-25): re-angle of the Dec 21-24 week.

The 4D AI Fluency Framework is by Rick Dakan and Joseph Feller (with Anthropic, 2025; CC BY-NC-SA 4.0). The "show"
lines are Clark's suggestions, not part of the framework. Cover, one slide per D (in the framework's order), and a
closing line. Writes static slide SVGs into the post's slides/ folder:

    npm run carousel -- content/posts/2026-12-25-the-4ds-how-to-show-each
"""
from pathlib import Path

from five_moves import actor, bubble, scene_card, text_lines
from handoff import ROBOT
from people import ANSWER, CERT, CHECK, CODE, PROFESSOR, QUESTION, STEPS, STUDENT
from pixel import ACCENT, ALERT, INK, document

OUT = Path(__file__).resolve().parents[2] / "content/posts/2026-12-25-the-4ds-how-to-show-each/slides"
GRAY = "#5d6470"
TOTAL = 6
DS = ["Delegation", "Description", "Discernment", "Diligence"]


def footer(n):
    dots = "".join(
        f'<rect x="{60 + i * 34}" y="1000" width="22" height="22" fill="{ACCENT if i == n else "#d8d4c9"}"/>'
        for i in range(TOTAL)
    )
    arrow = f'<text x="1020" y="1020" font-size="30" font-weight="800" fill="{ACCENT}" text-anchor="end">→</text>' if n < TOTAL - 1 else ""
    return f"""
  {dots}
  <text x="{1020 if n == TOTAL - 1 else 970}" y="1019" font-size="24" font-weight="700" fill="{GRAY}" text-anchor="end">Clark Ngo</text>
  {arrow}"""


# (show line, what it means, scene, evidence lines, source)
SLIDES = [
    (["Show a task map."], "Deciding whether, when, and how to use AI.",
     actor(STUDENT, 190) + bubble(STEPS, 330) + actor(ROBOT, 650),
     ["What you give AI, what you keep, and why.", "Consultants using AI were 19% less likely to be", "right on a task just outside its frontier."],
     "Dell'Acqua et al., HBS Working Paper 24-013 (2023)"),
    (["Show a spec that", "defines “done.”"], "Communicating what you actually want.",
     actor(STUDENT, 190) + bubble(CODE, 330) + actor(ROBOT, 650) + bubble(QUESTION, 790),
     ["57% of coding-agent patches that passed", "the tests still differed in function from", "the human-written fix."],
     "Wang, Yang, Lieret et al., arXiv 2608.12355 (2026); two AI judges"),
    (["Show an error", "you caught."], "Judging whether the AI is actually right.",
     actor(PROFESSOR, 190) + bubble(CHECK, 330) + actor(ROBOT, 650) + bubble(ANSWER, 790),
     ["When a purported AI was wrong, very", "experienced radiologists fell from 82.3%", "to 45.5% correct."],
     "Dratsch et al., Radiology (2023). 27 radiologists."),
    (["Show what you", "disclosed and own."], "Choosing AI thoughtfully, being open about it, owning the output.",
     actor(STUDENT, 190) + bubble(CERT, 330) + actor(ROBOT, 650),
     ["Vendors promised police reports in under a", "minute. An independent trial (85 officers) found", "no significant time saved. Label what's unverified."],
     "Adams et al., Journal of Experimental Criminology (2024); last line is my read"),
]


def cover():
    tiles = ""
    for i, d in enumerate(DS):
        x = 60 + i * 245
        tiles += (f'<rect x="{x + 8}" y="{528}" width="225" height="120" fill="{INK}"/>'
                  f'<rect x="{x}" y="520" width="225" height="120" fill="{ACCENT if i else ACCENT}" stroke="{INK}" stroke-width="4"/>'
                  f'<text x="{x + 20}" y="570" font-size="26" font-weight="800" fill="#fff">D{i + 1}</text>'
                  f'<text x="{x + 20}" y="610" font-size="26" font-weight="800" fill="#fff">{d}</text>')
    return f"""
  <rect x="60" y="120" width="16" height="300" fill="{ACCENT}"/>
  <text x="100" y="196" font-size="72" font-weight="800" fill="{INK}">AI fluency is</text>
  <text x="100" y="282" font-size="72" font-weight="800" fill="{INK}">four skills.</text>
  <text x="100" y="368" font-size="48" font-weight="800" fill="{ALERT}">Prompting is part of one.</text>
  <text x="100" y="420" font-size="28" fill="{GRAY}">How would you show each?</text>
  {tiles}""" + text_lines(["The 4D AI Fluency Framework", "by Rick Dakan and Joseph Feller."], 760, 36, INK, 700) + text_lines(
        ["Here's the evidence for each, from this week."], 900, 32, ACCENT, 800)


def slide(i):
    show, means, scene, evidence, source = SLIDES[i]
    return (
        f'\n  <text x="60" y="96" font-size="24" font-weight="800" fill="{GRAY}" letter-spacing="2">D{i + 1} OF 4 · {DS[i].upper()}</text>'
        + text_lines(show, 176, 72, ACCENT, 800, 84)
        + scene_card(scene)
        + text_lines(evidence, 722, 34, INK, 600, 46)
        + f'\n  <text x="60" y="880" font-size="24" font-style="italic" fill="{GRAY}">{DS[i]}: {means}</text>'
        + f'\n  <text x="60" y="934" font-size="22" fill="{GRAY}">{source}</text>'
    )


def closing():
    return (
        text_lines(["A prompt is", "not a portfolio."], 220, 110, ACCENT, 800, 124)
        + text_lines(["Show the map, the spec,", "the catch, and the record."], 520, 50, INK, 800, 66)
        + text_lines(["Which D is hardest to", "show in your field?"], 760, 44, ALERT, 800, 58)
        + f'\n  <text x="60" y="920" font-size="22" fill="{GRAY}">4D AI Fluency Framework © 2025 Dakan, Feller &amp; Anthropic, CC BY-NC-SA 4.0.</text>'
    )


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    slides = [cover()] + [slide(i) for i in range(4)] + [closing()]
    for n, body in enumerate(slides):
        path = OUT / f"slide-{n + 1}.svg"
        path.write_text(document(body + footer(n), "", "Generated by scripts/visuals/four_ds.py."))
        print(f"Wrote {path}")


if __name__ == "__main__":
    main()

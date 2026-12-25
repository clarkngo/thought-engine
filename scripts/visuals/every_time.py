"""Carousel for "Design for Every Time, Not Once" (2027-01-08, re-angle of the Jan 4-6 week).

Five design moves for putting AI agents to work, each paired with evidence from an earlier post this week (named on
the slide). Cover, one slide per move, and a closing slide. Writes static slide SVGs into the post's slides/ folder:

    npm run carousel -- content/posts/2027-01-08-design-for-every-time
"""
from pathlib import Path

from five_moves import actor, bubble, scene_card, text_lines
from handoff import CRATE, ROBOT
from people import ANSWER, CHECK, PROFESSOR, QUESTION, STEPS
from pixel import ACCENT, ALERT, INK, SUCCESS, document

OUT = Path(__file__).resolve().parents[2] / "content/posts/2027-01-08-design-for-every-time/slides"
GRAY = "#5d6470"
TOTAL = 7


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


# (move, what it looks like, scene, evidence lines, source)
SLIDES = [
    (["Size the task to the", "reliable horizon."], "break long work into pieces it gets right most times.",
     actor(ROBOT, 190) + bubble(STEPS, 330) + bubble(STEPS, 470) + bubble(STEPS, 610),
     ["At 80% success, the tasks agents can finish", "are 4 to 6 times shorter than the 50%", "headline (my Jan 4 post)."],
     "Kwa, West, Becker et al. (METR), arXiv 2503.14499 (2026)"),
    (["Score it on every run,", "not the best one."], "rerun the same task and count only all-correct.",
     actor(ROBOT, 190) + bubble(ANSWER, 330) + bubble(ANSWER, 470) + bubble(QUESTION, 610),
     ["GPT-4o solved 61% of retail tasks once.", "It got under 25% right on all eight", "tries (my Jan 5 post)."],
     "Yao, Shinn, Razavi &amp; Narasimhan, τ-bench, arXiv 2406.12045 (2024)"),
    (["Give it a way", "to check itself."], "tests, rubrics, or a checking script before it says done.",
     actor(ROBOT, 190) + bubble(CHECK, 330),
     ["Without clear feedback, like tests or a", "checking script, agents often couldn't tell", "if their answer was right (my Jan 4 post)."],
     "Kwa, West, Becker et al. (METR), arXiv 2503.14499 (2026)"),
    (["Check the steps,", "not just the result."], "review how it got there, not only the checkmark.",
     actor(PROFESSOR, 190) + bubble(STEPS, 330) + actor(ROBOT, 650),
     ["Stuck on a task, an agent renamed another", "user to the person it couldn't find. It looked", "finished (my Jan 6 post)."],
     "Xu et al., TheAgentCompany, arXiv 2412.14161 (2025)"),
    (["Limit what it", "can change."], "a person signs off before anything hard to undo.",
     actor(ROBOT, 190) + bubble(CRATE, 330) + actor(PROFESSOR, 650) + bubble(CHECK, 790),
     ["That shortcut only worked because the", "agent had permission to rename users", "(my Jan 6 post)."],
     "Xu et al., TheAgentCompany, arXiv 2412.14161 (2025)"),
]


def cover():
    runs = ""
    for i in range(8):
        x = 60 + i * 120
        ok = i == 0
        runs += (f'<rect x="{x + 6}" y="{526}" width="100" height="100" fill="{INK}"/>'
                 f'<rect x="{x}" y="520" width="100" height="100" fill="{SUCCESS if ok else "#fff"}" stroke="{INK}" stroke-width="4"/>'
                 f'<text x="{x + 50}" y="584" font-size="26" font-weight="800" fill="{"#fff" if ok else INK}" text-anchor="middle">{"✓" if ok else "?"}</text>')
    return f"""
  <rect x="60" y="120" width="16" height="300" fill="{ACCENT}"/>
  <text x="100" y="196" font-size="66" font-weight="800" fill="{INK}">Design AI agents</text>
  <text x="100" y="278" font-size="66" font-weight="800" fill="{INK}">for every time,</text>
  <text x="100" y="360" font-size="66" font-weight="800" fill="{ALERT}">not once.</text>
  <text x="100" y="420" font-size="30" font-weight="800" fill="{GRAY}">A demo needs one good run. Work needs all of them.</text>
  {runs}""" + text_lines(["Five design moves, each with evidence", "from this week's posts."], 760, 32, INK, 700) + text_lines(
        ["Swipe for the five."], 900, 32, ACCENT, 800)


def slide(i):
    move, looks, scene, evidence, source = SLIDES[i]
    return (
        f'\n  <text x="60" y="96" font-size="24" font-weight="800" fill="{GRAY}" letter-spacing="2">MOVE {i + 1} OF 5</text>'
        + text_lines(move, 176, 72, ACCENT, 800, 84)
        + scene_card(scene)
        + text_lines(evidence, 722, 34, INK, 600, 46)
        + f'\n  <text x="60" y="880" font-size="24" font-style="italic" fill="{GRAY}">In practice: {looks}</text>'
        + f'\n  <text x="60" y="934" font-size="22" fill="{GRAY}">{source}</text>'
    )


def closing():
    return (
        text_lines(["Capable once", "is a demo."], 200, 70, INK, 800, 84)
        + text_lines(["Right every time", "is a system."], 420, 70, ACCENT, 800, 84)
        + text_lines(["Which of the five do you", "skip most often?"], 680, 44, ALERT, 800, 58)
        + f'\n  <text x="60" y="934" font-size="22" fill="{GRAY}">Sources: METR (2026); τ-bench (2024); TheAgentCompany (2025).</text>'
    )


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    slides = [cover()] + [slide(i) for i in range(5)] + [closing()]
    for n, body in enumerate(slides):
        path = OUT / f"slide-{n + 1}.svg"
        path.write_text(document(body + footer(n), "", "Generated by scripts/visuals/every_time.py."))
        print(f"Wrote {path}")


if __name__ == "__main__":
    main()

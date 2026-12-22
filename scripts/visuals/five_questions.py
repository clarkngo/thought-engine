"""Carousel for "Five Questions a Beginner's AI Course Should Answer" (2027-01-01, re-angle of the Dec 28-30 week).

The five questions are the themes of Long & Magerko's AI literacy framework (CHI 2020). The evidence lines are callbacks
to earlier posts, each named on its slide. Cover, one slide per question, and a closing slide. Writes static slide
SVGs into the post's slides/ folder:

    npm run carousel -- content/posts/2027-01-01-five-questions-before-the-tool
"""
from pathlib import Path

from five_moves import actor, bubble, scene_card, text_lines
from handoff import ROBOT
from people import ANSWER, CHECK, CERT, PROFESSOR, QUESTION, STEPS, STUDENT
from pixel import ACCENT, ALERT, INK, document

OUT = Path(__file__).resolve().parents[2] / "content/posts/2027-01-01-five-questions-before-the-tool/slides"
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


# (question, a beginner should be able to..., scene, evidence lines, source)
SLIDES = [
    (["What is AI?"], "spot what uses AI, and what “intelligent” means.",
     actor(STUDENT, 190) + bubble(QUESTION, 330) + actor(ROBOT, 650),
     ["Many people say they know little about AI,", "yet build their own “folk theories”", "of how it works."],
     "Long &amp; Magerko, CHI 2020"),
    (["What can AI do?"], "know its strengths and weaknesses, task by task.",
     actor(STUDENT, 190) + bubble(STEPS, 330) + actor(ROBOT, 650) + bubble(ANSWER, 790),
     ["Inside its frontier, consultants with AI did", "more work, faster. Just outside it, they were", "19% less likely to be right (my Dec 21 post)."],
     "Dell'Acqua et al., HBS Working Paper 24-013 (2023)"),
    (["How does it work?"], "explain, without code, how it learns from data.",
     actor(STUDENT, 190) + bubble(QUESTION, 330) + actor(ROBOT, 650),
     ["People who understood AI less were more", "likely to see it as magical, and more eager", "to use it (my Dec 30 post)."],
     "Tully, Longoni &amp; Appel, Journal of Marketing (2025)"),
    (["How should it", "be used?"], "weigh the risks and who is accountable.",
     actor(PROFESSOR, 190) + bubble(CERT, 330) + actor(ROBOT, 650),
     ["The EU still requires companies to support", "AI literacy, but since July 2026 it sets", "no required level (my Dec 29 post)."],
     "Regulation (EU) 2026/1744, amending Article 4 of the AI Act"),
    (["How do we see it?"], "notice when we defer to it, and why.",
     actor(PROFESSOR, 190) + bubble(CHECK, 330) + actor(ROBOT, 650) + bubble(ANSWER, 790),
     ["When a purported AI was wrong, very", "experienced radiologists fell from 82.3%", "to 45.5% correct (my Dec 22 post)."],
     "Dratsch et al., Radiology (2023). 27 radiologists."),
]


def cover():
    tiles = ""
    for i in range(5):
        x = 60 + i * 192
        tiles += (f'<rect x="{x + 8}" y="{528}" width="172" height="120" fill="{INK}"/>'
                  f'<rect x="{x}" y="520" width="172" height="120" fill="{ACCENT}" stroke="{INK}" stroke-width="4"/>'
                  f'<text x="{x + 86}" y="600" font-size="52" font-weight="800" fill="#fff" text-anchor="middle">{i + 1}</text>')
    return f"""
  <rect x="60" y="120" width="16" height="300" fill="{ACCENT}"/>
  <text x="100" y="196" font-size="66" font-weight="800" fill="{INK}">A beginner's AI course</text>
  <text x="100" y="278" font-size="66" font-weight="800" fill="{INK}">should answer five</text>
  <text x="100" y="360" font-size="66" font-weight="800" fill="{INK}">questions.</text>
  <text x="100" y="420" font-size="30" font-weight="800" fill="{ALERT}">Tool courses mostly answer one: how to use it.</text>
  {tiles}""" + text_lines(["The five questions come from Long &amp; Magerko's", "AI literacy framework (CHI 2020)."], 760, 32, INK, 700) + text_lines(
        ["Here's why each matters, with evidence."], 900, 32, ACCENT, 800)


def slide(i):
    question, able, scene, evidence, source = SLIDES[i]
    return (
        f'\n  <text x="60" y="96" font-size="24" font-weight="800" fill="{GRAY}" letter-spacing="2">QUESTION {i + 1} OF 5</text>'
        + text_lines(question, 176, 72, ACCENT, 800, 84)
        + scene_card(scene)
        + text_lines(evidence, 722, 34, INK, 600, 46)
        + f'\n  <text x="60" y="880" font-size="24" font-style="italic" fill="{GRAY}">Goal: {able}</text>'
        + f'\n  <text x="60" y="934" font-size="22" fill="{GRAY}">{source}</text>'
    )


def closing():
    return (
        text_lines(["Learn the tool from", "the company that makes it."], 200, 70, INK, 800, 84)
        + text_lines(["Learn how it works from", "a course that starts at zero."], 420, 70, ACCENT, 800, 84)
        + text_lines(["Which of the five would", "you teach first?"], 680, 44, ALERT, 800, 58)
        + text_lines(["Happy New Year."], 850, 36, INK, 700)
        + f'\n  <text x="60" y="934" font-size="22" fill="{GRAY}">Five questions: Long &amp; Magerko, What is AI Literacy?, CHI 2020.</text>'
    )


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    slides = [cover()] + [slide(i) for i in range(5)] + [closing()]
    for n, body in enumerate(slides):
        path = OUT / f"slide-{n + 1}.svg"
        path.write_text(document(body + footer(n), "", "Generated by scripts/visuals/five_questions.py."))
        print(f"Wrote {path}")


if __name__ == "__main__":
    main()

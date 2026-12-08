"""Visual for "Credit Makes It Count" (2026-12-04): quick take from Coursera's Micro-Credentials Report 2026.

Vendor survey, self-reported, methodology not published on the blog: 82% of graduates with credit-bearing credentials
report raises of 10%+ vs 60% non-credit; 71% of students likely to enroll in a program with credit-bearing
micro-credentials vs 35% with none.
"""
from hybrid_stats import build
from people import CERT, QUESTION, STEPS, STUDENT
from pixel import ACCENT, SUCCESS

GRAY = "#9aa1ad"

if __name__ == "__main__":
    build(
        slug="2026-12-04-credit-makes-it-count",
        script="credit_counts.py",
        lines=("Make the badge count", "toward a degree.", "Coursera 2026 survey · self-reported · vendor data"),
        cards=[(STUDENT, "Stands alone", QUESTION), (STUDENT, "Earns credit", STEPS)],
        section="REPORTED A RAISE OF 10% OR MORE",
        groups=[
            {"title": None, "max": 100, "rows": [
                ("Non-credit", 60, GRAY, "60%"),
                ("Credit-bearing", 82, SUCCESS, "82%"),
            ]},
            {"title": "STUDENTS LIKELY TO ENROLL IN THE PROGRAM", "max": 100, "rows": [
                ("No microcredentials", 35, GRAY, "35%"),
                ("Credit-bearing ones", 71, ACCENT, "71%"),
            ]},
        ],
        caption="Coursera Micro-Credentials Report 2026. Self-reported; methodology not published.",
        out_name="visual.svg",
        panel=("Make it count toward something", [
            "Ask: does it earn credit?",
            "Stack toward a degree or license",
            "Survey data: a signal, not proof",
        ]),
    )

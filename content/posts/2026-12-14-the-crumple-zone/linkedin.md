# LinkedIn copy: Human in the Loop, or Crumple Zone?

## Post

"Human in the loop" sounds like a safety feature.

Sometimes it's a crumple zone.

In 2019, Madeleine Clare Elish (Data & Society) named the pattern.

A car's crumple zone absorbs a crash to protect the driver.

A moral crumple zone absorbs the blame to protect the system, "at the expense of the nearest human operator." Someone with little control over what the automation did.

Her cases include Three Mile Island, Air France 447, and the 2018 Uber self-driving crash.

Now look at today's AI workflows. AI drafts. A person clicks approve.

A new study in Harvard Data Science Review put 2,784 people in that seat, checking figures an AI pulled from corporate emissions reports.

They caught swapped-digit typos 82% of the time.

They caught errors that needed an understanding of the reporting rules 31% of the time.

The human catches the typo, not the misunderstanding.

And when the misunderstanding ships, the approval has their name on it.

Blame should follow control:

• Give the reviewer authority, not just a button. If they can't stop it, don't make them sign for it.
• Aim human review at judgment calls. Let code check the typos.
• Make fixing as easy as approving. When correcting meant typing the fix, people flagged fewer errors.

In your AI workflows, who carries the blame when an approved output is wrong, and could they have stopped it?

[🔗 Link to research in the first comment]

#HumanInTheLoop #AIGovernance #ResponsibleAI #AIAgents

## First comment

🔗 Beck, Eckman, Kern & Kreuter, "Bias in the Loop: How Humans Evaluate AI-Generated Suggestions," Harvard Data Science Review 8.2 (2026): https://doi.org/10.1162/99608f92.0e98898d
Elish, "Moral Crumple Zones: Cautionary Tales in Human-Robot Interaction," Engaging Science, Technology, and Society 5 (2019): https://doi.org/10.17351/ests2019.260

Notes: the HDSR study is a randomized experiment with U.S. crowdworkers on one task (verifying AI-extracted greenhouse-gas figures). 82% is the correction rate for spelling-type errors such as swapped digits; 31% is for errors that required conceptual understanding of the annotation rules. Requiring a typed correction reduced corrections, though overall accuracy didn't fall (68% vs 66%). This week's theme: the human sandwich, AI on both sides of a person.

## Visual

Upload `visual.gif` (or `visual.mp4`). Re-render: python3 scripts/visuals/crumple_zone.py, then npm run render -- content/posts/2026-12-14-the-crumple-zone/visual.svg

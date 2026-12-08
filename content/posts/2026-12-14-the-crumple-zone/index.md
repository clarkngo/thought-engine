---
title: "Human in the Loop, or Crumple Zone?"
description: "Elish's moral crumple zone meets new HDSR evidence: AI reviewers caught 82% of typo-style errors but only 31% of errors that required understanding the rules. Blame should follow control."
date: 2026-12-14
pillar: "AI Infrastructure & Agentic Systems"
format: research
keywords: [human in the loop, moral crumple zone, automation bias, AI oversight, accountability, AI agents, ironies of automation]
visual: visual.svg
visual_type: image
alt: "A pixel robot labeled AI drafts passes a red error crate to a pixel person labeled human approves, who stamps it approved. A red BLAME sign then drops onto the person while the robot keeps a green system OK tag. Below, two bars from a 2,784-person study: reviewers caught typo-style errors 82% of the time, and errors that required understanding the rules 31% of the time. Sources: Elish 2019, Moral Crumple Zones; Beck et al. 2026, Harvard Data Science Review."
source:
  name: "Beck, Eckman, Kern & Kreuter, Bias in the Loop, Harvard Data Science Review (2026)"
  url: "https://doi.org/10.1162/99608f92.0e98898d"
sources:
  - name: "Elish, Moral Crumple Zones: Cautionary Tales in Human-Robot Interaction, Engaging Science, Technology, and Society (2019)"
    url: "https://doi.org/10.17351/ests2019.260"
  - name: "Bainbridge, Ironies of Automation, Automatica (1983)"
    url: "https://doi.org/10.1016/0005-1098(83)90046-8"
draft: true
---

"Human in the loop" sounds like a safety feature. Sometimes it's a crumple zone.

In 2019, Madeleine Clare Elish of Data & Society [named the pattern](https://doi.org/10.17351/ests2019.260). A car's crumple zone absorbs a crash to protect the driver. A *moral* crumple zone absorbs the blame to protect the system, "at the expense of the nearest human operator": a person with limited control over what the automation actually did. Her cases include Three Mile Island, Air France 447, and the 2018 Uber self-driving crash in Tempe.

This week's theme is the human sandwich: AI on one side, AI on the other, a person in the middle. In most agent workflows, that person's job is to click *approve*.

A new [Harvard Data Science Review study](https://doi.org/10.1162/99608f92.0e98898d) (Beck, Eckman, Kern & Kreuter, 2026) put 2,784 people in that seat. Their task: check values an AI had pulled from corporate emissions reports. They caught swapped-digit typos 82% of the time. They caught errors that required understanding the reporting rules 31% of the time. And when flagging an error also meant typing the fix, they flagged fewer errors.

So the human catches the typo, not the misunderstanding. When the misunderstanding ships, the approval has their name on it. Lisanne Bainbridge warned about this in ["Ironies of Automation"](https://doi.org/10.1016/0005-1098(83)90046-8) (1983): automation leaves people the hardest tasks, with less practice at them.

**Blame should follow control:**

- **Give the reviewer authority, not just a button.** If they can't change or stop the system, don't make them sign for it.
- **Aim review at judgment calls.** Typos are cheap to check with code. Spend human attention on the errors that need the rules.
- **Make fixing as easy as approving.** Every extra step to correct the AI is a nudge to accept it.

In your AI workflows, who carries the blame when an approved output is wrong, and did they have the power to stop it?

---
title: "AI Can Finish a Two-Hour Task. Half the Time."
description: "METR measures how long a task AI agents can finish, by how long it takes a skilled human. The headline number is set at a 50% success rate. Ask for 80% and the task length shrinks four- to six-fold."
date: 2027-01-04
pillar: "AI Infrastructure & Agentic Systems"
format: research
keywords: [AI agents, time horizon, reliability, METR, task length, delegation, autonomy]
visual: visual.svg
visual_type: image
alt: "A timeline from 2019 to 2025 on a log scale of task length. A blue line for tasks AI agents finish half the time climbs from GPT-2 at 2 seconds to o3 at about 110 minutes, doubling roughly every seven months. A parallel orange line for 80% success sits four to six times lower. A pixel robot flips a coin between the lines. Lines are schematic; anchor points from METR, arXiv 2503.14499."
source:
  name: "Kwa, West, Becker et al. (METR), Measuring AI Ability to Complete Long Software Tasks, arXiv 2503.14499 (v4, July 2026)"
  url: "https://arxiv.org/abs/2503.14499"
---

You've probably seen the chart: the length of tasks AI agents can do is doubling about every seven months.

It comes from [METR](https://arxiv.org/abs/2503.14499). They timed skilled people on software and research tasks, then measured which tasks AI agents could finish. A model's "time horizon" is the length of task (in human time) it completes **50% of the time**.

In the paper's latest version, the top model they measured, OpenAI's o3, had a time horizon of about **110 minutes**. GPT-2, in 2019, had 2 seconds.

Now read the footnote. METR also measured the horizon at **80% success**. It doubles at about the same speed, but it is **4 to 6 times shorter**. For a two-hour 50% horizon, that's roughly 20 to 30 minutes of work you can expect done four times in five.

The authors put it plainly: models that sometimes succeed on hard tasks "cannot reliably perform tasks of moderate length."

Two more findings matter for anyone delegating work. Agents did worse on "messier" tasks than task length alone predicted. And without clear feedback, like tests or a checking script, they often couldn't tell whether their own answer was right.

**What this means when you hand work to an agent:**

- **Ask what success rate a capability claim is at.** "It can do two-hour tasks" usually means half the time.
- **Size the task to the reliable horizon, not the headline one.** Break long work into pieces short enough to come back right most of the time.
- **Give it a way to check itself.** Tests, rubrics, and checkers are what close the gap.

Caveats: these are software and research tasks with clear scoring, and the authors discuss limits to how well they transfer to real work. The 20-to-30-minute figure is my arithmetic from their 4–6x ratio, not a number they report for o3.

What success rate would an agent need before you stopped checking its work?

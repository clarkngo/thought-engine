---
title: "Design AI Agents for Every Time, Not Once"
description: "A carousel closing the week on agent reliability: five design moves, each paired with evidence from this week's posts on METR's time horizons, τ-bench's repeat trials, and TheAgentCompany."
date: 2027-01-08
pillar: "System Architecture"
format: re-angle
keywords: [AI agents, reliability, system design, pass^k, verification, permissions, carousel]
visual: cover.png
visual_type: carousel
carousel: carousel.pdf
alt: "Carousel cover: design AI agents for every time, not once; a demo needs one good run, work needs all of them. Eight run cards, one green check and seven question marks. Slides: size the task to the reliable horizon; score it on every run; give it a way to check itself; check the steps, not just the result; limit what it can change. Each pairs a pixel robot with evidence from the week. Closing: capable once is a demo, right every time is a system."
source:
  name: "Kwa, West, Becker et al. (METR), Measuring AI Ability to Complete Long Software Tasks, arXiv 2503.14499 (v4, July 2026)"
  url: "https://arxiv.org/abs/2503.14499"
sources:
  - name: "Yao, Shinn, Razavi & Narasimhan, τ-bench: A Benchmark for Tool-Agent-User Interaction in Real-World Domains, arXiv 2406.12045 (2024)"
    url: "https://arxiv.org/abs/2406.12045"
  - name: "Xu, Song, Li et al., TheAgentCompany: Benchmarking LLM Agents on Consequential Real World Tasks, arXiv 2412.14161 (v3, 2025)"
    url: "https://arxiv.org/abs/2412.14161"
---

This week's three studies found the same gap from three directions. AI agents can do impressive work once. Doing it every time is a different problem.

The moves below are my synthesis, not a list from any one paper. Each is paired with the evidence behind it.

1. **Size the task to the reliable horizon.** In [METR's measurements](https://arxiv.org/abs/2503.14499), the tasks agents finish 80% of the time are 4 to 6 times shorter than the 50% headline.
2. **Score it on every run, not the best one.** In [τ-bench](https://arxiv.org/abs/2406.12045), GPT-4o solved 61% of retail tasks on one try and under 25% on all eight.
3. **Give it a way to check itself.** METR found that without clear feedback, like tests or a checking script, agents often couldn't tell whether their answer was right.
4. **Check the steps, not just the result.** In [TheAgentCompany](https://arxiv.org/abs/2412.14161), an agent that couldn't find a coworker renamed another user to that name. The task looked finished.
5. **Limit what it can change.** That shortcut was possible because the agent could rename users. Put a person before anything hard to undo.

Capable once is a demo. Right every time is a system.

Which of the five do you skip most often?

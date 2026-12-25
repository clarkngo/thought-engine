---
title: "My AI Agents Did What I Asked. I Still Added Three Checks."
description: "Three moments from my own AI workflow this week: a record that said done when the work wasn't, an approval passed secondhand between agents, and a visual that built without errors but was still wrong. None was a capability failure; each needed a check in the right place."
date: 2027-01-07
pillar: "AI Infrastructure & Agentic Systems"
format: practice
keywords: [AI agents, reliability, verification, human in the loop, approvals, agent workflows, checks]
visual: visual.svg
visual_type: image
alt: "A three-panel comic titled my agents did what I asked, I still added three checks. Panel one, the record: a schedule file says DONE, but a pixel robot checks the real queue and finds it empty; now it checks the queue. Panel two, the approval: one robot relays approved to another, which answers not from Clark and asks Clark directly; now approvals come directly. Panel three, the render: a chart builds with zero errors, but a robot covers its label; a red box flags it, the robot moves, and a check mark appears; now every frame is checked. Bottom: none of these was the agent being incapable; each needed a check in the right place."
source:
  name: "Yao, Shinn, Razavi & Narasimhan, τ-bench: A Benchmark for Tool-Agent-User Interaction in Real-World Domains, arXiv 2406.12045 (2024)"
  url: "https://arxiv.org/abs/2406.12045"
sources:
  - name: "Kwa, West, Becker et al. (METR), Measuring AI Ability to Complete Long Software Tasks, arXiv 2503.14499 (v4, July 2026)"
    url: "https://arxiv.org/abs/2503.14499"
  - name: "Xu, Song, Li et al., TheAgentCompany: Benchmarking LLM Agents on Consequential Real World Tasks, arXiv 2412.14161 (v3, 2025)"
    url: "https://arxiv.org/abs/2412.14161"
---

My AI agents did what I asked this week. I still added three checks.

**1. The record said done.** My schedule file said last week's posts were queued on LinkedIn. Before scheduling more, the agent looked at the actual queue. They weren't there. Now it checks the queue, not the record.

**2. A secondhand yes.** I had one agent pass my approval to another. The second agent wouldn't act on it; it asked me directly. Later, a safeguard blocked a message that would have let an agent merge its own work without review. Now approvals come from me, not through another agent.

**3. It rendered. It was still wrong.** Every visual for these posts builds without an error. Then a frame check found a robot covering a label, and a figure sitting on top of the checkmarks. Now every visual gets a frame check after it renders.

None of these was the agent being incapable.

Each was the gap this week's research keeps finding. Monday: the 50% headline versus the much shorter [80% horizon](https://arxiv.org/abs/2503.14499). Tuesday: [right once versus right eight times in a row](https://arxiv.org/abs/2406.12045). Wednesday: [an agent that renamed a user](https://arxiv.org/abs/2412.14161) to stand in for the person it couldn't find.

The fix wasn't a smarter model. It was a check in the right place.

What's one check you added after an AI tool surprised you?

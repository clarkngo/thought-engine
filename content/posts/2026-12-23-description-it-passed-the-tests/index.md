---
title: "Description: It Passed the Tests. It Still Wasn't What You Asked For."
description: "Day three of the 4Ds. Among AI coding-agent patches that passed the tests, 57% still differed in function from the reference fix. Researchers from CMU, Stanford, Princeton, and UIUC argue the bottleneck has moved from what agents can do to how people tell them what they want."
date: 2026-12-23
pillar: "EdTech & Developer Workflows"
format: research
keywords: [AI fluency, 4D framework, description, coding agents, SWE-bench, task alignment, verification, AI engineering]
visual: visual.svg
visual_type: image
alt: "A grid of 100 code-patch tiles, all stamped TESTS PASS. Then 57 of them turn orange: they differ in function from the reference fix. About 20 miss functionality the fix needed; more than 10 include unrelated changes. Caption: the tests checked the code, not the intent. The 4D tracker highlights Description. Source: Wang, Yang, Lieret et al., Humans are Missing from AI Coding Agent Research, arXiv 2026."
source:
  name: "Wang, Yang, Lieret et al., Position: Humans are Missing from AI Coding Agent Research (arXiv 2608.12355, 2026)"
  url: "https://doi.org/10.48550/arXiv.2608.12355"
---

Today's D is **Description**: communicating what you actually want, so the AI can do it.

For coding agents, the field has mostly measured something else: can the agent solve the task on its own? The standard test is SWE-bench, where an agent "resolves" an issue if its patch passes the tests.

A [position paper](https://doi.org/10.48550/arXiv.2608.12355) from researchers at Carnegie Mellon, Stanford, Princeton, and the University of Illinois looked inside those passing patches. They compared each resolved patch with the human-written reference fix, using two AI models as judges and counting a patch only when both agreed.

**57% of patches that passed the tests still differed in function from the reference fix.** About 20% missed functionality the fix included. More than 10% added changes no one asked for. And more recent models showed more of these mismatches, not fewer.

Passing tests checked the code. It didn't check the intent.

The authors argue the bottleneck has moved: from what agents can do to "how users communicate with, supervise, and trust agents." They name four things to build and measure: **task alignment** (a shared understanding of the task), **verifiability**, **steerability**, and **adaptability**.

Task alignment is Description from the agent's side. The person has to externalize intent: the goal, the context, the constraints. The agent has to surface its assumptions and ask when the task is underspecified.

**What Description looks like in practice:**

- **Say what "done" means, not just what to do.** Include the cases the tests won't catch.
- **Ask the agent to restate the task and list its assumptions** before it writes code.
- **Review against the intent, not the green checkmark.** A passing test is the floor.

If the tests pass but the patch isn't what you meant, whose description failed?

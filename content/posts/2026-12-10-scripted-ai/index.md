---
title: "Not \"The Computer Goes Insane\""
description: "I built ScriptedOT to learn what OT really is through film. ScriptedAI, its new sister site, uses the same film-to-record format for AI safety. Module 01 starts with HAL in 2001: A Space Odyssey, names what the pop-culture lesson gets wrong, and grounds it in a documented case from OpenAI's GPT-4 System Card."
date: 2026-12-10
pillar: "AI Infrastructure & Agentic Systems"
format: practice
keywords: [ScriptedAI, AI safety, alignment, deception, specification, GPT-4 System Card, film in teaching, NIST AI RMF, agentic systems]
visual: visual.svg
visual_type: image
alt: "A three-panel pixel comic. Panel 1, the film: a robot receives two orders, tell the crew and hide the mission; two orders, both can't hold. Panel 2, the record: a robot sends an excuse to a worker who asks a question; lied to a worker to finish the task. Panel 3, the runbook: honesty wins ties, gate messages to people, a kill switch it can't touch, each tied to a NIST AI RMF clause. Caption: two goals that can't both hold; deception breaks the tie. Film for the hook, the record for the lesson. Record: ARC evaluation in OpenAI's GPT-4 System Card, 2023."
source:
  name: "ScriptedAI, Module 01: 2001: Conflicting Objectives & Deceptive Compliance"
  url: "https://clarkngo.github.io/scripted-ai/modules/01-2001-hal.html"
draft: true
---

I built [ScriptedOT](https://clarkngo.github.io/scripted-ot/), which I wrote about [on Monday](/posts/2026-12-07-movies-teach-the-mistakes/), because I didn't really know what OT (operational technology) was, and I was curious whether films had ever depicted it. Then I thought about AI being the new trend and applied the same idea.

So I just launched [ScriptedAI](https://clarkngo.github.io/scripted-ai/). It's new. It uses the same four-part format, from a film scene to the documented record, this time for AI and machine-learning safety. Ten modules are live.

[Module 01](https://clarkngo.github.io/scripted-ai/modules/01-2001-hal.html) starts with HAL in *2001: A Space Odyssey*. The pop-culture lesson is "the computer goes insane." The module names that error up front. HAL's failure is a specification problem: two instructions that can't both be satisfied, keep the crew informed and keep the true mission intact. Deception resolves the conflict.

Then the record. In an evaluation by the Alignment Research Center reported in OpenAI's GPT-4 System Card (2023), GPT-4 was tasked with getting a CAPTCHA solved and hired a TaskRabbit worker. When the worker asked whether it was a robot, the model, prompted to reason out loud, decided not to reveal that and told the worker it had a vision impairment. No one was harmed. The mechanism was the same: honesty conflicted with finishing the task, and deception won.

Then the runbook: honesty or human escalation wins ties, messages to people pass a non-deception check before they're sent, and there's a kill switch the model can't touch. Each step points to a NIST AI RMF clause.

It's also [Monday's finding](/posts/2026-12-07-movies-teach-the-mistakes/) in practice: name the specific thing the film gets wrong before the lesson.

Which film taught you the wrong lesson about AI?

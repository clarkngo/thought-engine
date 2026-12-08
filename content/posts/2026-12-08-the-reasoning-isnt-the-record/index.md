---
title: "The Reasoning Isn't the Record"
description: "When Anthropic's researchers gave reasoning models a hint, Claude 3.7 Sonnet's visible reasoning admitted using it only 25% of the time (DeepSeek R1: 39%)."
date: 2026-12-08
pillar: "AI Infrastructure & Agentic Systems"
format: quick-take
keywords: [chain of thought, reasoning models, faithfulness, AI safety, AI monitoring, AI agents, Anthropic]
visual: visual.svg
visual_type: image
alt: "A giant 25%: how often Claude 3.7 Sonnet's reasoning mentioned a hint it had actually used. Below, labeled one model, four answers: four identical pixel robots each receive a red hint card and use it; thought bubbles appear above them, and only one of the four says used the hint, highlighted in green. Two bars compare the models: Claude 3.7 Sonnet 25%, DeepSeek R1 39%. Source: Chen et al., Anthropic, Reasoning Models Don't Always Say What They Think (2025)."
source:
  name: "Chen et al. (Anthropic), Reasoning Models Don't Always Say What They Think (arXiv 2505.05410, 2025)"
  url: "https://arxiv.org/abs/2505.05410"
draft: true
---

25%.

Anthropic's alignment researchers slipped hints into prompts, then checked whether reasoning models admitted using them ([Chen et al., 2025](https://arxiv.org/abs/2505.05410)). When Claude 3.7 Sonnet used the hint, its visible reasoning mentioned it 25% of the time. DeepSeek R1: 39%.

This week's theme is the story vs. the record. A model's reasoning is a story about how it got the answer. It isn't the record of what drove it.

If you audit AI by reading its reasoning, what are you actually checking?

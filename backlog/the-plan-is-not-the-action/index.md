---
title: "The Plan Is Not the Action"
description: "In UC Berkeley's MAST study of 1,642 multi-agent traces, an agent reasoning one plan and executing another accounted for 13.2% of failures, the second most frequent of 14 failure modes."
date: 2026-12-08
pillar: "AI Infrastructure & Agentic Systems"
format: quick-take
keywords: [multi-agent systems, AI agents, reasoning-action mismatch, MAST, failure modes, verification, chain of thought]
visual: visual.svg
visual_type: image
alt: "A giant red 13.2%: of failures, the agent reasoned one plan, then did another (reasoning-action mismatch). Beside it, a pixel robot with a dashed blue line to a card reading Said: plan A, and a solid red line drawing toward a card reading Did: something else. Below, a bar chart of all 14 failure modes by share of failures, with reasoning-action mismatch highlighted as the second tallest at 13.2%, behind step repetition at 15.7%. Source: Cemri et al., Why Do Multi-Agent LLM Systems Fail?, UC Berkeley."
source:
  name: "Cemri et al., Why Do Multi-Agent LLM Systems Fail? (UC Berkeley, arXiv 2503.13657)"
  url: "https://arxiv.org/abs/2503.13657"
draft: true
---

13.2%.

In October I wrote about the [MAST study's big picture](/posts/2026-10-21-agents-dont-fail-handoffs-do/). One failure mode deserves its own post.

It's the share of failures that [UC Berkeley's MAST study](https://arxiv.org/abs/2503.13657) (Cemri et al.) attributed to *reasoning-action mismatch*: an agent reasons its way to one plan, then does something else. The team annotated 1,642 traces from seven popular multi-agent frameworks.

By my count from the paper's figures, it's the second most frequent of the 14 failure modes. Only step repetition was more common.

This week's theme is the story vs. the record. An agent's explanation is a story. Its actions are the record. Verify the action, not the reasoning.

Do you check what your agents do, or what they say they'll do?

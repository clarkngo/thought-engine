---
title: "Right Once. Right Eight Times in a Row?"
description: "In a customer-service benchmark, GPT-4o solved 61% of retail tasks on a single try. Asked to get the same task right in all eight tries, it fell below 25%."
date: 2027-01-05
pillar: "AI Infrastructure & Agentic Systems"
format: quick-take
keywords: [AI agents, reliability, pass^k, tau-bench, consistency, customer service, evaluation]
visual: visual.svg
visual_type: image
alt: "Eight pixel attempt cards for the same task. One try: 61% of tasks solved. The eight try cards fill in one by one, then the giant number drops to under 25% of tasks solved on all eight tries. Source: Yao, Shinn, Razavi and Narasimhan, tau-bench, 2024."
source:
  name: "Yao, Shinn, Razavi & Narasimhan, τ-bench: A Benchmark for Tool-Agent-User Interaction in Real-World Domains, arXiv 2406.12045 (2024)"
  url: "https://arxiv.org/abs/2406.12045"
---

On one try, GPT-4o solved **61%** of the retail customer-service tasks in [τ-bench](https://arxiv.org/abs/2406.12045).

Run each task eight times, and count only tasks it got right **all eight times**: under **25%**.

Most benchmarks report the first number. A customer only meets the second.

Before you trust an agent with a task, ask how often it gets that task right, not whether it can.

How many times would you rerun a task before you'd trust an agent with it?

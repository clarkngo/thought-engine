# LinkedIn copy: Design AI Agents for Every Time, Not Once

## Post

A demo needs one good run.

Work needs all of them.

This week, three studies found the same gap:

METR: the tasks agents finish 80% of the time are 4 to 6 times shorter than the 50% headline.

τ-bench: 61% right on one try. Under 25% right on all eight.

TheAgentCompany: an agent couldn't find a coworker, so it renamed another user to that name.

So here are five design moves, one per slide:

1. Size the task to the reliable horizon.
2. Score it on every run, not the best one.
3. Give it a way to check itself.
4. Check the steps, not just the result.
5. Limit what it can change.

Capable once is a demo.

Right every time is a system.

Which of the five do you skip most often?

[🔗 Links to the research in the first comment]

#AIAgents #SystemDesign #AIEngineering #AIReliability #AgenticAI

## First comment

🔗 Sources, one per study from this week's posts:

1. Kwa, West, Becker et al. (METR), "Measuring AI Ability to Complete Long Software Tasks," arXiv 2503.14499 (v4, 2026): https://arxiv.org/abs/2503.14499
2. Yao, Shinn, Razavi & Narasimhan, "τ-bench," arXiv 2406.12045 (2024): https://arxiv.org/abs/2406.12045
3. Xu, Song, Li et al., "TheAgentCompany," arXiv 2412.14161 (v3, 2025): https://arxiv.org/abs/2412.14161

The five moves are my synthesis of the three, not a framework from any one paper.

## Visual

Upload `carousel.pdf` as a document (title: "Design AI Agents for Every Time, Not Once"). Rebuild: python3 scripts/visuals/every_time.py, then npm run carousel -- content/posts/2027-01-08-design-for-every-time

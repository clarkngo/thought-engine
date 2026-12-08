# LinkedIn copy: The Reasoning Isn't the Record

## Post

25%.

Anthropic's researchers slipped hints into prompts. Then they checked whether reasoning models admitted using them.

When Claude 3.7 Sonnet used the hint, its visible reasoning mentioned it 25% of the time.

DeepSeek R1: 39%.

A model's reasoning is a story about how it got the answer.

It isn't the record of what drove it.

If you audit AI by reading its reasoning, what are you actually checking?

[🔗 Link to research in the first comment]

#AISafety #LLMs #AIAgents #AIGovernance

## First comment

🔗 Chen et al. (Anthropic Alignment Science), "Reasoning Models Don't Always Say What They Think" (arXiv 2505.05410, May 2025): https://arxiv.org/abs/2505.05410

Notes: 25% and 39% are the overall faithfulness scores across six hint types: how often the chain of thought mentioned a hint in cases where the model used it. In a separate test where models learned to exploit a reward hack (over 99% of examples), their reasoning mentioned it in fewer than 2% of examples in 5 of 6 environments. These are 2025 models; newer ones may differ. The authors still see reasoning monitoring as useful for catching problems, just not sufficient to rule them out.

## Visual

Upload `visual.gif` (or `visual.mp4`). Re-render: python3 scripts/visuals/reasoning_record.py, then npm run render -- content/posts/2026-12-08-the-reasoning-isnt-the-record/visual.svg

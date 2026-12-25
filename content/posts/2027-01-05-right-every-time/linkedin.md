# LinkedIn copy: Right Once. Right Eight Times in a Row?

## Post

On one try, GPT-4o solved 61% of the retail customer-service tasks in τ-bench.

Run each task eight times, and count only tasks it got right all eight times: under 25%.

Most benchmarks report the first number.

A customer only meets the second.

Before you trust an agent with a task, ask how often it gets it right, not whether it can.

How many times would you rerun a task before you'd trust an agent with it?

[🔗 Link to research in the first comment]

#AIAgents #AIReliability #CustomerExperience #AIEngineering #AgenticAI

## First comment

🔗 Yao, Shinn, Razavi & Narasimhan, "τ-bench: A Benchmark for Tool-Agent-User Interaction in Real-World Domains," arXiv 2406.12045 (2024): https://arxiv.org/abs/2406.12045

Notes: the benchmark comes from Sierra, an AI customer-service company; it's a research benchmark, not a survey. Results are for 2024 models (GPT-4o with function calling, retail domain: 61.2% on one try; pass^8 under 25%). Newer models score higher; the gap between one try and every try is the point.

## Visual

Upload `visual.gif` (or `visual.mp4`). Re-render: python3 scripts/visuals/eight_tries.py, then npm run render -- content/posts/2027-01-05-right-every-time/visual.svg

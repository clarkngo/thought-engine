# LinkedIn copy: The Plan Is Not the Action

## Post

13.2%.

In October I wrote about the MAST study's big picture. One failure mode deserves its own post.

It's the share of multi-agent AI failures where the agent reasoned its way to one plan.

Then did something else.

UC Berkeley's MAST study annotated 1,642 traces from seven popular agent frameworks. Of 14 failure modes, only one was more common.

An agent's explanation is a story. Its actions are the record.

Verify the action, not the reasoning.

Do you check what your agents do, or what they say they'll do?

[🔗 Link to research in the first comment]

#AIAgents #MultiAgentSystems #AIEngineering #LLMs

## First comment

🔗 Cemri et al. (UC Berkeley), "Why Do Multi-Agent LLM Systems Fail?" (arXiv 2503.13657): https://arxiv.org/abs/2503.13657

Notes: figures from the v3 paper (Oct 2025). Reasoning-action mismatch is failure mode FM-2.6, 13.2% of annotated failures. The ranking is mine, from the paper's 14 percentages: step repetition (FM-1.3) is first at 15.7%. The paper doesn't call out the ranking itself.

## Visual

Upload `visual.gif` (or `visual.mp4`). Re-render: python3 scripts/visuals/plan_not_action.py, then npm run render -- content/posts/2026-12-08-the-plan-is-not-the-action/visual.svg

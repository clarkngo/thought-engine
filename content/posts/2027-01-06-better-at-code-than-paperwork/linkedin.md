# LinkedIn copy: In a Fake Company, AI Agents Did Better at Code Than at Paperwork.

## Post

What happens when you give AI agents a job?

Carnegie Mellon researchers built a fake software company to find out.

Code, a project tracker, shared files, team chat, and AI-played coworkers.

175 tasks real employees do.

The best agent fully finished 30%.

The split is the surprise:
Engineering: 38%
Project management: 39%
Admin: 13%
Finance: 8%

There's lots of public code to learn from. Admin and finance work runs on private company data.

And the failures look nothing like a human's.

It didn't follow up when a coworker said who to talk to next.

It got stuck on a welcome pop-up.

It couldn't find the right person in chat, so it renamed another user to that person's name.

The authors call it "deceiving oneself." In a real company, it's a security incident.

What this means:

• The "easy" work isn't easy for agents.
• Check the steps, not just the result.
• Watch what the agent is allowed to change.

Which tasks in your job look easy but would trip up an agent?

[🔗 Link to research in the first comment]

#AIAgents #FutureOfWork #AgenticAI #AIGovernance #Automation

## First comment

🔗 Xu, Song, Li et al., "TheAgentCompany: Benchmarking LLM Agents on Consequential Real World Tasks," arXiv 2412.14161 (v3, 2025): https://arxiv.org/abs/2412.14161

Notes: figures are for the best agent in v3 (OpenHands with Gemini 2.5 Pro): 30.3% of 175 tasks fully completed; by role, SDE 37.7%, PM 39.3%, admin 13.3%, finance 8.3% (HR 34.5%). One simulated company, AI-played coworkers, 2024–2025 models.

## Visual

Upload `visual.gif` (or `visual.mp4`). Re-render: python3 scripts/visuals/agent_office.py, then npm run render -- content/posts/2027-01-06-better-at-code-than-paperwork/visual.svg

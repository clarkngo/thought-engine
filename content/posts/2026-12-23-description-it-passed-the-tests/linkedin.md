# LinkedIn copy: Description: It Passed the Tests. It Still Wasn't What You Asked For.

## Post

Today's D of AI fluency is Description: telling the AI what you actually want.

Coding agents are mostly graded on one thing: does the patch pass the tests?

Researchers from Carnegie Mellon, Stanford, Princeton, and Illinois looked inside the patches that passed.

57% still differed in function from the human-written fix.

About 20% left out something the fix needed.

More than 10% added changes no one asked for.

And newer models showed more of these mismatches, not fewer.

The tests checked the code.

They didn't check the intent.

The authors argue the bottleneck has moved, from what agents can do to how people communicate with, supervise, and trust them.

That's Description. The person has to say what "done" means. The agent has to surface its assumptions.

In practice:

• Define "done," including the cases the tests won't catch.
• Ask the agent to restate the task and its assumptions before it codes.
• Review against the intent, not the green checkmark.

If the tests pass but the patch isn't what you meant, whose description failed?

[🔗 Link to research in the first comment]

#AIEngineering #CodingAgents #SoftwareEngineering #AIFluency #DevTools

## First comment

🔗 Wang, Yang, Lieret, Tartaglini, Chen, Wei, Wang, Zhang, Narasimhan, Schmidt, Neubig, Fried & Yang, "Position: Humans are Missing from AI Coding Agent Research," arXiv 2608.12355 (2026): https://doi.org/10.48550/arXiv.2608.12355

Notes: a position paper, not peer reviewed. The 57% comes from its appendix: resolved SWE-bench Verified patches compared with the gold patch by two AI judges (Claude Haiku 4.5 and GPT-5 mini); a patch counts only if both flag a functional discrepancy. The 20% and 10% figures are approximate, as reported. Part of this week's series on the 4D AI Fluency Framework (Dakan & Feller).

## Visual

Upload `visual.gif` (or `visual.mp4`). Re-render: python3 scripts/visuals/passed_the_tests.py, then npm run render -- content/posts/2026-12-23-description-it-passed-the-tests/visual.svg

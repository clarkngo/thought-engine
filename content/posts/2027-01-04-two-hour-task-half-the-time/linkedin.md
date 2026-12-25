# LinkedIn copy: AI Can Finish a Two-Hour Task. Half the Time.

## Post

You've seen the chart: the length of tasks AI agents can do doubles about every seven months.

It comes from METR. They timed skilled people on software and research tasks, then tested AI agents on the same tasks.

A model's "time horizon" is the task length it finishes 50% of the time.

The top model in the paper's latest version, o3, reached about 110 minutes.

Now read the footnote.

At 80% success, horizons are 4 to 6 times shorter.

For a two-hour headline, that's roughly 20 to 30 minutes of work done right four times in five.

In the authors' words, models that sometimes succeed on hard tasks "cannot reliably perform tasks of moderate length."

Two more findings:
Agents did worse on "messier" tasks.
Without tests or a checker, they often couldn't tell if their own answer was right.

When you hand work to an agent:

• Ask what success rate the claim is at.
• Size the task to the reliable horizon, not the headline.
• Give it a way to check itself.

What success rate would an agent need before you stopped checking its work?

[🔗 Link to research in the first comment]

#AIAgents #AgenticAI #AIEngineering #FutureOfWork #AIReliability

## First comment

🔗 Kwa, West, Becker et al. (METR), "Measuring AI Ability to Complete Long Software Tasks," arXiv 2503.14499 (v4, July 2026): https://arxiv.org/abs/2503.14499

Notes: 110 minutes is o3's 50% time horizon in the v4 paper; the 80% horizons are reported as 4–6x shorter across models, with a similar doubling time (204 vs. 207 days). The "20 to 30 minutes" is my arithmetic from that ratio, not a figure the paper reports for o3. Tasks are software and research tasks; the authors discuss external validity.

## Visual

Upload `visual.gif` (or `visual.mp4`). Re-render: python3 scripts/visuals/half_the_time.py, then npm run render -- content/posts/2027-01-04-two-hour-task-half-the-time/visual.svg

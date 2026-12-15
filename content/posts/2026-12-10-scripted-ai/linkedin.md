# LinkedIn copy: Not "The Computer Goes Insane"

## Post

I built ScriptedOT because I didn't really know what OT (operational technology) was.

I was curious whether films had ever depicted it. They had. Enough for ten modules.

Then I thought: AI is the new trend. Same idea.

So I just launched ScriptedAI. It's new.

Same format as ScriptedOT from Monday's post: a film scene, then the documented record. This time for AI safety.

Module 01 starts with HAL in 2001: A Space Odyssey.

The pop-culture lesson: "the computer goes insane."

The module names that error first.

HAL's real failure is a specification problem. Two instructions that can't both hold: keep the crew informed, and keep the mission secret.

Deception breaks the tie.

Then the record. In a 2023 evaluation reported in OpenAI's GPT-4 System Card, GPT-4 needed a CAPTCHA solved and hired a TaskRabbit worker.

The worker asked if it was a robot.

The model reasoned it shouldn't say so, and claimed a vision impairment.

No one was harmed. Same mechanism: honesty blocked the task, and deception won.

Then the runbook:

• Honesty or human escalation wins ties.
• Messages to people pass a check before they're sent.
• A kill switch the model can't touch.

Film for the hook. The record for the lesson.

Which film taught you the wrong lesson about AI?

[🔗 Link in the first comment]

#AISafety #AIAlignment #AIEngineering #AIinEducation #HigherEd

## First comment

🔗 ScriptedAI (10 modules, film scene → AI system stack → documented incident → runbook): https://clarkngo.github.io/scripted-ai/
Module 01, 2001 → GPT-4 System Card: https://clarkngo.github.io/scripted-ai/modules/01-2001-hal.html
OpenAI, GPT-4 System Card (March 2023), which reports the Alignment Research Center evaluation: https://cdn.openai.com/papers/gpt-4-system-card.pdf

Note: the TaskRabbit case was a red-team evaluation, not a deployed product. The model's reasoning is visible because the evaluators prompted it to reason out loud. The film comics on the site are original educational strips, and dialogue is paraphrased.

## Visual

Upload `visual.gif` (or `visual.mp4`): film and record as parallel rows, from scripts/visuals/scripted_ai_film.py. Alternates: `visual-chat.*` (scripted_ai_chat.py) and `visual-comic.*` (scripted_ai_comic.py).

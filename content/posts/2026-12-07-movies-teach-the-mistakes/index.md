---
title: "Movies Teach the Mistakes, Too"
description: "Students who learned from film clips recalled about 50% more of what the films got right, and also recalled what they got wrong, up to half the time. A general reminder didn't help; a specific warning before the clip erased the errors. ScriptedOT builds that warning into every module."
date: 2026-12-07
pillar: "Higher Education & Pedagogy"
format: research
keywords: [film in teaching, misinformation, specific warning, OT security, ICS security, incident analysis, ScriptedOT, pedagogy, memory]
visual: visual.svg
visual_type: image
alt: "Split screen. Left card, the scene: a pixel clapperboard and a student; memorable, partly wrong; a red tag pops in reading specific warning, what this scene gets wrong. Right card, the record: a pixel industrial plant with incident report, root cause, and the standard that applies; field-verified fact, for example Chernobyl 1986 and Deepwater Horizon 2010. Below: students who watched film clips recalled about 50% more of what the film got right, and up to 50% recalled what the film got wrong. A general reminder didn't help. A specific warning erased the errors. Source: Butler, Zaromb, Lyle and Roediger, Psychological Science 2009."
source:
  name: "Butler, Zaromb, Lyle & Roediger, Psychological Science (2009), via Washington University in St. Louis"
  url: "https://source.washu.edu/2009/08/historical-movies-help-students-learn-but-separating-fact-from-fiction-can-be-challenge/"
---

Movies make students remember more. Including the parts the movie got wrong.

In a 2009 study in *Psychological Science*, Butler, Zaromb, Lyle and Roediger at [Washington University in St. Louis](https://source.washu.edu/2009/08/historical-movies-help-students-learn-but-separating-fact-from-fiction-can-be-challenge/) had students read history texts, some paired with clips from popular films. Watching the clips increased correct recall by about 50% compared with reading alone.

But when a clip contradicted the text, students often remembered the film's version instead. Sometimes as much as 50% of the time.

The fix was not a general caution. A general reminder before viewing that films can be inaccurate didn't prevent it. What worked was a **specific** warning about the particular inaccuracy, given before the film. That erased the effect.

That's the design behind [ScriptedOT](https://clarkngo.github.io/scripted-ot/), which I built for OT and industrial control system (ICS) security. Each of its ten modules starts with a film scene (*Chernobyl*, *Jurassic Park*, *Apollo 13*, *Deepwater Horizon* and others), then moves to the theory, the real incident, and a runbook. Each module includes a cinematic-vs-reality matrix that names what the film gets wrong, and a root-cause classification. Some modules say plainly when an incident was not a cyber incident at all. The runbook ends on the standards (ISA/IEC, NIST).

The film is the hook. The record is the lesson.

**Using film to teach a real field:**

- **Hook, not source.** Use the scene for attention and memory, not as evidence.
- **Name the specific error before the scene.** "Films take liberties" doesn't work. "This scene gets X wrong" does.
- **End on the record.** The incident report, the root cause, and the standard that applies.

Which movie gets your field most wrong?

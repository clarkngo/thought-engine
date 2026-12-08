---
title: "The Simulator and the Check Pilot"
subtitle: "Rebuilding the missing first rung of the career ladder with AI practice and supervised first work"
description: "AI is thinning the entry-level jobs where graduates used to build judgment. AI simulators can supply practice, but the evidence says practice needs feedback, and aviation says simulators still need a supervised first-work stage. Five design moves follow."
date: 2026-12-11
pillar: "Higher Education & Pedagogy"
keywords: [entry-level jobs, early career, tacit knowledge, AI simulation, job simulators, feedback, check pilot, supervised practice, assessment, higher education]
abstract: "Employment of 22- to 25-year-olds in the most AI-exposed U.S. occupations has fallen well below that of their less-exposed peers, largely through reduced hiring, while experienced workers show no comparable gap. One proposed mechanism is that AI substitutes for codified knowledge and complements tacit knowledge, the kind built through practice and mentorship that the first job used to provide. AI simulators are an obvious response, but two randomized studies show that simulated practice helps when it comes with feedback and can harm when it does not. Commercial aviation offers a model: even after advanced simulator training, U.S. rules require supervised operating experience with a check pilot. This article proposes five design moves for rebuilding the first rung, considers what they mean for higher education, and states the limits of the evidence."
visual: visual.svg
visual_type: image
alt: "A pixel career ladder with Senior and Mid-level rungs intact and an empty slot where the Junior rung should be. Two halves slide in from either side and lock together to form the missing rung: on the left, a pixel robot labeled reps: AI simulator plus feedback on every move; on the right, a pixel professor labeled judgment: check pilot, supervised first work. A pixel student then steps up onto the rebuilt rung. Caption: practice alone can train the wrong habit; AI flags every rep, a person coaches and signs off."
related:
  - 2026-11-09-what-the-first-job-taught
  - 2026-11-16-practice-without-feedback
  - 2026-11-17-rehearse-the-conflict
  - 2026-11-18-simulator-then-check-pilot
  - 2026-11-19-ai-check-pilot-not-detector
  - 2026-11-20-what-makes-a-simulator-train
draft: true
---

## The first rung is thinning

Employment of 22- to 25-year-olds in the most AI-exposed U.S. occupations now stands 19% below where it would be had it kept pace with their peers in less-exposed jobs. Experienced workers in the same occupations show no comparable gap [1]. That figure comes from the August 2026 update of Stanford's "Canaries in the Coal Mine?", which tracks millions of workers in ADP payroll data through June 2026. The gap was 15% a year earlier.

The decline runs through reduced hiring of young workers, not increased separations [1]. A study of 62 million U.S. résumés finds the same shape from a different angle: after firms adopted generative AI, junior employment fell about 9% relative to non-adopting firms within six quarters, while senior employment showed no break and promotion rates stayed broadly stable [2]. The change happened at the front door.

Both studies are descriptive rather than causal, and both authors offer qualifications discussed under Limitations. Taken together, they suggest that the entry-level job, the first rung of the career ladder, is thinning in exactly the occupations where AI is most capable.

## What the first job taught

The Stanford team proposes a mechanism that matters for universities. AI "substitutes more effectively for codified knowledge," the formal, documented knowledge "taught through education, textbooks, or written procedures," while "complementing tacit knowledge acquired through practice, mentorship, and repeated exposure to real situations" [1, p. 19]. Occupations heavy in codified knowledge show slower entry-level growth; those heavy in tacit knowledge show faster growth for experienced workers. (The codified-knowledge gradient loses significance when the share of college graduates is controlled; the tacit-knowledge gradient for experienced workers survives [1].)

If that mechanism holds even in part, the first job was never only a job. It was where graduates converted codified knowledge into judgment, through supervised repetitions on real problems. Universities cannot replace that by teaching students to be senior. Nobody skips to judgment. The question is whether the repetitions, and the supervision, can be supplied some other way.

## Simulators can supply the repetitions

Generative AI makes one answer newly practical: simulate the job. An AI can play the patient, the client, the customer, or the opposing counsel, at any hour and at little cost. Two randomized studies from Stanford teams suggest what such simulators can and cannot do.

In the first, 94 novice counselors practiced with an LLM-simulated patient [3]. Half practiced alone; half received AI-generated feedback on what they had done. The feedback group improved on the client-centered skills the authors measured, reflections and questions (d = 0.32 to 0.39). The practice-only group did not improve on those skills, and its empathy declined (d = −0.52). Between groups, the feedback group ended well ahead on empathy (d = 0.72). The simulator, the patient, and the practice time were the same. The difference was feedback.

In the second, 40 participants prepared for a conflict either by studying a lecture on conflict strategy or by rehearsing with an AI that played the other side and gave feedback on which strategy to use and when [4]. In a subsequent real conflict, with no AI present, the rehearsal group used 67% fewer escalating tactics and twice as many cooperative ones, on average, as the lecture group.

Read together, these studies suggest that simulated practice can transfer to real situations, and that practice without feedback is not neutral. In the counseling study, novices left to their instincts appear to have rehearsed those instincts. A simulator that never says "you missed what I was feeling" can train the wrong habit.

## Aviation kept a second stage

Commercial aviation has used high-fidelity simulators for decades, and its rules show where it decided simulators stop. Under 14 CFR 121.434, after ground and simulator training, a new airline pilot must acquire operating experience in real operations under the supervision of a check pilot: for initial training on turbojet airplanes, 25 hours including at least four operating cycles, followed by at least 100 hours of line flying within 120 days to consolidate the skill [5]. The rule that allows advanced simulators to substitute for training in the airplane explicitly excludes this stage from simulator credit [6].

In aviation's design, the simulator replaces practice repetitions. It does not replace supervised first flights.

Knowledge work never formalized this stage, but it had one: the senior colleague who reviewed a junior's first memos, models, and pull requests. That colleague is now the scarcest resource in the building, and a growing share of their review time goes to checking AI output rather than coaching people.

## Expert attention is the scarce resource

A randomized trial in surgical education suggests how AI and experts can share the work [7]. Eighty-seven medical students practiced a neurosurgical task on a simulator in three groups: an AI tutor alone; a human instructor who relayed the AI tutor's feedback word for word; and a human instructor who gave personalized feedback built from the AI's error data. The personalized group outperformed the AI-tutor-only group on later practice trials and on a harder, realistic transfer task. The word-for-word group's advantage over the tutor was less consistent. The human added the most when they added judgment, not when they relayed the machine.

The design implication is a division of labor. AI can observe every repetition, which no instructor can. A person can interpret what it finds, which the AI does not reliably do. If the AI flags the moments that need judgment, the expert can spend scarce time there.

## Five moves for rebuilding the first rung

The evidence points to five design moves. The first three are supported by the studies above; the last two are design recommendations drawn from them.

1. **Feedback, not just repetitions.** Every simulated practice session needs a debrief on the specific move, not only a score [3].
2. **Rehearse the hard moment.** Simulate the conversations and decisions that novices most often get wrong, before they happen for real [4].
3. **Then a check-pilot stage.** Follow simulated practice with supervised work on real tasks, and do not budget one as a substitute for the other [5, 6].
4. **AI watches every repetition; a person coaches the flags.** Use AI to triage, so that expert attention goes where it counts, and spot-check what the AI did not flag [7].
5. **Measure the skill, not the hours.** Assess what learners can do afterward, without the simulator. Time spent inside it is not a learning outcome.

## What this means for higher education

**For instructors,** the smallest version of these moves fits inside a single course. In a course I will teach next term, students submit code every two weeks, and most of the grade rests on evaluating and explaining what they built. The plan is for AI to do a first pass on every submission and flag what needs a person, such as an explanation that does not match the code or a claim with no test behind it. I review the flags, and a flag starts a brief conversation ("walk me through this line") rather than a penalty. This is a plan, not a result; it has not yet met students.

**For program leaders,** capstones, co-ops, practicums, and clinical placements are higher education's existing check-pilot stages. The evidence argues for treating them as the place where judgment is built and assessed, and for protecting the faculty and supervisor time they require, rather than treating them as optional add-ons that simulators could replace.

**For teaching and learning centers,** the counseling study is a caution for any AI role-play or simulation tool adopted at scale. Faculty development can focus on designing the feedback and debrief, not only on deploying the simulator.

**For procurement and IT,** simulation products should be evaluated on the feedback they produce and on whether instructors can see and act on it, not on the realism of the simulated person.

**For industry partners,** the check-pilot stage is a shared responsibility. Employers that have reduced junior hiring can still offer supervised project work, mentored internships, or reviewed apprenticeships, the stage aviation treats as non-negotiable.

## Limitations

This article is a synthesis, not an empirical study, and its evidence has limits.

- **Descriptive labor data.** The employment studies [1, 2] are descriptive, not causal. The Stanford gap attenuates when controlling for occupational education levels, and some divergent trends predate generative AI [1]. The résumé study's authors suggest firms may be trimming junior hiring in anticipation of automation rather than because of current task automation [2].
- **Short, small studies.** The counseling study was a single 75-minute online session with novices [3], and the conflict study involved 40 participants in a lab setting [4]. Both measure short-term effects. Neither compares AI feedback with human feedback.
- **One surgical trial.** The surgical trial [7] is one strong data point. A later trial from the same group reported more mixed results for human versus AI instruction, so the division of labor proposed here should be tested rather than assumed.
- **An analogy, not evidence.** Aviation's rules [5, 6] show how one safety-critical field structures training. They are not evidence that the same structure works in knowledge work.
- **Unvalidated moves.** Moves 4 and 5 are design recommendations. Whether the five moves improve readiness as a set is an open, testable question, and a natural target for a course-level study.

## References

<ol class="references">
  <li>Brynjolfsson, E., Chandar, B., &amp; Chen, R. (2026). <em>Canaries in the coal mine? Six facts about the recent employment effects of artificial intelligence</em> [Working paper, August 2026 update]. Stanford Digital Economy Lab. <a href="https://digitaleconomy.stanford.edu/publication/canaries-in-the-coal-mine/">https://digitaleconomy.stanford.edu/publication/canaries-in-the-coal-mine/</a></li>
  <li>Hosseini Maasoum, S. M., &amp; Lichtinger, G. (2025). <em>Generative AI as seniority-biased technological change: Evidence from U.S. résumé and job posting data</em> [Working paper]. SSRN. <a href="https://doi.org/10.2139/ssrn.5425555">https://doi.org/10.2139/ssrn.5425555</a></li>
  <li>Louie, R., Shah, R. S., Orney, I. H., Pacheco, J. P., Brunskill, E., &amp; Yang, D. (2026). Can LLM-simulated practice and feedback upskill human counselors? A randomized study with 90+ novice counselors. In <em>Proceedings of the 2026 CHI Conference on Human Factors in Computing Systems</em> (pp. 1–31). ACM. <a href="https://doi.org/10.1145/3772318.3791821">https://doi.org/10.1145/3772318.3791821</a></li>
  <li>Shaikh, O., Chai, V. E., Gelfand, M., Yang, D., &amp; Bernstein, M. S. (2024). Rehearsal: Simulating conflict to teach conflict resolution. In <em>Proceedings of the CHI Conference on Human Factors in Computing Systems</em> (pp. 1–20). ACM. <a href="https://doi.org/10.1145/3613904.3642159">https://doi.org/10.1145/3613904.3642159</a></li>
  <li>Operating experience, operating cycles, and consolidation of knowledge and skills, 14 C.F.R. § 121.434. <a href="https://www.law.cornell.edu/cfr/text/14/121.434">https://www.law.cornell.edu/cfr/text/14/121.434</a></li>
  <li>Advanced simulation, 14 C.F.R. Part 121, Appendix H. <a href="https://www.law.cornell.edu/cfr/text/14/appendix-H_to_part_121">https://www.law.cornell.edu/cfr/text/14/appendix-H_to_part_121</a></li>
  <li>Giglio, B., Albeloushi, A., Alhaj, A. K., Alhantoobi, M., Saeedi, R., Davidovic, V., Uthamacumaran, A., Yilmaz, R., Lapointe, J., Balasubramaniam, N., Tee, T., Fazlollahi, A. M., Correa, J. A., &amp; Del Maestro, R. F. (2025). Artificial intelligence–augmented human instruction and surgical simulation performance: A randomized clinical trial. <em>JAMA Surgery, 160</em>(9), 993. <a href="https://doi.org/10.1001/jamasurg.2025.2564">https://doi.org/10.1001/jamasurg.2025.2564</a></li>
</ol>

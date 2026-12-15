---
title: "Written by AI. Screened by the Same AI."
description: "AI resume screeners favored resumes written by the same AI, even with content quality controlled. In simulated hiring across 24 occupations, candidates using the screener's own model were 23% to 60% more likely to be shortlisted than equally qualified people who wrote their own."
date: 2026-12-16
pillar: "Higher Education & Pedagogy"
format: research
keywords: [hiring, AI in recruiting, resume screening, self-preference bias, LLM evaluators, AI fairness, career readiness]
visual: visual.svg
visual_type: image
alt: "A stage flow. Three resumes for the same equally qualified candidate, one written by the person, one by a different AI, one by the same AI as the screener, go into a pixel screening robot. Only the resume written by the screener's own model lands on the shortlist. Caption: candidates using the screener's own model were 23% to 60% more likely to be shortlisted than equally qualified people who wrote their own. Source: Xu, Li and Jiang, AI Self-preferencing in Algorithmic Hiring, AIES 2025."
source:
  name: "Xu, Li & Jiang, AI Self-preferencing in Algorithmic Hiring: Empirical Evidence and Insights (arXiv 2509.00462; AIES 2025)"
  url: "https://doi.org/10.48550/arXiv.2509.00462"
---

Job seekers use AI to write their resumes. Employers use AI to screen them. What happens when it's the same AI?

[Xu, Li, and Jiang](https://doi.org/10.48550/arXiv.2509.00462) tested it. They took 2,245 human-written resumes from before generative AI, had several large language models (GPT-4o, DeepSeek-V3, LLaMA, Qwen and others) rewrite each one for the same candidate, then asked the models to pick between pairs.

The models consistently preferred resumes they had written themselves, over human-written versions and over other models' versions. That held even after the researchers controlled for content quality. The gap was largest against human-written resumes.

Then they simulated hiring pipelines across 24 occupations. Candidates who used the same model as the screener were **23% to 60% more likely to be shortlisted** than equally qualified applicants who wrote their own resumes. The disadvantage was largest in business fields like sales and accounting.

The uncomfortable part: the screener isn't only judging the candidate. The authors tie the bias to the models' ability to recognize their own text. The authors warn of a possible "lock-in," where the style the dominant model favors becomes the style everyone must write in.

It isn't fixed in place. Simple interventions aimed at the models' ability to recognize their own text cut the bias by more than half in many cases.

**What this means if you're between the two AIs:**

- **Employers:** test your screener for self-preference before you trust its shortlist. Same candidate, different writer: does the ranking change?
- **Candidates:** the resume gets you past the filter. A work sample, a portfolio, or a referral is what a person can verify.
- **Educators:** teach students to show work a person can check, not just prose a model will like.

If the screener prefers its own writing, what is it actually measuring?

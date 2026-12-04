# Prompt: Weekly Lecture Preparation Brief

> Replace `<LECTURE_ID>` and `<TOPIC_TITLE>` before sending to your LLM agent.

```text
Prepare a concrete, prioritized revision brief for my upcoming delivery of `<LECTURE_ID>: <TOPIC_TITLE>` following the Weekly Lecture Prep workflow in AGENTS.md:

1. Read `wiki/sources/<LECTURE_ID>_*.md` and any prior-year `poll-session` records linked to this lecture.
2. Read all `wiki/topics/` and `wiki/labs/` pages referenced by this lecture.
3. Cross-check `wiki/gaps.md` for open gaps or missing worked examples assigned to this topic.
4. Cross-check `wiki/contradictions.md` for any OPEN `CRITICAL` or `IMPORTANT` items affecting this topic.
5. Cross-check `wiki/assessment/` to verify alignment with past exam questions and intended learning outcomes.
6. Check whether any newly ingested papers/textbooks since the previous delivery motivate updates.

Output a structured brief organized into:
- **MUST-FIX** (factual/equation errors, `CRITICAL` contradictions, broken lab commands, exam-tested concepts missing from slides)
- **SHOULD-ADD** (recurring live-poll misconceptions, worked examples, `IMPORTANT` clarifications, new literature updates)
- **NICE-TO-HAVE** (optional enrichments, extra figures, discussion prompts)
- **Suggested Live-Poll Questions** (3–4 short formative-assessment prompts targeting known misconceptions for Mentimeter/in-class polling)

Do not edit `raw/`. Cite the exact wiki pages and `raw/` slide/section numbers for every recommendation.
```

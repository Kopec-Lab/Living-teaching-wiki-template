# Prompt: Generate a Clean Post-Lecture Student Summary

> Replace `<LECTURE_ID>`, `<TOPIC_TITLE>`, and `<POLL_ID>` before sending to your LLM agent.

```text
Generate a concise post-lecture study summary for students following `<LECTURE_ID>: <TOPIC_TITLE>`.

Save it as: `wiki/student/<LECTURE_ID>_<topic_slug>_summary.md`

## Source constraints
- Draw ONLY from `wiki/sources/<LECTURE_ID>_*.md`, the corresponding live-poll record (`wiki/sources/<POLL_ID>.md`, if available), and the `wiki/topics/` pages they reference.
- Do NOT introduce material from papers, textbooks, or general knowledge that was not covered in the delivered lecture.
- If a concept is tagged `[SIMPLIFIED]` in the wiki, preserve that pedagogical simplification — match the level students were actually taught.
- Exclude concepts that depend on future lectures (note briefly: "we will cover this in Lecture N").

## Content to include
1. **What we covered** — 3–5 bullet points naming the key concepts in the order taught.
2. **Key definitions** — pull canonical terms from `wiki/glossary.md` in student-friendly language (definition + one line on why it matters).
3. **Core ideas explained** — 2–3 short paragraphs on the main concepts, including any worked examples from the lecture.
4. **What you should be able to do** — 3–5 action-oriented statements linked to module learning outcomes.
5. **Self-check questions** — 3–5 questions spanning multiple Bloom's taxonomy levels (recall, conceptual understanding, application/calculation), with answers placed in a collapsible `<details>` block at the bottom.
6. **Common pitfalls** — pull from `Common Student Misconceptions` (including live-poll muddiest points); frame constructively as "watch out for...".
7. **Connections** — one short paragraph linking earlier lectures to what comes next.
8. **Going further (optional)** — 2–3 references drawn ONLY from sources already catalogued in `raw/papers/` or `raw/textbooks/`.

## Style and format
- Length: 600–1,000 words.
- Strip all internal wiki apparatus: NO `[ESTABLISHED]`, `[SIMPLIFIED]`, `[DISPUTED]` tags, NO contradiction IDs, and NO `raw/...` file paths.
- Use clean Markdown with clear equation notation where used in the lecture.
- Reference key lecture figures concisely as `[see slide N of <LECTURE_ID>]`.

## Quality checks before saving
- Every concept appears in the delivered lecture.
- Definitions match `wiki/glossary.md` exactly.
- Learning outcomes are verified against `wiki/assessment/`.
- Append a `student-summary` entry to `wiki/LOG.md` and log any thin-coverage topics discovered while writing into `wiki/gaps.md`.
```

# Prompt: Ingest a New Source from `raw/`

> Replace `<PATH_IN_RAW>` and `<SOURCE_TYPE>` before sending to your LLM agent.

```text
Ingest `<PATH_IN_RAW>` (type: `<lecture | lab | poll-session | paper | textbook | exam | module-spec>`) following the Ingest Workflow in AGENTS.md.

Specifically:
1. Read `<PATH_IN_RAW>` completely without modifying anything inside `raw/`.
2. Create `wiki/sources/<SOURCE_NAME>.md` using `templates/source.md` (or `templates/poll-session.md` for live polls), including full YAML frontmatter and inline citations.
3. Update or create affected pages in `wiki/topics/`, `wiki/labs/`, or `wiki/assessment/` with `[[wikilinks]]`, evidence tags (`[ESTABLISHED]`, `[SIMPLIFIED]`, `[SINGLE-SOURCE]`, etc.), and verbatim numerical values/units.
4. For `poll-session` exports: extract misconceptions and muddiest points into the `Common Student Misconceptions` section of the relevant `wiki/topics/` pages and add prioritized follow-up items to `wiki/gaps.md`. Never include student-identifiable data.
5. Check every claim, value, and definition against existing `wiki/` pages and `wiki/glossary.md`:
   - Add any new key terms to `wiki/glossary.md` in alphabetical order.
   - Log any substantive conflict in `wiki/contradictions.md` with a unique ID (`C___`) and severity (`CRITICAL | IMPORTANT | MINOR | PEDAGOGICAL`), and tag affected pages `[DISPUTED: see C___ in contradictions.md]`.
6. Update `wiki/INDEX.md` and append an `ingest` entry to `wiki/LOG.md`.
7. Run `python3 tools/lint_wiki.py` and fix any structural warnings introduced by this ingest.
```

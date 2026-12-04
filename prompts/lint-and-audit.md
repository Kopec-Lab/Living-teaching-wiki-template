# Prompt: Full 15-Point Wiki Lint & Health Audit

```text
Run a full health check of this teaching wiki:

1. Execute `python3 tools/lint_wiki.py` first and capture all deterministic structural checks (uningested `raw/` files, broken `[[wikilinks]]`, orphan pages, missing frontmatter, `INDEX.md` coverage, glossary ordering, and open `CRITICAL` contradictions).
2. Perform the remaining semantic checks from the 15-Point Audit in AGENTS.md:
   - Citation coverage (flag uncited factual claims or numerical values)
   - Contradiction severity review (can any OPEN items be resolved or reclassified?)
   - Intended learning outcome (ILO) coverage across topics, labs, and exams
   - Numerical and unit consistency across all articles
   - Glossary consistency (are canonical definitions used consistently across topics and exam terms?)
   - Staleness check (`raw/` sources updated more recently than their wiki pages)
3. Update `wiki/gaps.md` and `wiki/contradictions.md` summary counts if needed.
4. Append a `lint` entry to `wiki/LOG.md` summarizing findings and actions taken.
5. Present a concise health report grouped by severity (Action Required / Review / Healthy).
```

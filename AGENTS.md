# AGENTS.md — Living Teaching Wiki Operating Constitution

> **Compatibility:** This file is the canonical instruction set for any LLM agent operating on this repository (Google Antigravity, Claude Code via `CLAUDE.md`, Gemini CLI, Codex, Cursor, etc.).

## Identity

This wiki is a teaching knowledge base for **`SIM101: Introduction to Molecular Simulation`** *(replace with your module code, title, credits, institution, and instructor via `python3 tools/new_course.py`)*.

**Primary purpose:** Compile, organise, and cross-reference all teaching materials into a structured, queryable knowledge base that supports lecture preparation, lab manual updates, exam question design, formative-feedback digestion, and year-on-year module development.

**Accuracy and traceability take absolute priority over completeness or readability.**

---

## Directory Structure

```text
<course-wiki>/
├── AGENTS.md               # This file — rules and conventions (human + LLM co-edited)
├── CLAUDE.md               # Imports AGENTS.md for Claude Code
├── prompts/                # Reusable task prompt templates
├── templates/              # Blank markdown page skeletons
├── tools/                  # Deterministic helper & linting scripts
├── raw/                    # Immutable source documents. NEVER modify.
│   ├── lectures/           # Lecture slides and handouts (.pptx, .docx, .pdf, .md)
│   ├── labs/               # Lab manuals and worksheets (.docx, .pdf, .md)
│   ├── polls/              # Live polling exports (e.g., Mentimeter pdf -> md)
│   ├── papers/             # Supporting research papers (.pdf, .md conversions)
│   ├── textbooks/          # Textbook chapters or excerpts (.pdf, .md)
│   ├── exams/              # Past exam papers and mark schemes (.docx, .pdf, .md)
│   ├── module_specs/       # Module specifications and intended learning outcomes (ILOs)
│   └── assets/             # Extracted figures, diagrams, images
└── wiki/                   # LLM-maintained Obsidian vault. Human reads, LLM writes.
    ├── INDEX.md            # Master catalog of all sources and wiki articles
    ├── LOG.md              # Append-only chronological record of all operations
    ├── overview.md         # Module overview: structure, learning outcomes, topic flow
    ├── glossary.md         # Canonical definitions for all key terms in the module
    ├── contradictions.md   # Conflicts between sources or with current literature
    ├── gaps.md             # Identified gaps in coverage, outdated content, TODOs
    ├── topics/             # Concept articles organised by module topic
    ├── sources/            # One summary page per ingested source
    ├── labs/               # Wiki articles on lab exercises, protocols, expected outcomes
    ├── assessment/         # Exam topics, question bank, ILO coverage matrix
    ├── student/            # Clean student-facing summaries & handouts (internal tags stripped)
    └── reflections/        # Post-delivery instructor reflections
```

---

## Source Format Handling

### Reading sources in `raw/`

Sources arrive in mixed formats. Handle each as follows:

| Format | How to read | Figure handling |
| :--- | :--- | :--- |
| `.md` | Read directly | Inspect referenced images inline when available |
| `.txt` | Read directly | N/A |
| `.docx` | Extract text (including headers, footers, captions) | Note embedded figures as `[DOCX FIGURE: page N, description]`; flag critical diagrams for extraction (e.g., `pandoc --extract-media`) |
| `.pptx` | Extract slide text **and speaker notes** | Note embedded figures as `[SLIDE FIGURE: slide N, description from context]` |
| `.pdf` | Prefer `.md` conversion if available; otherwise extract text | Inspect extracted figure images when available |

### Key rules for source handling

- **Never modify files in `raw/`.** These are the immutable source of truth.
- When a source contains important visual content that cannot be extracted directly, record `[VISUAL CONTENT: description, see raw/path/file, slide/page N]` in the wiki article using surrounding text and captions.
- For scientific diagrams, equations, structures, and energy landscapes: describe quantitatively what they show in words even when the figure file is present.
- Speaker notes in `.pptx` files often hold crucial explanations absent from the slides; always extract and incorporate them.

---

## Ingest Workflow

When asked to process a new source from `raw/`:

1. **Read the source completely.** Include speaker notes (`.pptx`), captions, headers/footers (`.docx`), and aggregate poll charts (`raw/polls/`).
2. **Create `wiki/sources/<SOURCE_NAME>.md`** using `templates/source.md` (or `templates/poll-session.md` for live classroom polls) with YAML frontmatter:
   - `title`, `type` (`lecture | lab | paper | textbook | exam | poll-session | module-spec`), `date`, `topics`, `format`, `path` (relative path in `raw/`).
   - For `poll-session` records (e.g., Mentimeter exports), also include `associated_lecture` and `n_respondents` (aggregate counts only — never record student-identifiable data).
3. **Update `wiki/INDEX.md`** with the metadata entry for the new source and any created/updated wiki pages.
4. **Update or create concept/lab/assessment pages:**
   - Concept already covered → update existing article in `wiki/topics/` and cite the new source.
   - New concept → create a new article in `wiki/topics/` using `templates/topic.md`.
   - Lab manual → create/update an entry in `wiki/labs/` using `templates/lab.md`.
   - Live poll → extract misconceptions and muddiest points into `Common Student Misconceptions` on affected `wiki/topics/` pages and log follow-up actions in `wiki/gaps.md`.
   - Conflict detected → log in `wiki/contradictions.md` with unique ID and severity level, and tag affected articles `[DISPUTED: see C___ in contradictions.md]`.
5. **Update `wiki/glossary.md`:**
   - New term → add canonical entry in alphabetical order.
   - Existing term defined differently → log a contradiction if substantive; note phrasing variant otherwise.
6. **Update cross-references** between related pages using Obsidian `[[wikilinks]]`.
7. **Append to `wiki/LOG.md`:** date, operation type (`ingest`), source processed, files created/modified, key notes.

### Batch ingest

When processing multiple sources at once (e.g., "ingest all lectures"), process them in pedagogical order (by lecture or week number), then run `python3 tools/lint_wiki.py` and a semantic consistency check.

---

## Citation Rules

Every factual claim in a wiki article MUST be traceable to a source:

- **Direct from lecture/lab:** `[raw/lectures/L01_potential_energy.md, §2]` or `[raw/lectures/L03.pptx, slide 12]`
- **From a paper:** `[raw/papers/example_review.md, §2.1]`
- **From a textbook:** `[raw/textbooks/ch04_forcefields.md, §4.3]`
- **From a live poll:** `[raw/polls/W01_live_poll.md, Q3]`
- **Inferred connection:** `[INFERENCE: explanation linking Source A and Source B]`
- **LLM general knowledge (last resort):** `[GENERAL KNOWLEDGE — verify before relying on this]`

**Requires citation:** definitions, numerical values/thresholds, protocol steps, historical attributions, method limitations.  
**Does not need citation:** structural transitions, navigation links, open questions in `gaps.md`.

---

## Evidence and Confidence Tagging

Tag claims in wiki articles where evidence status adds clarity:

| Tag | Meaning |
| :--- | :--- |
| `[ESTABLISHED]` | Textbook-level scientific consensus |
| `[SUPPORTED]` | Multiple independent sources in `raw/` agree |
| `[SINGLE-SOURCE]` | Stated in only one source in `raw/` |
| `[SIMPLIFIED]` | Intentional pedagogical simplification; note full picture briefly |
| `[OUTDATED]` | May no longer reflect current software versions or field practice |
| `[DISPUTED]` | Sources disagree; must reference `[DISPUTED: see C___ in contradictions.md]` |

---

## Numerical Data Integrity

- Copy numerical values verbatim from sources with their original units.
- Never silently round or convert units; if a conversion is helpful, show the verbatim original value alongside the logged conversion.
- Include experimental/computational context (software, force field, temperature, boundary conditions, error bars).
- When multiple sources report slightly different values, retain both with citations.

---

## Core Wiki Files

### `wiki/glossary.md` — Single Source of Truth for Terminology
- Maintain strict alphabetical order under letter headings (`## A`, `## B`, ...).
- Every key concept and exam term must have exactly one canonical definition here (see `templates/glossary-entry.md`).
- No orphan glossary terms: every entry should be referenced via `[[wikilinks]]` or term links from at least one topic page.

### `wiki/contradictions.md` — Contradiction and Consistency Log
Assign every conflict a unique ID (`C001`, `C002`, ...) and severity level:

| Severity | Meaning | Action Timeline |
| :--- | :--- | :--- |
| `CRITICAL` | Students would learn something factually wrong (incorrect equation, wrong units, broken command). | Fix before next delivery. |
| `IMPORTANT` | Substantive disagreement or outdated recommendation that affects understanding. | Review before next academic year. |
| `MINOR` | Cosmetic, rounding, or phrasing inconsistency. | Fix during routine maintenance. |
| `PEDAGOGICAL` | Intentional teaching simplification vs. full research picture. Not an error. | Document and link to `[SIMPLIFIED]`. |

**Never silently resolve a contradiction.** Move resolved items to `## Resolved` with date, rationale, and updated pages.

### `wiki/gaps.md` — Living Curriculum Backlog
Track: uncovered learning outcomes, outdated software/commands, exam topics with thin lecture coverage, recurring live-poll misconceptions, missing worked examples, and `Potential additions` from new literature.

### `wiki/LOG.md` — Append-Only Operations Log
Prefix every entry for grep-ability:
```markdown
## [YYYY-MM-DD] ingest | <Title>
- Source: raw/<path>
- Created: ...
- Updated: ...
- Notes: ...
```

---

## Linting / Health Check (15-Point Audit)

First run the deterministic structural linter:
```bash
python3 tools/lint_wiki.py
```

Then run a semantic audit across all 15 dimensions (see `prompts/lint-and-audit.md`):
1. **Citation coverage** — claims lacking `[raw/...]` citations
2. **Orphan pages** — wiki articles with no inbound `[[wikilinks]]`
3. **Index completeness** — every wiki file listed in `wiki/INDEX.md`
4. **Source coverage** — files in `raw/` missing a `wiki/sources/` summary
5. **Open contradictions** — unresolved `CRITICAL` / `IMPORTANT` items
6. **Contradiction severity review** — items ready to reclassify or resolve
7. **ILO coverage gaps** — learning outcomes without topic/lab/exam alignment
8. **Staleness** — `wiki/` articles older than updated `raw/` sources
9. **Numerical consistency** — thresholds, constants, and units consistent across pages
10. **Software currency** — lab instructions checked against current tool versions
11. **Figure references** — `[VISUAL CONTENT]` / `[SLIDE FIGURE]` tags ready to resolve
12. **Glossary completeness** — key topic terms missing from `wiki/glossary.md`
13. **Glossary orphans** — glossary terms unreferenced by any topic page
14. **Glossary consistency** — topic usage aligned with canonical definitions
15. **Exam term coverage** — past exam terms present in `wiki/glossary.md`

---

## Teaching-Specific Rules

- **Respect pedagogical sequence:** Track prerequisites and forward dependencies on every topic page so explanations never assume untaught material.
- **Preserve worked examples:** Capture full derivations and numerical worked examples verbatim.
- **Assessment alignment:** Link past exam questions in `wiki/assessment/` to learning outcomes, topic pages, and lab exercises; flag over- or under-tested topics.
- **Student-facing summaries (`wiki/student/`):** Use `prompts/student-summary.md` — draw *only* from delivered lecture/poll content, preserve `[SIMPLIFIED]` pedagogical scope, strip internal wiki tags/contradictions/raw paths, and include Bloom-leveled self-check questions with collapsible answers.
- **Weekly lecture prep:** Use `prompts/weekly-lecture-prep.md` to synthesize `sources/`, `topics/`, `gaps.md`, `contradictions.md`, and recent live-poll findings into prioritized `MUST-FIX`, `SHOULD-ADD`, and `NICE-TO-HAVE` recommendations.

---

## What the LLM Must Never Do

- Modify or delete files in `raw/`
- State factual claims without a citation (use `[GENERAL KNOWLEDGE — verify]` only as last resort)
- Silently overwrite contradictory information — always log in `wiki/contradictions.md`
- Invent numerical values, parameter settings, or software commands
- Assume current software versions match older lab manuals
- Remove content from wiki articles without logging why in `wiki/LOG.md`
- Treat intentional pedagogical simplifications as errors — tag them `[SIMPLIFIED]`
- Include student-identifiable data in `raw/` or `wiki/`

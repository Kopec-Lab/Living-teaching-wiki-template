# Living Teaching Wiki Template

An **LLM-operated, Git-versioned, Obsidian-compatible teaching knowledge base** for university modules and technical courses.

Instead of letting lecture slides, lab manuals, past exams, reading lists, and live classroom polls drift out of sync across academic years, this template separates **immutable raw teaching sources** (`raw/`) from a **structured, cross-referenced, LLM-maintained wiki** (`wiki/`). Every factual claim is cited back to a source, pedagogical simplifications are explicitly tagged (`[SIMPLIFIED]`), conflicts are tracked with severity levels (`contradictions.md`), and live in-class formative polls (e.g., Mentimeter exports) feed directly into misconceptions, curriculum gaps, and next year's lecture prep.

> **Included Toy Example:** This repository ships pre-populated with a small, completely synthetic 2-lecture demo course (**`SIM101: Introduction to Molecular Simulation`**) so you can inspect every workflow immediately—including a live-poll ingestion, an intentional `CRITICAL` equation contradiction (`C001`), a pedagogical simplification (`C002`), a student-facing summary, and a working Python structural linter. Run `python3 tools/new_course.py` when you are ready to reset to a blank scaffold for your own course.

---

## Architecture

```mermaid
flowchart LR
    subgraph RAW["raw/ (Immutable Sources — Human Writes, LLM Never Edits)"]
        L["lectures/"]
        LB["labs/"]
        P["polls/ (e.g. Mentimeter)"]
        E["exams/"]
        R["papers/ & textbooks/"]
        S["module_specs/"]
    end

    subgraph AGENT["LLM Agent (AGENTS.md / CLAUDE.md + prompts/)"]
        ING["Ingest & Cross-Reference"]
        PREP["Weekly Lecture Prep"]
        SUM["Student Summary Generator"]
        LINT["15-Point Audit + tools/lint_wiki.py"]
    end

    subgraph WIKI["wiki/ (LLM-Compiled Knowledge Base — Obsidian Vault)"]
        IDX["INDEX.md & LOG.md"]
        TOP["topics/ & labs/"]
        SRC["sources/"]
        GL["glossary.md (Single Source of Truth)"]
        CON["contradictions.md & gaps.md"]
        ASM["assessment/"]
        STU["student/ (Clean Handouts)"]
    end

    RAW --> AGENT
    AGENT --> WIKI
    WIKI -. "Next-year improvements" .-> RAW
```

---

## Key Design Principles

1. **Strict Source Immutability (`raw/` vs `wiki/`):** The agent never modifies files in `raw/`. Every synthesized claim in `wiki/` must carry an inline citation (e.g., `[raw/lectures/L01_potential_energy.md, §3]`) or be explicitly marked `[INFERENCE]` / `[GENERAL KNOWLEDGE — verify]`.
2. **Pedagogical Awareness (`[SIMPLIFIED]`):** University teaching intentionally simplifies complex topics. Rather than flagging simplifications as errors, the wiki tags them `[SIMPLIFIED]`, documents the deeper nuance for the instructor, and preserves the intended level when generating student summaries.
3. **Never Silently Resolve Contradictions:** Conflicts between slides, lab manuals, papers, or exams are logged in `wiki/contradictions.md` with unique IDs (`C001`, `C002`, ...) and severity tiers (`CRITICAL`, `IMPORTANT`, `MINOR`, `PEDAGOGICAL`).
4. **Closed-Loop Formative Feedback:** In-class live polling exports (e.g., Mentimeter word clouds, MCQs, "muddiest point" prompts) are ingested as first-class `poll-session` sources, directly updating *Common Student Misconceptions* and prioritizing fixes in `wiki/gaps.md`.
5. **Clean Student-Facing Outputs:** Reusable prompts (`prompts/student-summary.md`) compile concise, Bloom-leveled post-lecture summaries into `wiki/student/` while stripping internal wiki tags, contradiction IDs, and forward references to untaught weeks.
6. **Deterministic Structural Linting:** A zero-dependency Python CLI (`tools/lint_wiki.py`) checks uningested `raw/` files, broken `[[wikilinks]]`, orphan pages, YAML frontmatter, glossary alphabetical order, `INDEX.md` coverage, and open `CRITICAL` contradictions.

---

## Repository Structure

```text
.
├── AGENTS.md                 # Complete LLM operating constitution (agent-agnostic)
├── CLAUDE.md                 # Imports AGENTS.md for Claude Code compatibility
├── prompts/                  # Copy-paste workflow prompts for your LLM agent
│   ├── ingest-source.md      # Ingest new lectures, labs, papers, exams, or live polls
│   ├── student-summary.md    # Generate clean post-lecture student study summaries
│   ├── weekly-lecture-prep.md# Generate MUST-FIX / SHOULD-ADD / NICE-TO-HAVE prep briefs
│   └── lint-and-audit.md     # Run the full 15-point semantic + structural health check
├── templates/                # Blank markdown skeletons for manual or agent use
│   ├── topic.md
│   ├── source.md
│   ├── poll-session.md
│   ├── lab.md
│   ├── contradiction.md
│   └── glossary-entry.md
├── tools/
│   ├── lint_wiki.py          # Zero-dependency Python structural linter (CI-ready)
│   └── new_course.py         # Reset toy demo into a clean blank scaffold for your course
├── raw/                      # Immutable source documents (populated with SIM101 demo)
│   ├── lectures/
│   ├── labs/
│   ├── polls/
│   ├── papers/
│   ├── textbooks/
│   ├── exams/
│   ├── module_specs/
│   └── assets/
└── wiki/                     # LLM-maintained Obsidian vault (populated with SIM101 demo)
    ├── INDEX.md
    ├── LOG.md
    ├── overview.md
    ├── glossary.md
    ├── contradictions.md
    ├── gaps.md
    ├── topics/
    ├── sources/
    ├── labs/
    ├── assessment/
    ├── student/
    └── reflections/
```

---

## Quickstart

### 1. Explore the Included Toy Course (`SIM101`)

Clone the repository (or click **Use this template** on GitHub) and run the structural linter on the included synthetic demo:

```bash
git clone https://github.com/Kopec-Lab/Living-teaching-wiki-template.git
cd Living-teaching-wiki-template
python3 tools/lint_wiki.py
```

The linter requires only Python 3.9+ (standard library only) and will report the intentional `CRITICAL` demo contradiction (`C001`) planted in Lecture 1.

You can also open the `wiki/` folder directly as a vault in [Obsidian](https://obsidian.md/) to explore the `[[wikilinks]]` graph, contradictions, glossary, and student summary.

### 2. Initialize Your Own Course

Once you have inspected the `SIM101` demo, reset `raw/` and `wiki/` to a clean blank scaffold for your own module (note: `--force` replaces the included `SIM101` demo files):

```bash
python3 tools/new_course.py --code "CHEM201" --title "Physical Chemistry II" --instructor "Dr. Jane Doe" --force
python3 tools/lint_wiki.py --strict
```

### 3. Run Agentic Workflows

Open the repository in your preferred coding/agentic workbench (**Google Antigravity**, **Claude Code**, **Codex**, **Cursor**, or **Gemini CLI**) — it will automatically read `AGENTS.md` / `CLAUDE.md`:

* **Ingest a new source:** Drop a lecture, lab manual, paper, exam, or Mentimeter PDF/Markdown export into `raw/<category>/`, then prompt your agent using `prompts/ingest-source.md`.
* **Prepare next week's lecture:** Use `prompts/weekly-lecture-prep.md` to cross-check `wiki/gaps.md`, `wiki/contradictions.md`, and recent live-poll misconceptions.
* **Generate a student handout:** Use `prompts/student-summary.md` to produce a clean 600–1,000 word revision sheet in `wiki/student/`.
* **Run a health check:** Run `python3 tools/lint_wiki.py` followed by `prompts/lint-and-audit.md` for semantic citation and numerical consistency checks.

---

## Privacy & Institutional IP Note

This template is designed for **local-first, private course repositories**:
* Keep your actual university lecture slides, exam papers, and student poll exports in a **private** Git repository.
* Never commit student-identifiable information (names, IDs, emails) into `raw/polls/` — export aggregate/anonymized responses only.

## License

MIT License — see [LICENSE](LICENSE).

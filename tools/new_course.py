#!/usr/bin/env python3
"""
Reset this template repository into a clean blank scaffold for your own course.

Replaces the included SIM101 synthetic demo inside raw/ and wiki/ with empty
directories and clean starter files, and updates the module header in AGENTS.md.

Usage:
  python3 tools/new_course.py --code CHEM201 --title "Physical Chemistry II" --instructor "Dr. Jane Doe" --force
"""

from __future__ import annotations

import argparse
import datetime as dt
import re
import shutil
import sys
from pathlib import Path

RAW_SUBDIRS = [
    "lectures",
    "labs",
    "polls",
    "papers",
    "textbooks",
    "exams",
    "module_specs",
    "assets",
]

WIKI_SUBDIRS = [
    "topics",
    "sources",
    "labs",
    "assessment",
    "student",
    "reflections",
]


def init_course(root: Path, code: str, title: str, instructor: str, force: bool) -> int:
    raw_dir = root / "raw"
    wiki_dir = root / "wiki"

    if (raw_dir.exists() or wiki_dir.exists()) and not force:
        print(
            "Error: raw/ and/or wiki/ already contain files (such as the SIM101 demo).\n"
            "Re-run with --force to wipe raw/ and wiki/ and initialize a blank course.",
            file=sys.stderr,
        )
        return 1

    for target in (raw_dir, wiki_dir):
        if target.exists():
            shutil.rmtree(target)
        target.mkdir(parents=True)

    for sub in RAW_SUBDIRS:
        d = raw_dir / sub
        d.mkdir(parents=True, exist_ok=True)
        (d / ".gitkeep").write_text("", encoding="utf-8")

    for sub in WIKI_SUBDIRS:
        d = wiki_dir / sub
        d.mkdir(parents=True, exist_ok=True)
        (d / ".gitkeep").write_text("", encoding="utf-8")

    today = dt.date.today().isoformat()

    (wiki_dir / "overview.md").write_text(
        f"# {code}: {title} — Module Overview\n\n"
        f"- **Instructor:** {instructor}\n"
        f"- **Initialized:** {today}\n\n"
        "## Intended Learning Outcomes (ILOs)\n"
        "- **ILO1:** *(Ingest your module specification from `raw/module_specs/`)*\n\n"
        "## Topic Flow\n"
        "*(Populated automatically as lectures and labs are ingested.)*\n",
        encoding="utf-8",
    )

    (wiki_dir / "INDEX.md").write_text(
        f"# {code} Wiki Index\n\n"
        "## Module Overview\n"
        "- [[overview]] — Module structure, learning outcomes, topic sequence\n"
        "- [[glossary]] — Canonical definitions for key module terms\n"
        "- [[contradictions]] — Tracked source conflicts and pedagogical simplifications\n"
        "- [[gaps]] — Coverage gaps, live-poll misconceptions, and future improvements\n\n"
        "## Sources (by type)\n\n"
        "### Lectures\n"
        "| # | Title | File | Topics | Wiki Summary |\n"
        "|---|-------|------|--------|--------------|\n\n"
        "### Live Polls\n"
        "| Week | Date | Respondents | File | Wiki Summary |\n"
        "|------|------|-------------|------|--------------|\n\n"
        "### Lab Manuals\n"
        "| # | Title | Software | File | Wiki Summary |\n"
        "|---|-------|----------|------|--------------|\n\n"
        "### Papers & Textbooks\n"
        "| Citation | File | Topics | Wiki Summary |\n"
        "|----------|------|--------|--------------|\n\n"
        "### Past Exams & Module Specs\n"
        "| Year | Type | File | Wiki Summary |\n"
        "|------|------|------|--------------|\n\n"
        "## Topic Articles\n"
        "| Article | Topics | Last Updated |\n"
        "|---------|--------|--------------|\n\n"
        "## Lab Exercise Articles\n"
        "| Article | Software | Topics |\n"
        "|---------|----------|--------|\n\n"
        "## Student Summaries\n"
        "| Handout | Lecture |\n"
        "|---------|---------|\n\n"
        "## Assessment Coverage\n"
        "| Learning Outcome | Covered By (Topics) | Covered By (Labs) | Exam History |\n"
        "|------------------|---------------------|-------------------|--------------|\n",
        encoding="utf-8",
    )

    (wiki_dir / "glossary.md").write_text(
        f"# {code} Glossary\n\n"
        "Canonical single-source-of-truth definitions listed alphabetically.\n",
        encoding="utf-8",
    )

    (wiki_dir / "contradictions.md").write_text(
        f"# {code} Contradictions Log\n\n"
        "Summary statistics:\n"
        "- Total: 0 (CRITICAL: 0, IMPORTANT: 0, MINOR: 0, PEDAGOGICAL: 0)\n"
        "- Open: 0 | Resolved: 0 | Won't-fix: 0\n\n"
        "## Open — CRITICAL\n\n"
        "## Open — IMPORTANT\n\n"
        "## Open — MINOR\n\n"
        "## Open — PEDAGOGICAL\n\n"
        "## Resolved\n",
        encoding="utf-8",
    )

    (wiki_dir / "gaps.md").write_text(
        f"# {code} Gaps & Improvement Backlog\n\n"
        "## Missing Sources (not yet ingested)\n"
        "- Module specification / learning outcomes (`raw/module_specs/`)\n\n"
        "## Content & Assessment Gaps\n\n"
        "## Potential Additions\n",
        encoding="utf-8",
    )

    (wiki_dir / "LOG.md").write_text(
        f"# {code} Operations Log\n\n"
        f"## [{today}] init | Initialized blank teaching wiki\n"
        f"- Module: {code}: {title}\n"
        f"- Instructor: {instructor}\n",
        encoding="utf-8",
    )

    agents_path = root / "AGENTS.md"
    if agents_path.is_file():
        text = agents_path.read_text(encoding="utf-8")
        updated = re.sub(
            r"This wiki is a teaching knowledge base for \*\*`[^`]+`\*\*.*",
            f"This wiki is a teaching knowledge base for **`{code}: {title}`**, taught by {instructor}.",
            text,
            count=1,
        )
        agents_path.write_text(updated, encoding="utf-8")

    print(f"Initialized clean teaching wiki for {code}: {title}")
    print("Next steps:")
    print("  1. Drop your lecture/lab/poll/exam sources into raw/")
    print("  2. Run your LLM agent with prompts/ingest-source.md")
    print("  3. Run python3 tools/lint_wiki.py")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Initialize a blank Living Teaching Wiki.")
    parser.add_argument("--code", required=True, help="Module code (e.g., CHEM201)")
    parser.add_argument("--title", required=True, help="Module title")
    parser.add_argument("--instructor", default="Module Leader", help="Instructor name")
    parser.add_argument(
        "--force",
        action="store_true",
        help="Required to overwrite existing raw/ and wiki/ contents (e.g. the SIM101 demo).",
    )
    parser.add_argument(
        "--root",
        type=Path,
        default=Path(__file__).resolve().parent.parent,
        help="Repository root directory.",
    )
    args = parser.parse_args()
    return init_course(args.root, args.code, args.title, args.instructor, args.force)


if __name__ == "__main__":
    sys.exit(main())

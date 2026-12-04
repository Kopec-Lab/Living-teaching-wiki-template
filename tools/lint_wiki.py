#!/usr/bin/env python3
"""
Deterministic structural linter for a Living Teaching Wiki repository.

Zero external dependencies (Python 3.9+ standard library only).

Checks performed:
  1. Un-ingested raw/ sources (files in raw/ not referenced in wiki/sources/)
  2. Broken Obsidian [[wikilinks]] across wiki/
  3. Orphan concept/lab/assessment pages (no inbound [[wikilinks]] outside INDEX.md)
  4. Missing or incomplete YAML frontmatter on topics/, sources/, and labs/
  5. wiki/INDEX.md completeness (every wiki markdown file catalogued)
  6. wiki/glossary.md alphabetical ordering of terms
  7. Open CRITICAL / IMPORTANT entries in wiki/contradictions.md
  8. Student-summary cleanliness (no internal wiki tags or raw/ paths in wiki/student/)

Usage:
  python3 tools/lint_wiki.py
  python3 tools/lint_wiki.py --strict
  python3 tools/lint_wiki.py --json
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any

WIKILINK_RE = re.compile(r"\[\[([^\]|#]+)(?:#[^\]|]+)?(?:\|[^\]]+)?\]\]")
FENCED_CODE_RE = re.compile(r"```.*?```", re.DOTALL)
INLINE_CODE_RE = re.compile(r"`[^`]+`")
INTERNAL_TAG_RE = re.compile(
    r"\[(ESTABLISHED|SUPPORTED|SINGLE-SOURCE|SIMPLIFIED|OUTDATED|DISPUTED|INFERENCE|GENERAL KNOWLEDGE|raw/)"
)
CONTRADICTION_RE = re.compile(
    r"^###\s+\[ID:\s*(C\d+)\]\s+\[(CRITICAL|IMPORTANT|MINOR|PEDAGOGICAL)\]\s+(.+)$",
    re.MULTILINE,
)


def strip_code(text: str) -> str:
    text = FENCED_CODE_RE.sub("", text)
    return INLINE_CODE_RE.sub("", text)


def parse_frontmatter(text: str) -> dict[str, str]:
    """Minimal YAML frontmatter parser (top-level key: value pairs)."""
    if not text.startswith("---\n"):
        return {}
    end = text.find("\n---", 4)
    if end == -1:
        return {}
    block = text[4:end]
    meta: dict[str, str] = {}
    for line in block.splitlines():
        line = line.strip()
        if not line or line.startswith("#") or line.startswith("- "):
            continue
        if ":" in line:
            k, v = line.split(":", 1)
            meta[k.strip()] = v.strip().strip('"').strip("'")
    return meta


def collect_wiki_files(wiki_dir: Path) -> list[Path]:
    files: list[Path] = []
    for p in sorted(wiki_dir.rglob("*.md")):
        if any(part.startswith(".") for part in p.relative_to(wiki_dir).parts):
            continue
        files.append(p)
    return files


def lint_repo(root: Path) -> dict[str, Any]:
    raw_dir = root / "raw"
    wiki_dir = root / "wiki"

    errors: list[str] = []
    warnings: list[str] = []
    info: list[str] = []

    if not wiki_dir.is_dir():
        errors.append("Missing wiki/ directory.")
        return {"errors": errors, "warnings": warnings, "info": info}

    wiki_files = collect_wiki_files(wiki_dir)
    known_targets: set[str] = set()
    rel_map: dict[Path, str] = {}

    for p in wiki_files:
        rel = p.relative_to(wiki_dir).as_posix()
        rel_no_ext = rel[:-3]
        rel_map[p] = rel
        known_targets.add(p.stem.lower())
        known_targets.add(rel_no_ext.lower())
        known_targets.add(rel.lower())

    # 1. Source coverage (raw/ -> wiki/sources/)
    ingested_paths: set[str] = set()
    sources_dir = wiki_dir / "sources"
    if sources_dir.is_dir():
        for sp in sorted(sources_dir.glob("*.md")):
            fm = parse_frontmatter(sp.read_text(encoding="utf-8"))
            if "path" in fm and fm["path"]:
                ingested_paths.add(fm["path"].rstrip("/"))

    if raw_dir.is_dir():
        for rp in sorted(raw_dir.rglob("*")):
            if rp.is_dir():
                continue
            rel_parts = rp.relative_to(raw_dir).parts
            if any(part.startswith(".") for part in rel_parts):
                continue
            if rel_parts and rel_parts[0] == "assets":
                continue
            rel_raw = f"raw/{rp.relative_to(raw_dir).as_posix()}"
            parent_raw = f"raw/{rp.parent.relative_to(raw_dir).as_posix()}"
            if rel_raw not in ingested_paths and parent_raw not in ingested_paths:
                warnings.append(f"Uningested raw source: {rel_raw}")

    # 2 & 3. Wikilink integrity & orphan detection
    inbound: dict[str, set[str]] = {p.stem.lower(): set() for p in wiki_files}

    for p in wiki_files:
        text = strip_code(p.read_text(encoding="utf-8"))
        rel = rel_map[p]
        for match in WIKILINK_RE.finditer(text):
            target = match.group(1).strip()
            t_low = target.lower()
            if t_low not in known_targets:
                errors.append(f"Broken wikilink in wiki/{rel}: [[{target}]]")
            else:
                stem = Path(t_low).stem
                if rel != "INDEX.md" and stem in inbound and stem != p.stem.lower():
                    inbound[stem].add(rel)

    for p in wiki_files:
        parts = p.relative_to(wiki_dir).parts
        if len(parts) >= 2 and parts[0] in {"topics", "labs", "assessment"}:
            if not inbound.get(p.stem.lower()):
                warnings.append(
                    f"Orphan wiki page (no inbound [[wikilinks]] outside INDEX.md): wiki/{rel_map[p]}"
                )

    # 4. Frontmatter checks
    for p in wiki_files:
        parts = p.relative_to(wiki_dir).parts
        if len(parts) < 2:
            continue
        folder = parts[0]
        if folder not in {"topics", "sources", "labs"}:
            continue
        fm = parse_frontmatter(p.read_text(encoding="utf-8"))
        if not fm:
            errors.append(f"Missing YAML frontmatter: wiki/{rel_map[p]}")
            continue
        required = {
            "topics": ["title", "last_updated"],
            "sources": ["title", "type", "path", "date"],
            "labs": ["title", "source"],
        }[folder]
        for key in required:
            if not fm.get(key):
                warnings.append(f"Missing frontmatter key '{key}' in wiki/{rel_map[p]}")

    # 5. INDEX.md completeness
    index_path = wiki_dir / "INDEX.md"
    if not index_path.is_file():
        errors.append("Missing wiki/INDEX.md.")
    else:
        index_text = index_path.read_text(encoding="utf-8").lower()
        for p in wiki_files:
            if p.name in {"INDEX.md", "LOG.md"}:
                continue
            rel_no_ext = rel_map[p][:-3].lower()
            if p.stem.lower() not in index_text and rel_no_ext not in index_text:
                warnings.append(f"Not catalogued in wiki/INDEX.md: wiki/{rel_map[p]}")

    # 6. Glossary alphabetical order
    glossary_path = wiki_dir / "glossary.md"
    if glossary_path.is_file():
        terms = re.findall(
            r"^###\s+(.+)$", glossary_path.read_text(encoding="utf-8"), re.MULTILINE
        )
        cleaned = [t.strip() for t in terms]
        if cleaned != sorted(cleaned, key=lambda s: s.lower()):
            warnings.append("wiki/glossary.md terms are not in strict alphabetical order.")
        info.append(f"Glossary terms indexed: {len(cleaned)}")

    # 7. Contradictions status
    contradictions_path = wiki_dir / "contradictions.md"
    if contradictions_path.is_file():
        c_text = contradictions_path.read_text(encoding="utf-8")
        open_section = c_text.split("## Resolved", 1)[0]
        open_items = CONTRADICTION_RE.findall(open_section)
        counts = {"CRITICAL": 0, "IMPORTANT": 0, "MINOR": 0, "PEDAGOGICAL": 0}
        for cid, sev, title in open_items:
            counts[sev] += 1
            if sev == "CRITICAL":
                warnings.append(f"Open CRITICAL contradiction {cid}: {title.strip()}")
        info.append(
            "Open contradictions: "
            + ", ".join(f"{k}={v}" for k, v in counts.items())
        )

    # 8. Student summary hygiene (no internal apparatus leaked)
    student_dir = wiki_dir / "student"
    if student_dir.is_dir():
        for sp in sorted(student_dir.glob("*.md")):
            s_text = sp.read_text(encoding="utf-8")
            m = INTERNAL_TAG_RE.search(s_text)
            if m:
                errors.append(
                    f"Internal wiki tag or raw/ path leaked into student summary wiki/student/{sp.name}: {m.group(0)}"
                )

    info.insert(0, f"Wiki pages scanned: {len(wiki_files)}")
    return {"errors": errors, "warnings": warnings, "info": info}


def main() -> int:
    parser = argparse.ArgumentParser(description="Lint a Living Teaching Wiki repository.")
    parser.add_argument(
        "--root",
        type=Path,
        default=Path(__file__).resolve().parent.parent,
        help="Repository root directory (default: parent of tools/).",
    )
    parser.add_argument(
        "--strict",
        action="store_true",
        help="Exit with code 1 if any warnings or errors are reported.",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        dest="as_json",
        help="Print machine-readable JSON output.",
    )
    args = parser.parse_args()

    result = lint_repo(args.root)

    if args.as_json:
        print(json.dumps(result, indent=2))
    else:
        print("=== Living Teaching Wiki Structural Lint ===")
        for line in result["info"]:
            print(f"  [INFO] {line}")
        if result["errors"]:
            print("\nErrors:")
            for err in result["errors"]:
                print(f"  [ERROR] {err}")
        if result["warnings"]:
            print("\nWarnings:")
            for warn in result["warnings"]:
                print(f"  [WARN] {warn}")
        if not result["errors"] and not result["warnings"]:
            print("\nAll structural checks passed cleanly.")

    if result["errors"]:
        return 1
    if args.strict and result["warnings"]:
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())

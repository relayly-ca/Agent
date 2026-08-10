#!/usr/bin/env python3
"""Validate every SKILL.md in skills/.

Checks that each skill parses as YAML frontmatter plus a non-empty body, carries
the fields Hermes reads, sits at skills/<category>/<name>/SKILL.md with the
directory name matching `name`, and that names are unique across the bench.

Exits non-zero on the first set of problems found, so it works as a CI gate.

Usage:
    python3 tools/check_skills.py
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

import yaml

REPO = Path(__file__).resolve().parent.parent
# The specialist bench and the Business in a Box department pack ship as
# separate installable trees but share the same SKILL.md contract.
SKILL_TREES = (REPO / "skills", REPO / "business-in-a-box" / "skills")

REQUIRED = ("name", "description", "version", "author", "license", "platforms")
FRONTMATTER_RE = re.compile(r"\A---\r?\n(.*?)\r?\n---\r?\n(.*)\Z", re.DOTALL)

# Hermes' skill category vocabulary (bundled + optional trees).
KNOWN_CATEGORIES = {
    "autonomous-ai-agents", "communication", "creative", "data-science",
    "devops", "email", "finance", "github", "health", "mcp", "media",
    "migration", "mlops", "note-taking", "payments", "productivity",
    "research", "security", "smart-home", "social-media",
    "software-development",
    # Added by this repo's Business in a Box pack.
    "business-operations",
}


def main() -> int:
    trees = [t for t in SKILL_TREES if t.is_dir()]
    if not trees:
        print("error: no skill trees found", file=sys.stderr)
        return 1

    problems: list[str] = []
    seen: dict[str, Path] = {}
    count = 0

    skill_files = sorted(f for tree in trees for f in tree.rglob("SKILL.md"))
    for skill_md in skill_files:
        rel = skill_md.relative_to(REPO)
        match = FRONTMATTER_RE.match(skill_md.read_text(encoding="utf-8"))
        if not match:
            problems.append(f"{rel}: no YAML frontmatter block")
            continue

        try:
            fm = yaml.safe_load(match.group(1))
        except yaml.YAMLError as exc:
            problems.append(f"{rel}: invalid YAML — {exc}")
            continue

        if not isinstance(fm, dict):
            problems.append(f"{rel}: frontmatter is not a mapping")
            continue

        missing = [k for k in REQUIRED if k not in fm]
        if missing:
            problems.append(f"{rel}: missing field(s): {', '.join(missing)}")

        if not match.group(2).strip():
            problems.append(f"{rel}: empty body")

        name = fm.get("name")
        if name:
            if skill_md.parent.name != name:
                problems.append(
                    f"{rel}: directory '{skill_md.parent.name}' != name '{name}'"
                )
            if name in seen:
                problems.append(f"{rel}: duplicate name '{name}' (also {seen[name]})")
            else:
                seen[name] = rel

        category = skill_md.parent.parent.name
        if category not in KNOWN_CATEGORIES:
            problems.append(
                f"{rel}: category '{category}' is not one Hermes recognises"
            )

        count += 1

    if problems:
        print(f"{len(problems)} problem(s) across {count} skill(s):\n", file=sys.stderr)
        for problem in problems:
            print(f"  {problem}", file=sys.stderr)
        return 1

    print(f"ok — {count} skills valid")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

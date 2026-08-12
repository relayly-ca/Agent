#!/usr/bin/env python3
"""Generate the delegation roster from the skills/ tree.

Hermes routes work by reading a skill's frontmatter, but picking a specialist
out of ~40 requires seeing the whole bench at once. This script derives two
artifacts from skills/ so neither can drift from what is actually installed:

  roster.json  — machine-readable index (name, division, desk, description, tags)
  ROSTER.md    — the human-readable org chart

Desks are assigned from a keyword table rather than hand-maintained lists, so a
newly converted skill lands on a desk automatically.

Usage:
    python3 tools/build_roster.py
"""

from __future__ import annotations

import json
import re
from pathlib import Path

import yaml

REPO = Path(__file__).resolve().parent.parent
SKILLS = REPO / "skills"

# Hermes skill category -> division label shown in the org chart.
DIVISIONS: dict[str, str] = {
    "autonomous-ai-agents": "Command",
    "software-development": "Engineering",
    "data-science": "Data & AI",
    "research": "Research & Notes",
    "note-taking": "Research & Notes",
    "devops": "Infrastructure",
    "security": "Security",
    "productivity": "Product",
}

# Desk assignment inside a division. First matching rule wins; order matters.
DESK_RULES: list[tuple[str, tuple[str, ...]]] = [
    ("Orchestration", ("agent-organizer", "agent-org-chart")),
    ("Review & Quality", ("code-reviewer", "architect-reviewer", "qa-expert",
                          "test-automator", "debugger")),
    ("Frontend & UX", ("frontend", "react", "nextjs", "ui-designer",
                       "ux-designer", "electron", "mobile")),
    ("Architecture", ("backend-architect", "full-stack", "legacy-modernizer")),
    ("Languages", ("typescript", "python-pro", "golang")),
    ("Docs & DX", ("api-documenter", "documentation-expert", "dx-optimizer")),
    ("Databases", ("database-optimizer", "postgres", "graphql-architect")),
    ("ML & Modeling", ("ml-engineer", "ai-engineer", "prompt-engineer",
                       "data-scientist")),
    ("Pipelines", ("data-engineer",)),
    ("Sources", ("notebook-librarian",)),
    ("Vault", ("vault-scribe",)),
    ("Incident Response", ("incident-responder", "devops-incident")),
    ("Platform", ("cloud-architect", "deployment-engineer", "performance-engineer")),
]

FRONTMATTER_RE = re.compile(r"\A---\r?\n(.*?)\r?\n---", re.DOTALL)


def desk_for(name: str) -> str:
    for desk, needles in DESK_RULES:
        if any(needle in name for needle in needles):
            return desk
    return "General"


def load_skills() -> list[dict]:
    entries: list[dict] = []
    for skill_md in sorted(SKILLS.rglob("SKILL.md")):
        match = FRONTMATTER_RE.match(skill_md.read_text(encoding="utf-8"))
        if not match:
            continue
        fm = yaml.safe_load(match.group(1)) or {}
        category = skill_md.parent.parent.name
        hermes_meta = (fm.get("metadata") or {}).get("hermes") or {}
        entries.append(
            {
                "name": fm.get("name", skill_md.parent.name),
                "category": category,
                "division": DIVISIONS.get(category, category),
                "desk": desk_for(fm.get("name", skill_md.parent.name)),
                "description": fm.get("description", ""),
                "tags": hermes_meta.get("tags", []),
                "path": str(skill_md.relative_to(REPO)),
            }
        )
    return entries


def build_markdown(entries: list[dict]) -> str:
    by_division: dict[str, dict[str, list[dict]]] = {}
    for entry in entries:
        by_division.setdefault(entry["division"], {}).setdefault(
            entry["desk"], []
        ).append(entry)

    order = ["Command", "Engineering", "Data & AI", "Research & Notes",
             "Infrastructure", "Security", "Product"]
    divisions = [d for d in order if d in by_division]
    divisions += [d for d in sorted(by_division) if d not in order]

    lines = [
        "# Roster",
        "",
        f"{len(entries)} specialists, generated from `skills/` by "
        "`tools/build_roster.py`. Do not edit by hand.",
        "",
    ]
    for division in divisions:
        desks = by_division[division]
        total = sum(len(v) for v in desks.values())
        lines += [f"## {division} ({total})", ""]
        for desk in sorted(desks):
            lines.append(f"**{desk}**")
            lines.append("")
            for entry in sorted(desks[desk], key=lambda e: e["name"]):
                summary = entry["description"].split(".")[0].strip()
                if len(summary) > 110:
                    summary = summary[:107].rstrip() + "..."
                lines.append(f"- `{entry['name']}` — {summary}")
            lines.append("")
    return "\n".join(lines)


def main() -> int:
    entries = load_skills()
    if not entries:
        raise SystemExit("error: no skills found — run tools/convert_subagents.py first")

    (REPO / "roster.json").write_text(
        json.dumps(entries, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    (REPO / "ROSTER.md").write_text(build_markdown(entries), encoding="utf-8")

    divisions = sorted({e["division"] for e in entries})
    print(f"roster.json + ROSTER.md: {len(entries)} skills across "
          f"{len(divisions)} divisions ({', '.join(divisions)})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

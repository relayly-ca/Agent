#!/usr/bin/env python3
"""Convert Claude Code subagent definitions into Hermes Agent skills.

Source format (lst97/claude-code-sub-agents), one file per agent:

    ---
    name: debugger
    description: Debugging specialist for errors...
    tools: Read, Write, Edit, Grep, Bash, ..., mcp__context7__resolve-library-id
    model: sonnet
    ---
    # Debugger
    ...body...

Target format (Hermes Agent), one directory per skill:

    skills/<category>/<name>/SKILL.md

    ---
    name: debugger
    description: ...
    version: 1.0.0
    author: ...
    license: MIT
    platforms: [linux, macos, windows]
    metadata:
      hermes:
        tags: [...]
        related_skills: [...]
    ---
    ...body...

The conversion is deliberately mechanical so it can be re-run when upstream
changes: re-clone the source and run this script again. Prose from the source
body is preserved verbatim; only the frontmatter, the tool vocabulary, and the
MCP block are rewritten, plus a generated "When to Use" section that Hermes
relies on for skill selection.

Usage:
    python3 tools/convert_subagents.py --source /path/to/claude-code-sub-agents
"""

from __future__ import annotations

import argparse
import re
import shutil
import sys
from dataclasses import dataclass
from pathlib import Path

# --- Claude Code tool name -> Hermes tool name -------------------------------
# Hermes' tool vocabulary comes from toolsets.py in NousResearch/hermes-agent.
# Anything with no Hermes equivalent maps to None and is dropped (the MCP
# entries below are handled separately, not silently discarded).
TOOL_MAP: dict[str, str | None] = {
    "Read": "read_file",
    "Write": "write_file",
    "Edit": "patch",
    "MultiEdit": "patch",
    "NotebookEdit": "patch",
    "Grep": "search_files",
    "Glob": "search_files",
    "LS": "search_files",
    "Bash": "terminal",
    "WebSearch": "web_search",
    "WebFetch": "web_extract",
    "Task": "delegate_task",
    "TodoWrite": "todo",
}

# Upstream categories -> Hermes' skill category vocabulary.
CATEGORY_MAP: dict[str, str] = {
    "development": "software-development",
    "quality-testing": "software-development",
    "specialization": "software-development",
    "data-ai": "data-science",
    "infrastructure": "devops",
    "security": "security",
    "business": "productivity",
    # agents/agent-organizer.md sits at the root of the upstream tree.
    "": "autonomous-ai-agents",
}

FRONTMATTER_RE = re.compile(r"\A---\r?\n(.*?)\r?\n---\r?\n?(.*)\Z", re.DOTALL)
# Upstream frontmatter values contain unescaped colons, so a real YAML parse is
# unreliable here. These keys are the entire schema, so a line scan is exact.
KNOWN_KEYS = ("name", "description", "tools", "model")

MCP_BLOCK_RE = re.compile(
    r"^\*\*MCP Integration\*\*:\s*\n(?:\n?[-*] .*\n)+", re.MULTILINE
)
EXPERTISE_RE = re.compile(r"^\*\*Expertise\*\*:\s*(.+)$", re.MULTILINE)

STOPWORDS = {
    "and", "the", "for", "with", "any", "all", "into", "from", "using", "use",
    "their", "this", "that", "each", "other", "such", "based", "via", "across",
}


@dataclass
class Subagent:
    name: str
    description: str
    tools_raw: str
    model: str
    body: str
    category: str
    source_path: Path


def parse_frontmatter(text: str, path: Path) -> tuple[dict[str, str], str]:
    match = FRONTMATTER_RE.match(text)
    if not match:
        raise ValueError(f"{path}: no YAML frontmatter block")
    raw, body = match.group(1), match.group(2)

    fields: dict[str, str] = {}
    current: str | None = None
    for line in raw.splitlines():
        key_match = re.match(r"^([A-Za-z_][A-Za-z0-9_]*):\s*(.*)$", line)
        if key_match and key_match.group(1) in KNOWN_KEYS:
            current = key_match.group(1)
            fields[current] = key_match.group(2).strip()
        elif current and line.strip():
            # Folded continuation line.
            fields[current] = f"{fields[current]} {line.strip()}".strip()
    return fields, body


def map_tools(raw: str) -> tuple[list[str], list[str]]:
    """Return (hermes_tools, dropped_mcp_tools), order-preserving and deduped."""
    hermes: list[str] = []
    mcp: list[str] = []
    for item in (t.strip() for t in raw.split(",")):
        if not item:
            continue
        if item.startswith("mcp__"):
            server = item.split("__")[1] if "__" in item else item
            if server not in mcp:
                mcp.append(server)
            continue
        mapped = TOOL_MAP.get(item)
        if mapped and mapped not in hermes:
            hermes.append(mapped)
    return hermes, mcp


def derive_tags(agent: Subagent) -> list[str]:
    """Deterministic tags: name tokens + salient terms from the Expertise line."""
    tags: list[str] = []

    def push(value: str) -> None:
        value = value.strip().strip(".,;()").lower()
        if len(value) < 3 or value in STOPWORDS or value in tags:
            return
        tags.append(value)

    for token in agent.name.split("-"):
        push(token)

    expertise = EXPERTISE_RE.search(agent.body)
    if expertise:
        # Strip parentheticals from the whole line first — they contain commas
        # ("debugging tools (GDB, profilers)") and would otherwise split badly.
        line = re.sub(r"\([^)]*\)", "", expertise.group(1))
        for phrase in line.split(","):
            phrase = phrase.strip()
            # Keep short noun phrases whole; they read better than single words.
            if 0 < len(phrase.split()) <= 3:
                push(phrase.replace(" ", "-"))
            if len(tags) >= 8:
                break

    return tags[:8]


def build_when_to_use(agent: Subagent) -> str:
    """Hermes selects skills on trigger criteria, which upstream folds into
    `description`. Unfold it into an explicit section."""
    desc = agent.description
    proactive = "proactiv" in desc.lower()

    # Upstream states triggers as "Use PROACTIVELY for X, Y, and Z." / "Use for X."
    triggers: list[str] = []
    for sentence in re.split(r"(?<=[.!])\s+", desc):
        if re.search(r"\bUse\b", sentence):
            cleaned = re.sub(
                r"^.*?\bUse\b\s*(?:PROACTIVELY|proactively)?\s*(?:for|when|to)?\s*",
                "",
                sentence,
            ).strip(" .")
            if cleaned:
                triggers.extend(
                    part.strip(" .")
                    for part in re.split(r",\s*(?:and\s+)?|\s+and\s+", cleaned)
                    if len(part.strip(" .")) > 3
                )

    lines = ["## When to Use", ""]
    if triggers:
        for trigger in triggers[:6]:
            lines.append(f"- {trigger[0].upper()}{trigger[1:]}")
    else:
        lines.append(f"- {desc.rstrip('.')}")
    if proactive:
        lines.append("")
        lines.append(
            "Upstream marks this agent as proactive: load it when the task "
            "matches, without waiting to be asked by name."
        )
    return "\n".join(lines)


def build_tools_section(agent: Subagent, hermes_tools: list[str], mcp: list[str]) -> str:
    lines = ["## Tools", ""]
    if hermes_tools:
        lines.append(
            "Primary Hermes tools for this skill: "
            + ", ".join(f"`{t}`" for t in hermes_tools)
            + "."
        )
    else:
        lines.append("This skill is advisory and needs no specific tools.")

    if mcp:
        lines += [
            "",
            "The upstream agent also assumed these MCP servers: "
            + ", ".join(f"`{m}`" for m in mcp)
            + ". Hermes does not bundle them. Attach equivalents through "
            "`hermes mcp` if you want that capability; otherwise the skill "
            "degrades gracefully to `web_search` / `web_extract` for lookups "
            "and to plain step-by-step reasoning for planning.",
        ]
    return "\n".join(lines)


def yaml_list(values: list[str]) -> str:
    return "[" + ", ".join(values) + "]"


def yaml_scalar(value: str) -> str:
    """Emit a YAML-safe double-quoted scalar (descriptions contain colons)."""
    return '"' + value.replace("\\", "\\\\").replace('"', '\\"') + '"'


def render_skill(agent: Subagent, siblings: list[str], attribution: str) -> str:
    hermes_tools, mcp = map_tools(agent.tools_raw)
    tags = derive_tags(agent)
    related = [s for s in siblings if s != agent.name][:4]

    body = agent.body.strip()
    # The upstream MCP bullet block names servers Hermes doesn't ship; the
    # generated Tools section states the same information accurately.
    body = MCP_BLOCK_RE.sub("", body).strip()

    # Insert the generated sections after the title + intro, before the first H2.
    first_h2 = re.search(r"^## ", body, re.MULTILINE)
    generated = build_when_to_use(agent) + "\n\n" + build_tools_section(
        agent, hermes_tools, mcp
    )
    if first_h2:
        idx = first_h2.start()
        body = body[:idx] + generated + "\n\n" + body[idx:]
    else:
        body = body + "\n\n" + generated

    description = agent.description.strip()
    if len(description) > 320:
        description = description[:317].rstrip() + "..."

    frontmatter = [
        "---",
        f"name: {agent.name}",
        "description: " + yaml_scalar(description),
        "version: 1.0.0",
        f"author: {attribution}",
        "license: MIT",
        "platforms: [linux, macos, windows]",
        "metadata:",
        "  hermes:",
        f"    tags: {yaml_list(tags)}",
        f"    related_skills: {yaml_list(related)}",
        "    source:",
        "      upstream: lst97/claude-code-sub-agents",
        f"      path: {agent.source_path.as_posix()}",
        "---",
    ]
    return "\n".join(frontmatter) + "\n\n" + body + "\n"


def clean_generated(dest: Path) -> int:
    """Remove only skills this script generated.

    Generated skills carry `metadata.hermes.source.upstream` in their
    frontmatter; hand-written ones (chief-of-staff, agent-org-chart) do not, and
    a blanket rmtree would silently delete them.
    """
    removed = 0
    for skill_md in sorted(dest.rglob("SKILL.md")):
        match = FRONTMATTER_RE.match(skill_md.read_text(encoding="utf-8"))
        if not match:
            continue
        if "upstream: lst97/claude-code-sub-agents" not in match.group(1):
            continue
        shutil.rmtree(skill_md.parent)
        removed += 1
    # Drop category dirs left empty behind them.
    for category in sorted(p for p in dest.iterdir() if p.is_dir()):
        if not any(category.iterdir()):
            category.rmdir()
    return removed


def load_subagents(source: Path) -> list[Subagent]:
    agents_dir = source / "agents"
    if not agents_dir.is_dir():
        raise SystemExit(f"error: {agents_dir} not found — is --source a clone of the repo?")

    agents: list[Subagent] = []
    for path in sorted(agents_dir.rglob("*.md")):
        rel = path.relative_to(agents_dir)
        category = rel.parts[0] if len(rel.parts) > 1 else ""
        fields, body = parse_frontmatter(path.read_text(encoding="utf-8"), path)
        if "name" not in fields:
            print(f"  skip {rel} (no name field)", file=sys.stderr)
            continue
        agent = Subagent(
            name=fields["name"].strip(),
            description=fields.get("description", "").strip(),
            tools_raw=fields.get("tools", ""),
            model=fields.get("model", "").strip(),
            body=body,
            category=category,
            source_path=Path("agents") / rel,
        )
        agents.append(agent)
    return agents


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--source",
        required=True,
        type=Path,
        help="path to a clone of lst97/claude-code-sub-agents",
    )
    parser.add_argument(
        "--dest",
        type=Path,
        default=Path(__file__).resolve().parent.parent / "skills",
        help="output skills/ tree (default: <repo>/skills)",
    )
    parser.add_argument(
        "--clean",
        action="store_true",
        help="remove the destination tree before writing",
    )
    args = parser.parse_args()

    agents = load_subagents(args.source)
    if not agents:
        raise SystemExit("error: no subagents found")

    if args.clean and args.dest.exists():
        removed = clean_generated(args.dest)
        print(f"  cleaned {removed} generated skills (hand-written ones kept)")

    attribution = "SIO TOU LAI (lst97), adapted for Hermes Agent"

    by_category: dict[str, list[Subagent]] = {}
    for agent in agents:
        target = CATEGORY_MAP.get(agent.category, "software-development")
        by_category.setdefault(target, []).append(agent)

    written = 0
    for category, members in sorted(by_category.items()):
        sibling_names = [m.name for m in members]
        for agent in members:
            out_dir = args.dest / category / agent.name
            out_dir.mkdir(parents=True, exist_ok=True)
            (out_dir / "SKILL.md").write_text(
                render_skill(agent, sibling_names, attribution), encoding="utf-8"
            )
            written += 1
        print(f"  {category}: {len(members)} skills")

    print(f"\nWrote {written} skills to {args.dest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

---
name: agent-org-chart
description: "Route a task to the right specialist on the installed bench and launch them with delegate_task. Use when a request spans more than one discipline, names a role (\"have the security auditor look at this\"), or is large enough that one pass over it will miss something."
version: 1.0.0
author: relayly-ca/agent
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [orchestration, delegation, routing, org-chart, multi-agent, subagents]
    related_skills: [agent-organizer, plan, requesting-code-review]
---

# Agent Org Chart

This repo installs a bench of specialist skills into `$HERMES_HOME/skills/`.
This skill is how you staff a task from that bench instead of doing everything
in one context.

## When to Use

- A request spans more than one discipline (schema + API + frontend).
- The user names a role: "get the security auditor on this", "what would a
  staff SRE say".
- The work is large enough that a single pass will miss something, and the
  parts are independent enough to run in parallel.
- You want an adversarial second opinion (`code-reviewer-pro`,
  `architect-reviewer`) on something you just produced.

Do **not** use it for a one-file edit, a question you can answer directly, or
anything where the delegation overhead exceeds the work. A subagent starts with
no knowledge of this conversation; briefing one costs real tokens.

## The Chart

```
you (Hermes)
└── Command ......... agent-organizer, agent-org-chart
    ├── Engineering ....... 21  architecture, frontend/UX, languages,
    │                           review & quality, docs & DX
    ├── Data & AI .......... 8  ML & modeling, pipelines, databases
    ├── Research & Notes ... 2  notebook-librarian, vault-scribe
    ├── Infrastructure ..... 5  platform, incident response
    ├── Security ........... 1  security-auditor
    └── Product ............ 1  product-manager
```

`ROSTER.md` in this repo is the full list with one-line summaries;
`roster.json` is the same data machine-readable. Both are generated from the
installed skills, so they never describe a specialist you don't have.

Research & Notes is the one division whose specialists need more than a skill:
both declare `requires.mcp_servers` in their frontmatter and are inert without
those servers configured. Check before you delegate — a child that discovers
its tools are missing burns a full spawn to tell you so. Setup is in
`docs/notebooklm-obsidian.md`.

## How to Route

1. **Name the disciplines the task actually touches.** Not the ones it
   mentions. "Make the dashboard faster" is `performance-engineer` plus
   `database-optimizer` far more often than it is `ui-designer`.
2. **Look up the specialists.** Read `ROSTER.md`, or grep `roster.json` by tag
   when you want a keyword match rather than a category match.
3. **Load the skill before you delegate, if you are doing the work yourself.**
   `skill_view` on a single specialist is much cheaper than spawning a child,
   and for one discipline it is usually the right call.
4. **Delegate only what is genuinely parallel.** Sequential work stays in your
   own context, because a child cannot see what the previous child returned
   unless you put it in the brief yourself.

## How to Launch

Use `delegate_task`. One specialist:

```
delegate_task(
  goal="Audit lib/auth/session.ts for authentication bypass and session
        fixation. Report findings ranked by severity with file:line refs.",
  context="Next.js 15 app, Better Auth, Postgres via Prisma. Sessions are
           cookie-backed. The file is 180 lines; read it first.",
  role="leaf",
)
```

A division working in parallel — one entry per specialist:

```
delegate_task(tasks=[
  {"goal": "...", "context": "...", "role": "leaf"},
  {"goal": "...", "context": "...", "role": "leaf"},
])
```

Rules that matter:

- **`role: "leaf"` for specialists.** A leaf cannot spawn further children,
  which is what you want for a bounded piece of work. Use
  `role: "orchestrator"` only for a division lead that must fan out again, and
  only when spawn depth allows it.
- **Batches run in the background.** A consolidated result re-enters the
  conversation when the work finishes. Keep working; do not idle-poll.
- **Concurrency is capped** by `delegation.max_concurrent_children` (default
  3). Over the cap, `delegate_task` errors rather than queueing — split the
  batch yourself.
- **The child knows nothing.** Every path, error string, constraint, and
  version the specialist needs goes in `context`. This is the single biggest
  determinant of output quality.
- **Use `output_schema` when you will parse the answer.** Require only the
  fields you will actually read; a strict schema costs a correction retry.

## Briefing a Specialist

The bench skills are personas with methodology, not tools. A child does not
automatically load the specialist skill — say so in the brief:

```
goal="Load the `database-optimizer` skill, then ..."
```

Without that line you get a generic subagent, and the whole point of the bench
is lost.

## Reporting Back

Synthesize; do not relay. The user asked you, not the bench. When specialists
disagree — and `code-reviewer-pro` versus `performance-engineer` regularly will
— say so explicitly and give your own read rather than averaging them into
mush. Attribute a finding to a specialist only when the provenance changes how
much weight it deserves.

# Integration assessment

Four repos were proposed for integration. This records what each one actually
is, what was taken, and why the rest was not.

The target is [NousResearch/hermes-agent][hermes] (MIT, v0.20.0) — a Python
runtime with a documented extension surface: `$HERMES_HOME/skills/` for skills,
`$HERMES_HOME/plugins/model-providers/` for provider profiles, `optional-mcps/`
for MCP catalog entries, and `gateway/relay/` for chat-platform connectors.
Anything that plugs into one of those surfaces can be integrated without
forking. Anything that doesn't, can't.

## Integrated

### lst97/claude-code-sub-agents — MIT

37 Claude Code subagent definitions: YAML frontmatter plus a substantial
methodology body (role, expertise, capabilities, protocol, output contract).

Claude Code subagents and Hermes skills are both markdown-with-frontmatter and
both target the [agentskills.io][skills] shape, so this converts cleanly.
`tools/convert_subagents.py` does it mechanically:

| Upstream | Hermes |
| --- | --- |
| `Read` / `Write` / `Edit` | `read_file` / `write_file` / `patch` |
| `Grep` / `Glob` / `LS` | `search_files` |
| `Bash` | `terminal` |
| `WebSearch` / `WebFetch` | `web_search` / `web_extract` |
| `Task` | `delegate_task` |
| `TodoWrite` | `todo` |
| `mcp__context7__*`, `mcp__sequential-thinking__*` | no bundled equivalent — recorded in each skill's Tools section |
| `agents/development/`, `agents/quality-testing/`, `agents/specialization/` | `software-development` |
| `agents/data-ai/` | `data-science` |
| `agents/infrastructure/` | `devops` |
| `agents/business/` | `productivity` |

Body prose is preserved verbatim; only frontmatter, tool vocabulary, and the
MCP block are rewritten, plus a generated `When to Use` section (Hermes selects
skills on explicit trigger criteria, which upstream folds into `description`).

Because it's mechanical, upstream changes are a re-run, not a merge.

## Not integrated

### InsForge/InsForge — Apache-2.0

A self-hosted backend platform for agentic apps — Node/TypeScript backend,
React frontend, Postgres schemas, OpenAPI spec, Docker Compose. ~1,800 files.

This is a **deployable product, not a library**. There is no merge that makes
sense: you stand it up and talk to it. If you want Hermes to use it, the
integration is an MCP server registered with `hermes mcp` pointing at a running
InsForge instance — which is a deployment task against infrastructure that
doesn't exist yet, not a code change here. It also ships its own
`.claude-plugin/marketplace.json`, which targets Claude Code, not Hermes.

Worth revisiting once there's a reason to need a backend. Nothing in the bench
needs one today.

### vstorm-co/full-stack-ai-agent-template — MIT

A **project generator** — a cookiecutter template (`template/cookiecutter.json`,
`template/{{cookiecutter.project_slug}}/`) published to PyPI as
`fastapi-fullstack`. You run it once to scaffold a new FastAPI + Next.js app.

It generates a *different application* than Hermes. There is nothing to
integrate: importing a scaffold generator into an existing runtime's extension
pack is a category error. It would be the right tool for building a service
*around* Hermes — a web frontend, a control plane — but that's a separate repo
with a separate purpose.

### FullAgent/fulling — MIT

A Next.js 15 + Prisma + Better Auth foundation: GitHub sign-in, Postgres-backed
sessions, and one kubeconfig per user with `SelfSubjectReview` validation. ~89
files, and its README describes it as a foundation rather than a product.

Two reasons to leave it out. It overlaps nothing in Hermes — Hermes has its own
auth, its own state (`hermes_state.py`), and its own gateway. And its one
distinctive asset, the per-user Kubernetes credential boundary, **stores
kubeconfigs as plaintext in Postgres**, which its own README states plainly.
Adopting that would import a credential-handling liability in exchange for a
capability nothing here uses.

## Fable 5

No work required. Hermes already routes Anthropic natively
(`plugins/model-providers/anthropic/`, `api_mode="anthropic_messages"`) and
`claude-fable-5` is a known model throughout the runtime — 1M context in
`agent/model_metadata.py`, a longer reasoning-stream timeout in
`agent/reasoning_timeouts.py`, and a catalog entry in `hermes_cli/models.py`.

```bash
hermes model    # anthropic -> claude-fable-5
```

Writing a provider plugin for it would duplicate what ships.

## What this leaves open

The bench is personas and methodology. It does not add tools, and a specialist
is only as good as the brief it gets — see the briefing rules in
`skills/autonomous-ai-agents/agent-org-chart/SKILL.md`. Delegation is capped by
`delegation.max_concurrent_children` (default 3), so wide fan-out needs that
raised in Hermes' config or the batch split across turns.

[hermes]: https://github.com/NousResearch/hermes-agent
[skills]: https://agentskills.io

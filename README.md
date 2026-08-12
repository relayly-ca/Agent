# agent

A specialist bench for [Hermes Agent](https://github.com/NousResearch/hermes-agent):
39 specialist skills plus the org-chart routing skill that lets Hermes staff a
task from them instead of doing everything in one context.

Hermes discovers user-local skills at `$HERMES_HOME/skills/`. This repo installs
into that tree — no fork of Hermes, no patched runtime.

## Install

```bash
git clone https://github.com/relayly-ca/agent.git
cd agent
./install.sh          # symlinks into ${HERMES_HOME:-~/.hermes}/skills
hermes
```

Symlinks mean `git pull` here updates the installed bench. Use `--copy` for a
snapshot instead, `--uninstall` to remove, `--dry-run` to preview.

## Using it

Once installed, ask Hermes for work that spans disciplines:

```
> the checkout flow got slow after the last deploy — figure out why
```

Hermes loads `agent-org-chart`, reads `ROSTER.md`, and routes: probably
`performance-engineer` and `database-optimizer` in parallel via `delegate_task`,
`devops-incident-responder` if it looks deploy-shaped. You can also name a
specialist directly — "have the security auditor look at `lib/auth`".

`ROSTER.md` is the bench with one-line summaries. `roster.json` is the same data
for keyword lookup. Both are generated from `skills/`, so they can't describe a
specialist you don't have.

## Layout

```
skills/<category>/<name>/SKILL.md   the bench, in Hermes' skill format
ROSTER.md  roster.json              generated index + org chart
install.sh                          link/copy into $HERMES_HOME/skills
tools/convert_subagents.py          upstream subagents -> Hermes skills
tools/build_roster.py               skills/ -> roster
docs/hermes-ecosystem.md            catalog: agents, crews, dashboards, registries
docs/crew-blueprints.md             copy-paste bootstrap prompts for 5 crews
docs/notebooklm-obsidian.md         NotebookLM share links -> Obsidian vault, via MCP
docs/integration-assessment.md      what was integrated, what wasn't, why
```

Categories follow Hermes' own vocabulary (`software-development`,
`data-science`, `devops`, `security`, `productivity`, `autonomous-ai-agents`) so
the bench sorts alongside bundled skills rather than in a silo.

## Beyond the bench

- **[`docs/hermes-ecosystem.md`](docs/hermes-ecosystem.md)** — catalog of the
  wider Hermes ecosystem: prebuilt crews, ~13 self-hosted dashboards, skill
  registries, memory providers, deployment images, domain agents. With
  `hermes skills install` syntax so you can pull any of it down.
- **[`docs/crew-blueprints.md`](docs/crew-blueprints.md)** — copy-paste
  bootstrap prompts for five crews (general fleet, chief of staff, job hunter,
  content studio, study crew), plus how to adapt the shape.
- **[`docs/notebooklm-obsidian.md`](docs/notebooklm-obsidian.md)** — a research
  loop, via two MCP servers wired into both Hermes and Claude Code: paste a
  NotebookLM share link, ask questions grounded in the PDFs inside it, file the
  answers into an Obsidian vault with citations intact. Drives the
  `notebook-librarian` and `vault-scribe` specialists.

## Regenerating

The bench is derived from [lst97/claude-code-sub-agents][lst97], not vendored by
hand. To pull upstream changes:

```bash
git clone --depth 1 https://github.com/lst97/claude-code-sub-agents /tmp/cc-sub
python3 tools/convert_subagents.py --source /tmp/cc-sub --clean
python3 tools/build_roster.py
```

The converter rewrites frontmatter to Hermes' schema, maps the Claude Code tool
vocabulary (`Read`/`Bash`/`Task`) to Hermes' (`read_file`/`terminal`/
`delegate_task`), unfolds trigger criteria into a `When to Use` section, and
records what the MCP servers upstream assumed. Body prose is preserved verbatim.

`--clean` wipes `skills/`, including hand-written skills. `agent-org-chart`,
`notebook-librarian` and `vault-scribe` are hand-written; re-add them after a
clean regen, or drop `--clean`. `make regen` stashes and restores them for you.

## Fable 5

Nothing to build — Hermes ships Anthropic support and lists
`anthropic/claude-fable-5` in its model catalog:

```bash
hermes model      # pick anthropic, then claude-fable-5
```

Set `ANTHROPIC_API_KEY`, or use OpenRouter and pick `anthropic/claude-fable-5`
there. Hermes already knows Fable 5's 1M context window and its longer
reasoning-stream timeout.

## Attribution

Bench content is derived from [lst97/claude-code-sub-agents][lst97] (MIT,
© 2025 SIO TOU LAI). Format and orchestration target
[NousResearch/hermes-agent](https://github.com/NousResearch/hermes-agent) (MIT).
See `NOTICE`.

[lst97]: https://github.com/lst97/claude-code-sub-agents

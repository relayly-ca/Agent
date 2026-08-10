# Direction

Where this repo is, what's weak, and what to build next.

## What it is now

Three things, built in sequence:

| Layer | Contents | Origin |
| --- | --- | --- |
| **Specialist bench** | 37 skills across engineering, data, infra, security, product | Converted mechanically from `lst97/claude-code-sub-agents` |
| **Business pack** | 9 department skills + control plane | Original |
| **Spine** | `chief-of-staff`, `agent-org-chart` | Original |
| **Catalog** | Ecosystem survey, crew blueprints, connectors, surfaces | Research |

Plus tooling: a converter, a roster generator, a validator, two installers.

## What it was missing

Until now: **a single agent that owns all of it.** The repo was a library — a
pile of capabilities with no identity to draw on them. `chief-of-staff` is that
spine, and it resolves the "one main agent" question in the way Hermes actually
works:

> You do not run 47 agents. You run **one** agent with persistent memory that
> loads 47 skills and spawns ephemeral children for parallel work.

Skills are procedural memory, not processes. `delegate_task` children have no
memory, no continuity, no relationship with the operator, and cease to exist
after one task. The main agent is the only thing with continuity — which is
exactly why there should be one of it.

## Honest assessment

### The strong parts

- **The business pack.** Original, opinionated, and the control model
  (four gates, segregation of duties, licensed boundary) is the genuinely
  defensible asset. It's what a compliance function would actually sign off.
- **Reproducibility.** The bench is generated, not vendored. Upstream changes
  are a re-run. The roster can't drift from what's installed.
- **The architecture call.** `delegate_task` + `profile_routing`, both
  first-party, no third-party orchestration dependency. See `surfaces.md`.

### The weak parts

**1. The bench is converted, not authored.** All 37 skills came from Claude Code
subagents. They assume a repo, a working directory, and an IDE-shaped task.
That's a poor fit for an agent living in a Telegram thread. They also overlap
heavily — 21 sit in `software-development`, and the difference between
`react-pro`, `frontend-developer`, and `nextjs-pro` is thin enough that routing
between them is mostly arbitrary.

*Better: prune to ~15 that earn their place, rewrite those as Hermes-native
(referencing `read_file`/`terminal`/`web_search`, not a repo checkout), and drop
the rest.* Forty mediocre skills is worse than fifteen good ones, because
selection cost is real and the roster is what the router reads.

**2. The authority matrix is prose.** Everything in `company-os` is instructions
to a model, and instructions are persuadable. A sufficiently convincing message
could talk the agent past its own limits. This is the most serious weakness in
the whole repo. Gates need to live where the agent can read but not write — or
better, be enforced by simply not granting the tool.

**3. No audit log.** Specified as a convention, implemented nowhere. First thing
a regulated buyer asks for.

**4. Never run.** Everything is validated structurally — frontmatter parses,
installers link and unlink, categories are legal. **Nothing has been executed
against a live Hermes instance.** No skill has been loaded, no delegation
exercised, no gateway started. That is the single largest gap between "this
looks right" and "this works."

**5. No profiles or gateway config.** `surfaces.md` describes the topology;
nothing generates it.

## Roadmap

Ordered by what unblocks the most.

### Phase 1 — make it run

Nothing else matters until this is done.

1. Stand up Hermes on a VPS, install both packs, connect Telegram.
2. Load `chief-of-staff`. Run the setup interview. Confirm memory persists
   across sessions and surfaces.
3. Exercise one real delegation and one real gate.
4. Write down everything that broke. It will not be what's expected.

### Phase 2 — the approval gate as a button

The highest-value build remaining. Telegram inline keyboards turn a gate into
one tap; a gate needing a typed reply gets ignored by a busy operator, and an
ignored gate is a gate that gets bypassed.

Needs: a gate-request format, a Telegram adapter path rendering it as a keyboard,
the callback wired back to the waiting task, and the decision written to the
audit log with who and when.

### Phase 3 — make the gates structural

Move the authority matrix out of prose into config the agent reads but cannot
write. Better still: don't give the main profile the tools that would let it
breach a gate. A payment tool that isn't in the context can't be talked into
firing. Use `profile_routing` for this — it's the mechanism that makes
segregation of duties real rather than promised.

### Phase 4 — audit log

Append-only, outside the agent's writable path. SQLite or Postgres with
insert-only permission. Every action: timestamp, agent, action, target, amount,
inputs, policy applied, approver, outcome.

### Phase 5 — prune and rewrite the bench

Cut to the ~15 that earn selection cost. Rewrite as Hermes-native. Regenerate
the roster. Measure whether routing improves.

### Phase 6 — profiles and rooms

Matrix homeserver, one room per department, `profile_routes` mapping rooms to
isolated profiles with scoped connectors. Only after Phase 3 — the isolation is
the point, and without it rooms are just organisation.

### Phase 7 — the first vertical

Per `verticals.md`, and only with a real customer. Customs brokerage is
specified; start at demurrage watch, which needs no licensed judgement, is
immediately measurable, and proves the model before touching a regulated
decision.

## What not to build

- **More bench skills.** The problem is quality and overlap, not count.
- **A custom dashboard.** `builderz-labs/mission-control` and
  `pyrate-llama/hermes-ui` already exist. Integrate.
- **A third-party orchestration framework.** Decision made; see `surfaces.md`.
- **Vertical packs without a customer.** `verticals.md` gives the method. Applying
  it speculatively produces plausible documents nobody validated.

## The one-line version

The repo has the capabilities and now has the spine. What it lacks is **contact
with reality** — it has never been run — and **structural enforcement** of the
controls it describes. Phases 1 through 3 are the difference between a
convincing repository and a product.

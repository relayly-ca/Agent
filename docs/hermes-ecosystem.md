# Hermes Agent Ecosystem — Agents, Crews, Dashboards, Skills

A catalog of prebuilt Hermes agents, multi-agent crews, dashboards, and skill
registries, with what it costs and how to spin each one up.

Surveyed 2026-08-10. Hermes Agent is at v0.20.0; some catalogs below still
describe v0.17–v0.18, so check compatibility before installing.

**Nothing here is audited.** The large community lists say so themselves. A
skill is arbitrary instructions plus, often, scripts your agent will run. Pin to
commit SHAs for anything touching credentials, money, or prod, and read
`SKILL.md` before installing.

---

## Spin-up basics

Skills live in `~/.hermes/skills/` (`$HERMES_HOME/skills/`). That is the single
source of truth — this repo's `install.sh` targets the same tree.

```bash
hermes skills browse                   # everything on the hub
hermes skills search kubernetes        # find by keyword
hermes skills inspect openai/skills/k8s   # read before you install
hermes skills list                     # what you already have

hermes skills install official/security/1password        # bundled optional
hermes skills install openai/skills/k8s                  # GitHub repo
hermes skills install skills-sh/vercel-labs/json-render/json-render-react
hermes skills install well-known:https://mintlify.com/docs/.well-known/skills/mintlify
hermes skills install https://example.com/SKILL.md --name my-skill

hermes skills uninstall k8s
hermes skills check && hermes skills update    # upstream drift
```

Group skills you use together so a crew loads in one shot:

```bash
hermes bundles create backend-dev \
  --skill github-code-review \
  --skill test-driven-development
hermes bundles list | show backend-dev | delete backend-dev
```

Point Hermes at extra trees (this repo, a team share) in `~/.hermes/config.yaml`:

```yaml
skills:
  external_dirs:
    - ~/.agents/skills
    - /home/shared/team-skills
```

Model selection is `hermes model` — `anthropic/claude-fable-5` is in the catalog
already.

---

## Komputer Mechanic — prebuilt crews

<https://komputermechanic.com/tutorials/> — tutorial site publishing
copy-paste prompt sets for Telegram/Discord agent crews on a VPS. Every crew
follows the same shape: one orchestrator plus specialists, each bound to a
channel, with an HTML dashboard reading a SQLite/log backend.

**Access model, consistently across the site:**

| Tier | Price | What you get |
| --- | --- | --- |
| Free (no signup) | $0 | First ~3 prompts + video overview |
| Free (email confirm) | $0 | Full prompt set on *some* tutorials (job-hunting, OpenClaw AgentOS) |
| Bundle | $15 one-time | All prompts (`.md`) + dashboard template (`.html`) |
| All-Access | $10/mo ($20 upfront for 2 months) | 90+ tutorials, all templates, auto-installers, community |

The free prompts are consistently the same three: **identity** (name the
orchestrator, give it owner context), **interview** (agent asks you follow-up
questions one at a time), **operating rules** (show plans before acting, never
publish without approval). That trio is the reusable pattern — see
`crew-blueprints.md` in this repo, which implements it without the paywall.

### The crews

| Crew | Agents | Roles | Prompts | Notes |
| --- | --- | --- | --- | --- |
| [Hermes Mission Control](https://komputermechanic.com/tutorials/hermes-mission-control) | 5 | Orchestrator, Scout (research), Scribe (writing), Reach (marketing), Dev (engineering) | 37 | Telegram + read-only web dashboard, `server.py`, `board.db`, Hermes cron, optional Tailscale |
| [Hermes Dashboard (Premium)](https://komputermechanic.com/tutorials/hermes-dashboard) | 4 + orchestrator | Same roster, Discord-bound | 31 | 5 screens: Overview, Agents, Kanban, cron Schedule, Content Library. Glassmorphism |
| [Hermes Personal Assistant](https://komputermechanic.com/tutorials/hermes-personal-assistant) | ARIA + 5 | COMMS (email), OPS (calendar/tasks), SCOUT, FINANCE, GROWTH | 28 | Gmail/Calendar/Tasks/Drive via Google OAuth; OpenRouter for models |
| [AI Student Companion](https://komputermechanic.com/tutorials/hermes-student-companion) | 6 | Bill (coordinator), Vault (file librarian), Scholar (notes), Quizmaster, Planner, Dev | 29–31 | 9-page dashboard: upload pipeline, PDF reader w/ annotations, quiz/flashcards, Kanban + Pomodoro |
| [Cadence content studio](https://komputermechanic.com/tutorials/content-creation-machine) | 5 | Orchestrator, Atlas (research), Vera (carousel copy), Kite (design/render), Orin (publishing/analytics) | 45 | Telegram topics, Buffer API scheduling, renders 1080×1350 |
| [Forge job-hunting](https://komputermechanic.com/tutorials/ai-job-hunting-agent) | 4 | Forge (coordinator), Scout (search/score 0–100), Job Reader (JD→JSON), CV Adapter | 30 (free w/ email) | Adzuna + Remotive, SQLite, LibreOffice/Poppler export. Only spends tokens on "promote" |
| [OpenClaw AgentOS](https://komputermechanic.com/tutorials/openclaw-agentos) | 6 | Orchestrator, Bill (Discord ops lead), Scout, Scribe, Reach, Dev | 43 (free w/ email) | 8 screens incl. "The Office" animated agent view, token usage, swarm pipelines |
| [OpenClaw Dashboard (Premium)](https://komputermechanic.com/tutorials/openclaw-dashboard) | 5 | SaaS-style command center | — | Kanban + monitoring |

Two are worth the email signup alone: **Forge** (30 prompts free) and
**OpenClaw AgentOS** (43 prompts free).

### Supporting tutorials (not crews)

| Topic | URL |
| --- | --- |
| Smart memory / context-window cost control | `/tutorials/openclaw-memory` |
| GitHub access for the agent | `/tutorials/openclaw-github` |
| Notion output routing | `/tutorials/openclaw-notion` |
| Image generation (fal.ai / OpenAI) | `/tutorials/openclaw-image-generation` |
| Use ChatGPT Plus/Pro without API costs | `/tutorials/chatgpt-openclaw-no-api` |
| VPS hardening (Fail2Ban + UFW) | `/tutorials/openclaw-vps-security` |
| Full stack under $30/mo | `/tutorials/openclaw-affordable-setup` |
| Contabo VPS setup | `/tutorials/contabo-vps` |

> OpenClaw is a different agent runtime that the site covers alongside Hermes.
> The crew *architecture* ports directly; the CLI does not.
> [`0xNyk/openclaw-to-hermes`](https://github.com/0xNyk/openclaw-to-hermes)
> migrates between them.

---

## Dashboards & workspaces

The most useful category if you want a "mission control" without paying for a
template. All open source and self-hosted.

| Project | What it is |
| --- | --- |
| [builderz-labs/mission-control](https://github.com/builderz-labs/mission-control) | Best-known fleet dashboard (~3.7k★). Dispatch tasks, inspect runs, review failures, track spend, coordinate runtimes. SQLite-backed |
| [outsourc-e/hermes-workspace](https://github.com/outsourc-e/hermes-workspace) | Most complete GUI (~500★): chat, terminal, memory browser, skills manager |
| [JPeetz/Hermes-Studio](https://github.com/JPeetz/Hermes-Studio) | Orchestrate crews, approve actions, memory as a visual knowledge graph, skill management, scheduling |
| [xaspx/hermes-control-interface](https://github.com/xaspx/hermes-control-interface) | Browser terminal, file explorer, sessions, cron, metrics, MCP servers, swarm pipelines — behind one password gate |
| [sharbelxyz/hermes-agent-mission-control](https://github.com/sharbelxyz/hermes-agent-mission-control) | "Hermy HQ" — pairs with your local Hermes over a **Postgres message bus**; send it to your agent and it onboards you step by step |
| [pyrate-llama/hermes-ui](https://github.com/pyrate-llama/hermes-ui) | Single-file glassmorphic UI, SSE streaming, PDF export. Closest free analogue to the paid templates |
| [EKKOLearnAI Hermes Studio](https://github.com/EKKOLearnAI) | Vue 3 + TypeScript, 8-channel config |
| [dodo-reach/hermes-desktop](https://github.com/dodo-reach/hermes-desktop) | Native macOS workspace over SSH |
| [sanchomuzax/hermes-webui](https://github.com/sanchomuzax/hermes-webui) | Lightweight process monitor |
| [Tranquil-Flow/hermes-neurovision](https://github.com/Tranquil-Flow/hermes-neurovision) | Terminal neurovisualizer, 42 themes |
| [Agent-Analytics/agent-analytics-hermes-plugin](https://github.com/Agent-Analytics) | Multi-project analytics dashboard |
| [8bit64k/cronalytics](https://github.com/8bit64k) | Cron cost + usage analytics |
| [solomon2773/Nora](https://github.com/solomon2773) | Self-hosted control plane for Docker/K8s agent fleets |

**Start with** `hermes-ui` (single file, instant) or `mission-control` (most
mature). `hermes-workspace` if you want one thing that does everything.

---

## Multi-agent crews & swarms

| Project | What it is |
| --- | --- |
| [witt3rd/oh-my-hermes](https://github.com/witt3rd/oh-my-hermes) | Orchestration skills: research, interview, planning. Closest open equivalent to the paid crews |
| [1ilkhamov/opencode-hermes-multiagent](https://github.com/1ilkhamov) | 17 specialized agents with structured inter-agent communication |
| [Ridwannurudeen/hermes-council](https://github.com/Ridwannurudeen) | Adversarial multi-perspective debate MCP — deliberately disagreeing advisors |
| [Rainhoole/hermes-agent-acp-skill](https://github.com/Rainhoole) | Routes subtasks to the best-suited agent |
| [lingjiuu/hermes-dynamic-workflows](https://github.com/lingjiuu) | Claude Code-style workflows orchestrating subagents |
| [Abruptive/Ankh.md](https://github.com/Abruptive) | TAW Agent × Hermes swarm framework |
| [Ikalus1988/MisakaNet](https://github.com/Ikalus1988) | Git-based distributed swarm memory via GitHub Issues |
| [marlandoj/zouroboros-swarm-executors](https://github.com/marlandoj) | Claude Code ↔ Hermes task handoff |
| [runtimenoteslabs/gladiator](https://github.com/runtimenoteslabs) | Two autonomous companies compete for GitHub stars |
| [NousResearch/hermes-agent-self-evolution](https://github.com/NousResearch/hermes-agent-self-evolution) | Official — evolve skills/prompts/code with DSPy + GEPA |
| [NousResearch/autonovel](https://github.com/NousResearch/autonovel) | Official — autonomous 100k+ word manuscript pipeline |

---

## Skill catalogs & registries

| Source | Scale |
| --- | --- |
| [0xNyk/awesome-hermes-agent](https://github.com/0xNyk/awesome-hermes-agent) | The main directory — skills, plugins, memory, tools, surfaces, guides |
| [ZeroPointRepo/awesome-hermes-skills](https://github.com/ZeroPointRepo/awesome-hermes-skills) | 258 indexed: 72 built-in + 101 optional bundled + 85 community |
| [agentskills.io](https://agentskills.io) | The open standard — portable across Hermes, Claude Code, Cursor, Codex |
| Official Skills Hub | 600+ skills, via `hermes skills browse` |
| [skilldock.io](https://skilldock.io) | Cross-platform registry (OpenClaw, Claude Code, Hermes) |
| [hermeshub.run](https://hermeshub.run) | Community browser + installer |
| [hermesatlas.com](https://hermesatlas.com) | Project index with per-project pages |
| [mudrii/hermes-agent-docs](https://github.com/mudrii/hermes-agent-docs) | Community docs |
| [martymcenroe/HermesWiki](https://github.com/martymcenroe) | Deployment patterns wiki |
| [JimmyHuang2002/hermes-always-on](https://github.com/JimmyHuang2002) | Vendor-neutral 24/7 hosting guide |

### Standouts worth installing

**Dev workflow**
- [mattpocock/skills](https://github.com/mattpocock) — 15 battle-tested: `grill-me` (interview before coding), `tdd`, `improve-codebase-architecture`, `caveman` (~75% token cut)
- [ogallotti/rtk-hermes](https://github.com/ogallotti) — 60–90% token reduction by compressing shell output
- [AMAP-ML/SkillClaw](https://github.com/AMAP-ML) — auto-evolves and dedupes your skill library (~705★)
- [Romanescu11/hermes-skill-factory](https://github.com/Romanescu11) — turn workflows into reusable skills
- [tlehman/litprog-skill](https://github.com/tlehman) — literate programming

**Cost & observability**
- [luoyuctl/agenttrace](https://github.com/luoyuctl) — post-run audits, cost/token spike detection
- [Socialpranker/agentburn](https://github.com/Socialpranker) — per-source spend profiler
- [fkiene/llmtrim](https://github.com/fkiene) — local proxy trimming schemas/history pre-request
- [stephenschoettler/hermes-lcm](https://github.com/stephenschoettler) — lossless context management for long runs

**Ops & SRE**
- [Lethe044/hermes-incident-commander](https://github.com/Lethe044) — production incident detection
- [JackTheGit/hermes-ai-infrastructure-monitoring-toolkit](https://github.com/JackTheGit) — monitoring + cost forecasting
- [willingning-coder/eagle-eye](https://github.com/willingning-coder) — 5-layer skill routing engine

**Security**
- [mukul975/Anthropic-Cybersecurity-Skills](https://github.com/mukul975) — 753+ skills mapped to MITRE ATT&CK (~4k★)
- [nativ3ai/hermes-agent-camel](https://github.com/nativ3ai) — CaMeL trust boundaries for safety-critical use
- [resemble-ai/detect-skill](https://github.com/resemble-ai) — deepfake detection across audio/image/video/text
- [agentrhq/authsome](https://github.com/agentrhq) — local OAuth2/credential broker, 45 providers

**Web, media, comms**
- [therohitdas/youtube-skills](https://github.com/therohitdas) — transcripts/search/playlists. Use this on a VPS; the built-in `youtube-content` gets IP-blocked
- [robbyczgw-cla/hermes-web-search-plus](https://github.com/robbyczgw-cla) — routes Serper/Tavily/Exa
- [jo-inc/camofox-browser](https://github.com/jo-inc) — stealth headless browser
- [unmodeled-tyler/vessel-browser](https://github.com/unmodeled-tyler) — AI-native browser with MCP control
- [black-forest-labs/skills](https://github.com/black-forest-labs) — official FLUX image gen
- [Andrew-Girgis/microsoft-workspace-skill](https://github.com/Andrew-Girgis) — Outlook/M365 via Graph
- [drakulavich/kesha-voice-kit](https://github.com/drakulavich) — local STT/TTS, 25 languages, no API keys

---

## Memory providers

Swap Hermes' persistence layer. Highest-leverage single upgrade for a long-lived
agent.

| Project | Angle |
| --- | --- |
| [plastic-labs/honcho](https://github.com/plastic-labs/honcho) | Stateful memory + user modeling. Integrates with Hermes natively |
| [elkimek/honcho-self-hosted](https://github.com/elkimek) | Self-hosted Honcho backend |
| [Vectorize/hindsight](https://github.com/Vectorize) | Semantic + graph + temporal retrieval; retain/recall/reflect |
| [mem0ai/mem0](https://github.com/mem0ai) | Universal multi-level memory layer |
| [supermemoryai/supermemory](https://github.com/supermemoryai) | Cloud or self-hosted |
| [AxDSan/Mnemosyne](https://github.com/AxDSan) | Sub-ms SQLite + vector hybrid |
| [plur-ai/plur](https://github.com/plur-ai) | Shared memory across agents, open engram format |
| [codenamekt/hexus](https://github.com/codenamekt) | Postgres + local BERT embeddings |
| [yoloshii/ClawMem](https://github.com/yoloshii) | On-device, no external API |
| [greyhaven-ai/autocontext](https://github.com/greyhaven-ai) | Recursive self-improving context curation |
| [yantrikos/yantrikdb-hermes-plugin](https://github.com/yantrikos) | Embedded, with conflict detection |
| [mlinquan/hermes-snow-search](https://github.com/mlinquan) | Cross-session full-text search, CJK/English |

---

## Deployment

| Project | Angle |
| --- | --- |
| [xmbshwll/hermes-agent-docker](https://github.com/xmbshwll) | Minimal Docker sandbox |
| [Crustocean/hermes-agent-template](https://github.com/Crustocean) | Production image for cloud |
| [JackTheGit/hermes-autonomous-server](https://github.com/JackTheGit) | Headless + systemd |
| [0xrsydn/nix-hermes-agent](https://github.com/0xrsydn) | Nix package + NixOS module |
| [42-evey/evey-setup](https://github.com/42-evey) | One-command setup with 29 plugins |
| [metantonio/hermes-wsl-ubuntu](https://github.com/metantonio) | WSL2 Ubuntu |
| [mlinquan/hermes-bus](https://github.com/mlinquan) | Unix-socket message bus with heartbeat |
| [mlinquan/hermes-notify](https://github.com/mlinquan) | Notification router with tmux support |

---

## Domain agents

Prebuilt single-purpose agents worth cloning as reference architectures.

| Project | Does |
| --- | --- |
| [Christabel337/job-scout-agent](https://github.com/Christabel337) | Autonomous job hunting + application tracking — free analogue to Forge |
| [Lethe044/hermes-legal](https://github.com/Lethe044) | Contract risk analysis (EN/TR) |
| [dlkakbs/hermes-startup-architect](https://github.com/dlkakbs) | Investor-ready kits from an idea |
| [hxsteric/mercury](https://github.com/hxsteric) | Multi-chain cash-flow forensics |
| [Longbridge/longbridge](https://github.com/Longbridge) | Live US/HK/A-share market data |
| [bryercowan/hermes-embodied](https://github.com/bryercowan) | Self-improving robotics via VLA fine-tuning |
| [bigph00t/hermescraft](https://github.com/bigph00t) | Minecraft companion with persistent memory |
| [teknium1/hermes-miniverse](https://github.com/teknium1) | Pixel-world bridge (Nous co-founder) |
| [rodmarkun/anihermes](https://github.com/rodmarkun) | Local anime server, NL interface |
| [Snehal707/Hermes-mars-rover](https://github.com/Snehal707) | Mars rover sim, ROS2 + Gazebo |
| [setasoma/mycodo-hermes-skill](https://github.com/setasoma) | Phase-aware IoT mushroom cultivation |
| [bbolinger/snapmaker-u1-toolkit](https://github.com/bbolinger) | Headless 3D print slicing over Moonraker/Klipper |
| [Agents365-ai/drawio-skill](https://github.com/Agents365-ai) | NL → draw.io diagrams, exports PNG/SVG/PDF |
| [nexu-io/open-design](https://github.com/nexu-io) | 31 composable design skills over 129 design systems |
| [plasma-ai/plasma-wiki](https://github.com/plasma-ai) | Hierarchical Markdown KBs with Git tracking |

---

## Non-English

| Project | Language |
| --- | --- |
| [Moshe-ship/hurmoz](https://github.com/Moshe-ship) | 63 Arabic skills |
| [Moshe-ship/wasl](https://github.com/Moshe-ship) | Arabic MCP server, 30 tools |
| [winterliu6/hermes-skills](https://github.com/winterliu6) | Chinese: content studios, security newsletters, IT ops |
| [fresh-claw/xiaoma-hermes-zh-cn](https://github.com/fresh-claw) | Chinese localization + UI patches |

---

## Recommended stack

If you want the paid-tutorial experience for free:

1. **Runtime** — Hermes + `hermes model` → `anthropic/claude-fable-5`
2. **Dashboard** — [`pyrate-llama/hermes-ui`](https://github.com/pyrate-llama/hermes-ui) to start, [`builderz-labs/mission-control`](https://github.com/builderz-labs/mission-control) when you outgrow it
3. **Crew** — this repo's `agent-org-chart` + `docs/crew-blueprints.md`, or [`witt3rd/oh-my-hermes`](https://github.com/witt3rd/oh-my-hermes)
4. **Memory** — [`honcho`](https://github.com/plastic-labs/honcho) (native) or [`hindsight`](https://github.com/Vectorize)
5. **Cost control** — [`rtk-hermes`](https://github.com/ogallotti) + [`agenttrace`](https://github.com/luoyuctl)
6. **Deploy** — [`hermes-agent-docker`](https://github.com/xmbshwll) or Contabo VPS + Fail2Ban/UFW

Total: the VPS.

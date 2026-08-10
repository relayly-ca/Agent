# Surfaces & Multi-Agent Architecture

How the operator talks to the agent, and how one agent controls everything.
Verified against Hermes v0.20.0 source.

## The architecture decision

Hermes offers two first-party multi-agent mechanisms. They solve different
problems, and the right answer is **both** — not one of the community
frameworks, which mostly reimplement one of these less well.

### `delegate_task` — ephemeral work fan-out

Built into the runtime. Spawns subagents with isolated contexts that run one
bounded task and disappear.

```
delegation:
  max_concurrent_children: 3   # default; over this it errors, it does not queue
  max_spawn_depth: 1           # 1 = flat, 2 = orchestrator→leaf, 3+ = deeper
```

Use for: parallel independent work, or a task big enough to deserve a clean
context. Children inherit **nothing** — brief them completely and name the
skill to load.

Not for: anything needing continuity. A child has no memory and no relationship
with the operator.

### `profile_routing` — durable identity separation

One gateway process serves multiple isolated profiles, selected by where the
message arrived: platform, server, channel, thread. **Each profile keeps its own
`MEMORY.md`, `USER.md`, `SOUL.md`, sessions, and tools.**

```yaml
profile_routes:
  - name: finance-room
    platform: matrix
    chat_id: "!finance:your.server"
    profile: finance

  - name: eng-room
    platform: matrix
    chat_id: "!engineering:your.server"
    profile: engineering

  - name: telegram-dm
    platform: telegram
    chat_id: "123456789"
    profile: main
```

Routing is platform-generic — it works identically on Telegram, Matrix, Discord,
Slack, and every adapter.

**This is a security control, not just organisation.** A finance profile can
hold the ledger connector while the marketing profile simply does not have it in
context. That is real isolation, and it's the mechanism that makes the
segregation-of-duties model in `business-in-a-box/` structural rather than a
promise the model makes to itself.

### Why not the community frameworks

Surveyed: `oh-my-hermes`, `hermes-council`, `opencode-hermes-multiagent`,
`hermes-agent-acp-skill`, `hermes-dynamic-workflows`, `Ankh.md`, `MisakaNet`.

They're mostly one of: a wrapper around `delegate_task`, a persona bundle, or a
distributed-memory experiment. None replaces the two mechanisms above, all add
a dependency, and none is maintained by the people who maintain the runtime.

Two are worth stealing *ideas* from rather than installing: `hermes-council`'s
adversarial multi-perspective pattern is genuinely useful for high-stakes
decisions (and is reproducible with three `delegate_task` calls given opposing
briefs), and `oh-my-hermes`'s interview-before-work discipline, which is already
baked into `chief-of-staff` and the crew blueprints.

**Decision: built-in `delegate_task` + `profile_routing`. No third-party
orchestration dependency.**

## The recommended topology

```
                    ┌──────────────────┐
   Telegram DM ────▶│  profile: main   │  chief-of-staff
   (voice + text)   │  full bench      │  full memory of you
                    └────────┬─────────┘
                             │ delegate_task (ephemeral, ≤3)
                             ▼
                    ┌──────────────────┐
                    │ leaf subagents   │  die after the task
                    └──────────────────┘

   Matrix #finance ─▶ profile: finance     cfo-office + ledger connector only
   Matrix #eng ─────▶ profile: engineering bench + repo access only
   Matrix #ops ─────▶ profile: ops         business-administration only
```

One main agent you talk to. Room-scoped profiles where isolation earns its
keep. Ephemeral children for parallel work.

Start with **just the main profile.** Add room profiles when you have a concrete
reason — a credential that shouldn't be in the main context, or a department
whose memory shouldn't mix with yours. Premature profile splitting fragments the
one thing that makes the system good: a single agent that knows everything about
your situation.

## Surface comparison

All 20+ adapters live under `plugins/platforms/`. The ones that matter here:

| Surface | Voice | Rooms/threads | Approvals | Self-host | Verdict |
| --- | --- | --- | --- | --- | --- |
| **Telegram** | **Best** — ogg/opus voice notes both ways, transcription | Topics in groups | **Inline keyboards** | No | Primary operator channel |
| **Matrix** | Media upload, no native voice-note UX | **Rooms + threads, E2EE** | Text only | **Yes** | Department rooms, sensitive work |
| Discord | Voice via plugin | Servers + channels + threads | Buttons | No | Good if you already live there |
| Slack | Limited | Channels + threads | Blocks/buttons | No | Only if it's the work tool |
| Signal | Voice notes | Groups | Text | Partly | Highest privacy, weakest structure |
| Email / SMS / ntfy | No | No | No | Varies | Notification only |
| CLI / TUI | **Push-to-talk voice mode** | n/a | n/a | Yes | Deep work |

Full list: Telegram, Discord, Slack, WhatsApp, iMessage (Photon), Signal, Email,
SMS, Matrix, Mattermost, Teams, LINE, SimpleX, ntfy, Google Chat, Home
Assistant, DingTalk, Feishu, WeCom, Weixin, IRC, Viber, A2A, API server,
webhooks.

## Recommendation: Telegram + Matrix

**Telegram for you.** It has the best voice path by a wide margin — the adapter
handles ogg/opus voice notes in both directions with transcription, and
streaming edits let long work show progress instead of going silent. Critically,
**inline keyboards turn an approval gate into one tap**, which is what makes the
`company-os` gate model survive contact with a busy operator. A gate that needs
a typed reply gets ignored; a gate with an Approve button gets answered.

**Matrix for rooms.** Real rooms with threads, E2EE, per-room allowlists, and a
homeserver you own. Pair it with `profile_routes` and each room becomes an
isolated agent with its own memory and its own connectors. That is the piece
Telegram can't do — Telegram topics share a chat, Matrix rooms are genuinely
separate identities.

You are not choosing. Run one gateway process serving both.

## Setup

### Telegram

```bash
# token from @BotFather
hermes config set gateway.platforms.telegram.enabled true
# TELEGRAM_BOT_TOKEN, and lock it down:
# TELEGRAM_ALLOWED_USERS=<your numeric id>
```

Never set `TELEGRAM_ALLOW_ALL_USERS` outside a throwaway dev bot. An open bot
with your connectors attached is an open door to your ledger.

### Matrix

```bash
hermes config set gateway.platforms.matrix.enabled true
# MATRIX_HOMESERVER=https://your.server
# MATRIX_ACCESS_TOKEN=...        (or MATRIX_PASSWORD)
# MATRIX_ALLOWED_USERS=@you:your.server
```

The adapter uses mautrix with optional E2EE, and supports threads,
HTML/markdown, native media upload, mention gating, free-response rooms, and
per-room allowlists. Self-host the homeserver (Synapse or Conduit) if the point
is owning the data.

### Voice

Two independent paths:

**Inbound** — Telegram voice notes arrive as ogg/opus and go through
`tools/transcription_tools.py`. Nothing to configure beyond a transcription
backend.

**Outbound** — `tools/tts_streaming.py` chunks the response by sentence and
streams audio as it generates, so a reply starts speaking after the first clause
instead of after full synthesis. Adapters opt in via `write_streaming_tts`.

**Local, no API keys:** `drakulavich/kesha-voice-kit` does STT and TTS locally
in 25 languages. Worth it if voice volume is high or the content is sensitive —
otherwise you're shipping every spoken word to a provider.

**CLI voice mode** — `tools/voice_mode.py` gives push-to-talk in the terminal
(needs `sounddevice` + `numpy`; imports lazily so headless servers don't break).

Keep spoken replies to two or three sentences. Offer detail in text.

## Where this repo is thin

Honest gaps between here and the topology above:

1. **No profile definitions.** `profile_routes` needs actual profiles with their
   own `SOUL.md`. Nothing here generates them.
2. **Approval gates aren't wired to inline keyboards.** `company-os` describes
   gates in prose; nothing renders one as a Telegram button. This is the
   highest-value build remaining — it's what makes the gate model usable.
3. **No gateway config template.** Setup is prose here, not a file you copy.
4. **Bench skills assume a repo.** Most of the 37 expect a working directory,
   which is a poor fit for a chat surface. `chief-of-staff` handles the framing
   but the skills themselves are unchanged from their Claude Code origins.

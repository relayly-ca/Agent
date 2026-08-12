# NotebookLM → Obsidian

Two MCP servers, wired into both Hermes and Claude Code, that give the bench a
research loop: paste a NotebookLM **share link**, ask questions grounded in the
PDFs inside it, and land the answers as linked Markdown notes in an **Obsidian
vault**.

```
NotebookLM notebook            your agent                  Obsidian vault
(PDFs, docs, URLs)                                         (~/Documents/Vault)

  share link  ──add_notebook──▶ library
                                  │
                                  ├─ ask_question ──▶ answer + citations
                                  │                        │
                                  └────────────────────────┴──write_note──▶ 03-Sources/*.md
```

Neither server is official. Read [Caveats](#caveats) before you point this at
anything that matters.

---

## The two servers

| | Server | What it is |
|---|---|---|
| Notebooks | [`PleasePrompto/notebooklm-mcp`](https://github.com/PleasePrompto/notebooklm-mcp) | Drives NotebookLM through a real Chrome profile. Keeps a **local library** of notebooks keyed by share URL, so `add_notebook` once and reference it by name forever. |
| Vault | [`bitbonsai/mcpvault`](https://github.com/bitbonsai/mcpvault) | Reads and writes a vault **directory** directly. No Obsidian running, no Local REST API plugin, no sync. 18 tools, frontmatter-safe. |

Both are stdio servers launched with `npx`, which is why the same two lines drop
into Hermes and Claude Code unchanged.

Why these two over the alternatives: the share-link library is the whole point
of the first — most NotebookLM bridges make you re-find the notebook every
session. And the second treats the vault as files rather than as a running app,
which is the only version that works on a headless box or in a cron job.

---

## Install

```bash
# One-time Google login. Opens a visible Chrome; cookies persist afterwards.
npx notebooklm-mcp@latest        # then call setup_auth from your client
                                 # headless box: xvfb-run -a npx notebooklm-mcp@latest

# Nothing to install for the vault — npx fetches it on first launch.
```

Requirements: Node 18+ for both, plus Chrome (stable) for the notebook server.
WSL1 can't launch Chromium; use WSL2.

The Chrome profile lands in `~/.local/share/notebooklm-mcp/chrome_profile/`
(Linux), `~/Library/Application Support/notebooklm-mcp/chrome_profile/` (macOS),
or `%APPDATA%\notebooklm-mcp\chrome_profile\` (Windows). Every later run reuses
it and goes fully headless.

---

## Wire it to Hermes

In `$HERMES_HOME/config.yaml` (default `~/.hermes/config.yaml`):

```yaml
mcp_servers:
  notebooklm:
    command: "npx"
    args: ["notebooklm-mcp@latest"]
    env:
      NOTEBOOKLM_PROFILE: "standard"      # trims the tool list, see below
    timeout: 180

  obsidian:
    command: "npx"
    args: ["@bitbonsai/mcpvault@latest", "/home/you/Documents/Vault"]
```

The Profile Builder dashboard writes the same `mcp_servers` block if you'd
rather click than edit YAML.

**Use the `standard` tool profile.** `full` registers ~20 notebook tools, and
every one of them costs context on every turn — for the loop in this doc you
need `ask_question`, `add_notebook`, `select_notebook`, `list_notebooks`,
`search_notebooks`, and `get_health`, which is exactly `standard`. Set it
persistently instead of per-process with `npx notebooklm-mcp config set profile
standard`.

## Wire it to Claude Code

```bash
claude mcp add notebooklm -- npx notebooklm-mcp@latest
claude mcp add obsidian --scope user -- npx @bitbonsai/mcpvault@latest ~/Documents/Vault
```

Claude Desktop takes the same two entries under `mcpServers` in
`claude_desktop_config.json`. Desktop does not inherit your shell `PATH`, so use
an absolute path to `npx` there.

### One server, both clients

Running two stdio copies means two Chrome profiles fighting over the same
cookies. If Hermes and Claude Code are both live on the same machine, run the
notebook server once over HTTP instead:

```bash
npx notebooklm-mcp@latest --transport http --port 3000
```

```yaml
# Hermes
mcp_servers:
  notebooklm:
    url: "http://127.0.0.1:3000/mcp"
```

Leave the vault server as stdio in both — it's stateless and file-locked, so
concurrent copies are fine.

---

## The share-link flow

Everything hangs off the URL in your browser's address bar when the notebook is
open — `https://notebooklm.google.com/notebook/<id>`. Share it to "anyone with
the link" if the agent's Google account isn't the notebook's owner.

```
> add this notebook: https://notebooklm.google.com/notebook/abc123
  — it's the Q3 compliance PDFs

  add_notebook(url=..., name="Q3 Compliance",
               topics=["compliance","audit"], tags=["q3","legal"])
  → confirms, writes to the local library
```

`add_notebook` requires explicit confirmation before it writes, so the agent
will come back to you once. After that:

```
> what does the Q3 pack say about retention periods?

  select_notebook(id="q3-compliance")
  ask_question(question="...", source_format="footnotes")
  → answer + Sources: [1] Retention Policy v4, p.12 — "records shall be…"
```

The metadata you pass to `add_notebook` is what makes `search_notebooks` useful
later — with ten notebooks in the library, `topics` and `tags` are how the agent
picks the right one without asking you.

### Citations

`ask_question` takes `source_format`:

| Mode | Result |
|---|---|
| `none` (default) | bare answer |
| `inline` | `[1]` markers swapped for `(source — excerpt)` |
| `footnotes` | answer untouched, numbered `Sources` section appended |
| `json` | structured `sources[]` of `{index, title, excerpt, url?}` |

**Use `footnotes` when the answer is headed for the vault and `json` when you're
post-processing it.** A note without citations is a note you can't trust in six
months — you won't remember which PDF it came from, and NotebookLM answers are
paraphrase, not extraction.

---

## The vault side

Point the server at the vault root — the directory containing `.obsidian/`.

```bash
npx @bitbonsai/mcpvault@latest ~/Documents/Vault
npx @bitbonsai/mcpvault@latest ~/Documents/Vault --read-only   # reading only
```

Tools worth knowing: `write_note`, `patch_note` (surgical edits, no full
rewrite), `read_note_lines` and `get_note_outline` (read part of a long note
without paying for all of it), `update_frontmatter`, `manage_tags`,
`search_notes`, `move_note`, `get_vault_stats`.

Safety, as shipped:

- `delete_note` needs `path` and `confirmPath` to match exactly, plus a
  `trashMode` — `local` (`.trash/` in the vault), `system` (OS trash), or `none`
  (permanent). **Prefer `local`.**
- `.obsidian`, `.git`, `node_modules` and system files are excluded. Note tools
  only touch `.md`, `.markdown`, `.txt`, `.base`, `.canvas`.
- Path traversal, absolute paths and symlink escapes are blocked.
- Frontmatter is parsed and re-emitted rather than string-patched, so YAML
  doesn't get mangled.

**Take a snapshot before the first write-enabled run.** If the vault isn't
already a git repo, `git init && git add -A && git commit` costs nothing and
turns any bad batch into a one-line revert. Nothing here has an undo.

---

## The pipeline

A shape that survives contact with a real vault:

```
Vault/
├── 00-Inbox/          # agent drops here first, you file later
├── 03-Sources/        # one note per PDF/source
│   └── Retention Policy v4.md
└── 04-Notebooks/      # one note per NotebookLM notebook — the index
    └── Q3 Compliance.md
```

Source note:

```markdown
---
title: Retention Policy v4
notebook: Q3 Compliance
notebook_url: https://notebooklm.google.com/notebook/abc123
source_type: pdf
captured: 2026-08-12
tags: [compliance, retention]
---

# Retention Policy v4

## Retention periods
Financial records are held seven years from close of fiscal year [1].

## Sources
[1] Retention Policy v4, p.12 — "records shall be retained for a period of
seven years following…"
```

Two rules that keep this from rotting:

1. **Every claim carries its citation.** `source_format: footnotes` into the
   note body, verbatim. The excerpt is the receipt.
2. **Write once per source, patch thereafter.** Ask a follow-up about a PDF you
   already have a note for and the answer belongs in that note via `patch_note`,
   not in a second note. `search_notes` on the title before writing is how you
   check.

The `notebook-librarian` and `vault-scribe` skills on this bench encode both,
plus the routing between them. `hermes` will load them on its own once
installed; naming them works too — "have the vault scribe file this".

---

## Caveats

**Unofficial.** There is no public consumer NotebookLM API. `notebooklm-mcp`
drives the web UI through Chrome automation, so a Google front-end change can
break it with no notice. The official path is the Gemini Notebook **Enterprise**
API — a GCP project plus a Gemini Enterprise or Education Premium license, admin
provisioned. If you have that, use it instead; it's the only version with a
stability guarantee.

**Quotas.** Free-tier NotebookLM accounts are limited on daily queries. A loop
that asks per-page across a 200-page PDF will hit the wall. Ask fewer, larger
questions.

**Scope.** The agent sees exactly the notebooks its authenticated Google account
can open. Multiple accounts need multiple profiles: `--account work`,
`--account personal`, each with its own `setup_auth`.

**Not extraction.** NotebookLM answers are Gemini paraphrasing the sources. For
anything legal, medical, or financial, the citation excerpt is evidence — the
surrounding prose is not. Keep the excerpt.

**Credentials on disk.** Google session cookies sit in the Chrome profile
directory, unencrypted, isolated only by filesystem permissions. Treat that path
like a password file, and don't put it on a shared box.

**Write access.** The vault server can delete notes. `--read-only` exists for a
reason; start there, and only enable writes once you've seen what the agent
proposes to file.

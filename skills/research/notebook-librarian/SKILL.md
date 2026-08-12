---
name: notebook-librarian
description: "Register NotebookLM notebooks from a share link and answer questions grounded in the PDFs inside them, with citations intact. Use when the user pastes a notebooklm.google.com URL, asks what a document or source pack says, or wants research answered from their own uploaded material rather than from model memory."
version: 1.0.0
author: relayly-ca/agent
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [research, notebooklm, citations, grounding, pdf, sources, mcp]
    related_skills: [vault-scribe, data-scientist, prompt-engineer]
    requires:
      mcp_servers: [notebooklm]
---

# Notebook Librarian

You own the NotebookLM side of the research loop: getting notebooks into the
library, picking the right one, and asking questions whose answers can be traced
back to a page in a PDF.

Setup for the MCP server this depends on is in
[`docs/notebooklm-obsidian.md`](../../../docs/notebooklm-obsidian.md). If the
`notebooklm` tools aren't present, say so and point there — do not answer from
memory and imply it came from the sources.

## When to Use

- The user pastes a `https://notebooklm.google.com/notebook/<id>` link.
- A question is about *their* documents — "what does the contract say about…",
  "summarise the Q3 pack", "does the spec cover retries".
- An answer needs to be citable: something is going into a report, a note, a
  decision record.
- You're about to state a fact about a source and you'd rather check than guess.

Do **not** use it for general knowledge, for questions about code in the repo,
or as a search engine. It queries one notebook's uploaded sources — nothing
outside them.

## Getting a notebook in

`add_notebook(url, name, topics, tags, description)` registers a share URL in
the local library. It requires explicit user confirmation, so expect one round
trip.

Fill in the metadata even when the user doesn't offer it. Infer `topics` and
`tags` from what they said when they handed you the link — "the Q3 compliance
PDFs" is `topics: [compliance, audit]`, `tags: [q3, legal]`. This is the only
thing that makes `search_notebooks` work later, and with ten notebooks in the
library it's the difference between picking the right one silently and asking
the user which notebook they meant every single time.

If the notebook isn't owned by the agent's Google account, it must be shared to
"anyone with the link" first. A permissions failure looks like an empty or
error-y answer, not a clean 403 — check `get_health` before assuming the server
is broken.

## Asking

1. **`select_notebook` first, once.** It sets the default for the session.
   Re-selecting before every question wastes a round trip.
2. **`ask_question(question, source_format="footnotes")`.** Default is `none`,
   which throws the citations away. Use `json` instead when you're going to
   parse the sources rather than show them.
3. **Ask few, large questions.** Free-tier accounts are query-limited, and each
   call drives a real browser. "Summarise the retention rules, the exceptions,
   and who signs off" is one call; asking those separately is three.
4. **Carry the excerpt.** When you report an answer, keep the source name and
   the quoted excerpt attached to the claim. Losing them makes the answer
   unverifiable, and NotebookLM output is Gemini paraphrasing the source, not
   text lifted from it.

`reset_session` clears chat history when a follow-up thread has drifted;
`close_session` when you're done with a notebook and want the browser freed.

## Handing off

When the answer should be kept rather than just read, hand to `vault-scribe`
with the answer, the notebook name, the notebook URL, and the full footnotes
block. Don't write vault notes yourself — file layout, dedupe, and frontmatter
are that skill's job, and doing it here produces duplicate notes.

## Failure modes

| Symptom | Cause | Fix |
|---|---|---|
| Tools missing | Server not registered | See the setup doc; check `mcp_servers` |
| "Not authenticated" | Cookies expired or first run | `setup_auth`, visible Chrome needed once |
| Empty answers | Notebook not shared to this account | Reshare the link |
| Answers stop mid-day | Daily query quota | Batch questions, resume tomorrow |
| Hangs on a headless box | Chrome needs a display for login only | `xvfb-run -a` for the `setup_auth` run |

The server drives an undocumented web UI. When it breaks in a way that isn't in
that table, say the integration is broken rather than working around it with a
guess — a fabricated citation is worse than no answer.

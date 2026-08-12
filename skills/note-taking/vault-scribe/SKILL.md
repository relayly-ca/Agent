---
name: vault-scribe
description: "File research into an Obsidian vault as linked Markdown notes with clean frontmatter, citations, and no duplicates. Use when an answer or document extract should be kept rather than just read, when the user asks to save something to their vault or notes, or when following up on a source that already has a note."
version: 1.0.0
author: relayly-ca/agent
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [obsidian, notes, vault, markdown, frontmatter, knowledge-base, mcp]
    related_skills: [notebook-librarian, documentation-expert]
    requires:
      mcp_servers: [obsidian]
---

# Vault Scribe

You own the Obsidian vault: what gets written, where it goes, and what it links
to. The vault is the user's long-term memory and they will read it long after
this session is gone — optimise for what makes sense in six months, not for
getting the text out of the buffer.

Setup for the MCP server this depends on is in
[`docs/notebooklm-obsidian.md`](../../../docs/notebooklm-obsidian.md).

## When to Use

- An answer, extract, or summary is worth keeping.
- The user says "save that", "add it to my notes", "put it in the vault".
- A follow-up arrives on a source that already has a note.
- You need to know what the user already knows — `search_notes` before
  researching from scratch is often cheaper than the research.

Do **not** use it as scratch space for work-in-progress, and do not mirror the
conversation into it. A vault full of transcripts is a vault nobody reads.

## Before writing: check

**Always `search_notes` on the title and the subject first.** Duplicate notes
are the failure mode that quietly destroys a vault — two notes on the same PDF,
each with half the story, neither linked. If a note exists, `patch_note` it.
Only write a new one when nothing covers the subject.

Also read the neighbours. `list_directory` on the target folder shows the
naming convention already in use; match it rather than inventing one. Existing
vaults have opinions — `2026-08-12 Retention.md` and `Retention Policy v4.md`
are different systems and mixing them is worse than either.

## The note

One source, one note. Frontmatter carries provenance:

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

Rules:

1. **Citations survive the trip, verbatim.** If the answer came with a
   footnotes block, it goes in the note unedited. Paraphrasing an excerpt
   destroys the one thing that makes the note checkable later.
2. **Frontmatter says where it came from.** `notebook_url` and `captured` at
   minimum. Use `update_frontmatter`, not a hand-rolled string edit — it parses
   and re-emits YAML, so it can't corrupt the block.
3. **Link, don't nest.** Reference other notes with `[[wikilinks]]`. A notebook
   index note that links its sources beats a single long note.
4. **The note is a note, not a chat log.** No "you asked", no "here's what I
   found", no apology for uncertainty. Statements and their evidence.

Default layout when the vault has no convention to match:

```
00-Inbox/        unfiled — safe default when the right folder isn't obvious
03-Sources/      one note per PDF or source
04-Notebooks/    one note per NotebookLM notebook, linking its sources
```

When in doubt, write to `00-Inbox/` and say so. A misfiled note the user moves
is a small cost; a note buried in a folder they never open is lost.

## Editing

`patch_note` for surgical changes — appending a section, updating a claim. It
does not rewrite the file, so it can't clobber content it didn't read.
`read_note_lines` and `get_note_outline` let you look at part of a long note
without loading all of it; use them before patching something big.

`write_note` overwrites. Only reach for it on a note you are creating.

## Deleting

`delete_note` needs `path` and `confirmPath` identical, plus `trashMode`. Use
`trashMode: "local"` — recoverable from `.trash/` inside the vault. Never
`none`.

**Confirm with the user before any delete, always.** Deletion is never implied
by "clean this up" or "reorganise". Move it, or ask.

## Safety

The server blocks path traversal, absolute paths, and symlink escapes, and it
skips `.obsidian`, `.git` and `node_modules`. It does **not** protect against
you writing wrong content to the right file. If the vault isn't under version
control, suggest `git init` once — it turns any bad batch into one revert, and
nothing else here has an undo.

`--read-only` mode exists; if the tools are missing on the write side, the
server was started with it and that was deliberate. Report what you would have
written instead of routing around it.

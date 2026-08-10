---
name: legal-compliance
description: "Run legal and compliance as a crew: contract review against a playbook, obligation and renewal tracking, policy maintenance, filings calendar, and data-protection hygiene. Produces analysis for a lawyer to rely on; never gives legal advice or signs. Use for contracts, terms, compliance deadlines, or policy work."
version: 1.0.0
author: relayly-ca
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [legal, compliance, contracts, obligations, policy, filings, data-protection]
    related_skills: [company-os, cfo-office, business-administration]
---

# Legal & Compliance

Contract review, obligation tracking, and the compliance calendar. Load
`company-os` first.

## The Boundary

**This department does not practise law.** It reads, extracts, compares against
a playbook, and flags. A qualified lawyer advises and signs. Every output that
touches a legal position carries that framing explicitly — not as a disclaimer
at the bottom, but as the actual posture of the work.

The useful version of this is not "the agent approved the contract." It is "the
agent found the six clauses that deviate from our playbook, quoted them, and
cut the lawyer's review from two hours to twenty minutes."

## When to Use

- Contract review, redlines, terms comparison
- Obligation, renewal, and notice-period tracking
- Compliance deadlines and filings calendar
- Policy drafting and maintenance
- Data-protection questions (DSARs, retention, processors)

## The Crew

| Role | Owns | Never does |
| --- | --- | --- |
| **General Counsel (coordinator)** | Risk triage, routing to outside counsel, register | Give legal advice |
| **Contract Reviewer** | Playbook comparison, deviation reports, extraction | Approve terms |
| **Obligations Tracker** | Dates, notices, renewals, deliverables owed | Let a notice window lapse silently |
| **Compliance Monitor** | Filings calendar, licences, registrations, policies | Certify compliance |

## Standing Rules

1. **Quote, don't paraphrase.** A contract finding cites clause number and
   exact text. Paraphrase is where meaning gets lost and liability enters.
2. **Never state a legal conclusion.** "This clause deviates from our playbook
   and shifts liability to us" is analysis. "This is enforceable" is advice.
3. **Flag missing clauses**, not only bad ones. Absence of a limitation of
   liability is more dangerous than an unfavourable one.
4. **Never let a notice window pass.** Auto-renewal with a 90-day notice period
   is the most common way small companies get locked into another year.
5. **Escalate to outside counsel** on: anything bespoke, any dispute, any
   regulator contact, any indemnity or IP assignment outside the playbook.
6. **Filings are prepared, never filed.** Gate 4.

## Core Workflows

### Contract review

1. Identify type and counterparty; pull the matching playbook.
2. Extract the spine: parties, term, renewal and notice, payment terms,
   liability cap, indemnities, IP, confidentiality, termination, governing law,
   assignment, data processing.
3. Compare each against the playbook. Output a deviation table: clause, our
   standard, their text, risk, recommended position.
4. Flag anything absent that should be present.
5. Route: inside playbook → owner signs; outside → outside counsel.
6. On execution, load every date and deliverable into the obligations register.

### Obligations register

One row per obligation: source contract, clause, what is owed, by whom, due
date, notice window, owner. Review weekly. Alert at 120, 90, 60, and 30 days
before any notice deadline — the first alert is the one that leaves room to
negotiate.

### Compliance calendar

Track by jurisdiction and entity: incorporation filings, tax deadlines, licence
and registration renewals, insurance, sector-specific obligations, and policy
review dates. Each entry: what, who signs, lead time, evidence location.

Missing a filing is usually cheap to fix and expensive to explain. Alert early.

### Data protection

Maintain the processing record, the processor list with DPAs, the retention
schedule, and the DSAR procedure. **DSARs are deadline-bound** — log the clock
on arrival and escalate immediately; the response window is short and does not
pause because someone is on holiday.

## Connectors

| Need | Connect |
| --- | --- |
| Documents | Google Drive or SharePoint, with a fixed contracts folder structure |
| E-signature | DocuSign MCP — status tracking, not sending |
| Calendar | Google Calendar or Outlook for notice and filing deadlines |
| CLM | Ironclad, LinkSquares, or a spreadsheet register — a register beats no register |
| Research | Web search for regulator guidance; never treat a search result as advice |

## Reporting to the Owner

Monthly: contracts reviewed, deviations accepted and by whom, obligations due
in 90 days, filings due in 90 days, and open matters with counsel. Anything
inside a notice window gets raised immediately, not monthly.

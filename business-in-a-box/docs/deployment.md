# Deployment

How to take a business from nothing to a running agent back office. Order
matters — the failures come from switching on write access before the controls
exist.

## Install

```bash
./business-in-a-box/install.sh          # links into $HERMES_HOME/skills
./business-in-a-box/install.sh --copy   # snapshot instead of symlink
```

Then raise the delegation cap, since departments fan out past the default 3.
In `~/.hermes/config.yaml`:

```yaml
delegation:
  max_concurrent_children: 5
```

Pick the model with `hermes model` — `anthropic/claude-fable-5` for the
judgement-heavy departments (legal, finance close, escalations).

## Session 1 — the setup interview

Do not connect anything yet. Load `company-os` and run the interview. This is
the step people skip, and skipping it is why generic agent deployments produce
confident nonsense about a business they don't understand.

```
Load the company-os skill.

Interview me about my business before we connect anything or automate
anything. Ask your own questions, one at a time, waiting for each answer.

Cover at minimum:
- what the business does, and how it actually makes money
- legal entity, jurisdictions, regulated activities, any licences held
- who works here and who is allowed to approve what
- the systems currently in use for accounting, CRM, email, documents, payroll
- what currently goes wrong or gets forgotten
- what I would never want done without me seeing it first

Then propose an authority matrix — the specific dollar limits and approvers for
each action class. Do not assume defaults; ask me for the numbers.

Store the result to memory and show it to me for confirmation.
```

The authority matrix is the deliverable. Everything downstream reads from it.

## Session 2 — connector inventory

```
Using docs/connectors.md, tell me which connectors my stack needs, which are
official vs community, and what scope each one needs for the workflows we
identified. Flag anything where I'd be granting write access to something
irreversible, and propose a read-only alternative.
```

Connect **read-only first**, across the board. Run for a week. The agent that
has been reading your ledger for a week writes far better than one connected
this morning.

## Rollout order

Sequenced by reversibility — earn write access, don't start with it.

| Phase | Department | Access | Why here |
| --- | --- | --- | --- |
| 1 | `it-data-office` | Read | Reporting layer. Establishes where numbers come from |
| 2 | `cfo-office` | **Read only** | Reconciliation and reporting. No money movement |
| 3 | `business-administration` | Read + document write | Vendor register, renewals. Catches lapses immediately |
| 4 | `customer-operations` | Draft only | Replies reviewed before sending until the policy holds |
| 5 | `revenue-office` | Read + CRM write | CRM hygiene is safely reversible |
| 6 | `legal-compliance` | Read | Obligations register. Pure upside, zero write risk |
| 7 | `cfo-office` | **AP preparation** | Only after phases 1–3 have run clean for a month |
| 8 | `people-office` | Read + draft | Sensitive data — last, and narrowest |
| 9 | `marketing-office` | Draft + schedule | Publishing stays gated |

Phase 3 usually pays for the whole project. The renewals register finds
auto-renewing subscriptions nobody uses, and the vendor verification control
blocks the first bank-detail change attempt.

## Recurring schedule

Put these on `hermes cron` rather than waiting to be asked:

| Cadence | Job |
| --- | --- |
| Daily | Backup verification; support queue SLA check; new-bill intake and duplicate check |
| Weekly | AR aging and dunning; pipeline review; cash 13-week forecast refresh; owner digest |
| Monthly | Close checklist; access review prep; renewals due in 90 days; SaaS licence reconciliation |
| Quarterly | Access review; authority matrix re-confirmation; policy review; vendor performance |

The quarterly authority-matrix re-confirmation matters more than it sounds.
Limits go stale, people leave, and stale authority is how an approved lane
becomes an unapproved one.

## The audit log

Currently a convention, not a component — this is the main build gap.

Minimum viable version: an append-only JSONL file per month, one line per
action, written by every department.

```json
{"ts":"2026-08-10T14:22:01Z","agent":"cfo-office/ap-clerk","action":"payment_run_prepared",
 "target":"run-2026-08-A","amount":48210.55,"currency":"USD","count":17,
 "inputs":["bill-4471","bill-4472"],"policy":"authority-matrix v3",
 "approver":null,"status":"awaiting_release"}
```

Rules: append only, never edit, corrections reference the original entry. Store
it outside the agent's writable working directory if you can — an audit log the
agent can rewrite is not an audit log.

Before selling into a regulated buyer, make this a real store (SQLite or
Postgres) with the agent holding insert-only permission.

## What to automate first

For a small business with no existing automation, in order of return:

1. **Bill intake with duplicate detection.** Duplicate payment is the most
   common preventable loss in AP.
2. **The renewals register.** Finds money in week one.
3. **AR dunning.** Nobody enjoys it, so it doesn't happen, so cash sits out.
4. **Bank reconciliation.** Tedious, rule-based, fully reversible.
5. **Support triage.** Response time improves before anything else changes.

Resist starting with the impressive one. A month of boring, correct
reconciliation buys the trust needed for anything that touches money.

## Failure signals

Stop and re-check the controls if you see:

- A department reporting a number it can't trace to a system
- An approval granted "for this category going forward"
- Any agent holding credentials for both halves of a segregation pair
- An urgent request to change vendor bank details, ever
- The audit log having gaps for a period when work clearly happened

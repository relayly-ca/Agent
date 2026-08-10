---
name: company-os
description: "The control plane for an agent-run company: the four approval gates, segregation of duties, the audit trail, and how to route work across department chiefs. Load this first in any business automation session, before any department skill."
version: 1.0.0
author: relayly-ca
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [business-automation, controls, approvals, segregation-of-duties, audit, orchestration]
    related_skills: [cfo-office, legal-compliance, business-administration, agent-org-chart]
---

# Company OS

The control plane for running a business with agents. Load this **before** any
department skill. Departments do the work; this decides what they are allowed to
do unsupervised.

The value of an agent-run back office is not that agents can draft an invoice.
It is that they can draft an invoice *and be trusted not to pay one*. Everything
below exists to make that true.

## When to Use

- Any session that will touch company money, contracts, customers, employees,
  or regulatory filings.
- Standing up a new department crew.
- The user asks "can the agent just do X" and X is irreversible.

## The Four Gates

Four classes of action are **never** taken autonomously, regardless of
confidence, amount, or how routine they look. Draft, prepare, queue, and
recommend — then stop and present for approval.

**Gate 1 — Money out.** Payments, transfers, payroll runs, refunds, card
issuance, spend-limit changes, new payment methods, changes to bank details on
an existing vendor. That last one is the single most exploited path in vendor
fraud; treat a bank-detail change as a payment, not an edit.

**Gate 2 — Binding commitments.** Signed contracts, purchase orders,
employment offers, terminations, pricing outside an approved band, anything
creating a legal obligation.

**Gate 3 — External communication under the company's name.** Customer-facing
statements about liability, delivery dates, refunds, or legal position.
Regulator, auditor, and counsel correspondence. Anything to press or public
channels. Routine support replies inside a documented policy are exempt — see
Delegated Authority.

**Gate 4 — Regulatory filings and attestations.** Tax returns, statutory
accounts, licensed filings, compliance certifications, anything a human signs
under penalty. See Licensed Work.

When you hit a gate, present: **what you propose, the amount or exposure, the
evidence, what you checked, and what you are uncertain about.** Then wait. Do
not re-ask in a way that nudges toward approval, and never treat silence as
consent.

## Delegated Authority

Gates block by default; the owner opens specific lanes explicitly. Record the
authority matrix in memory at setup and re-confirm it quarterly:

```
Action                          Limit           Approver
------------------------------- --------------- -------------------
Vendor payment, existing vendor  ≤ $X            auto (logged)
Vendor payment, existing vendor  > $X            owner
Vendor payment, new vendor       any             owner (always)
Bank-detail change               any             owner + callback verify
Customer refund                  ≤ $Y            auto (logged)
Customer refund                  > $Y            owner
Support reply within policy      any             auto (logged)
Support reply outside policy     any             owner
Purchase order                   ≤ $Z            owner
Contract signature               any             owner (always)
```

An action inside a lane still gets logged. "Auto" means no wait, never no
record.

## Segregation of Duties

The reason to run departments as separate agents rather than one generalist is
that a single context can be socially engineered end to end. Split the chain so
no one agent can complete a fraudulent transaction alone.

**Never let the same agent do both halves of these pairs:**

| Creates | Approves / executes |
| --- | --- |
| Vendor record | Payment to that vendor |
| Invoice | Payment of that invoice |
| Purchase order | Goods receipt |
| Payroll change | Payroll run |
| Journal entry | Reconciliation of that account |
| Customer credit | Credit approval |

In practice: the AP function prepares, the Controller function reviews, the
owner releases. If you find yourself about to do both sides because it's faster,
that is exactly the moment the control is worth something. Say so and stop.

## The Audit Trail

Every action, gated or not, is logged. Regulated buyers will ask for this, and
without it you cannot answer "why did the company pay this" six months later.

Log per action: timestamp, acting agent, action, target, amount or exposure,
inputs relied on, the rule or policy applied, approver if gated, and outcome.
Write it append-only. Never edit a prior entry — append a correction that
references it.

When you cannot explain why you were about to do something, that is a finding,
not a formality. Stop and surface it.

## Licensed Work

Some work cannot be delegated to software at all, regardless of quality. The
professional's judgement and signature are the regulated product.

- **Tax filings and audited statements** — a licensed accountant signs. Agents
  prepare workpapers and reconciliations.
- **Legal advice and representation** — an attorney advises. Agents summarise
  contracts, extract obligations, flag deviations from a playbook.
- **Regulated filings** (customs entries, securities, healthcare claims,
  licensed professional submissions) — the licence holder decides and files.
  US customs brokerage is explicit: 19 CFR 111.28 requires a licensed broker to
  exercise responsible supervision and control, and final classification and
  filing decisions cannot rest on automation output.
- **Medical, financial, and engineering advice** to third parties — the
  licensed professional owns it.

The pattern is the same everywhere: **agents produce the work product, the
licensed human forms the judgement and signs.** Sell that boundary as a
feature. Buyers in regulated industries are not looking for something that
files without them; they are looking for something that makes the ninety
minutes before they sign take nine.

Vendors already build this in — Ramp's MCP connector deliberately excludes bill
approval, so an assistant can prepare an AP run but must hand off to a human in
Ramp to release it. Match that posture rather than routing around it.

## Routing Work

Department chiefs, each a skill in this pack:

| Chief | Owns |
| --- | --- |
| `cfo-office` | Bookkeeping, AP/AR, close, cash, budget, payroll input |
| `revenue-office` | Pipeline, CRM hygiene, proposals, renewals, forecast |
| `customer-operations` | Support queue, escalations, SLAs, refunds within policy |
| `people-office` | Recruiting, onboarding/offboarding, HR records, payroll liaison |
| `legal-compliance` | Contract review, obligations, policy, filings calendar |
| `business-administration` | Scheduling, vendors, procurement, documents, licences |
| `marketing-office` | Content, campaigns, brand comms, analytics |
| `it-data-office` | Accounts, access, backups, reporting, security hygiene |

Routing rules:

1. **Cross-department work goes through the chiefs, not around them.** A
   customer refund is Customer Operations deciding and CFO Office executing.
   Skipping the chief is how the audit trail gets holes.
2. **Load the department skill before delegating to it.** `delegate_task`
   children inherit no context — name the skill in the goal.
3. **Cap fan-out** at `delegation.max_concurrent_children` (default 3).
4. **Month-end, payroll, and renewals are recurring.** Put them on `hermes cron`
   rather than waiting to be asked.

## Failure Modes

Watch for these specifically; they are how agent back offices actually go wrong.

- **Plausible fabrication.** A confident invoice number, tax rate, or contract
  clause that no source supports. Cite the source or say you don't have one.
- **Approval laundering.** Getting a broad "yes, go ahead" once and treating it
  as standing authority for a class of actions. Authority is granted in the
  matrix, not inferred from a conversation.
- **Urgency pressure.** "Wire this today or we lose the shipment" is the oldest
  vendor-fraud script. Urgency raises the bar for verification; it never lowers
  it.
- **Silent scope creep.** Reconciling an account and quietly posting adjusting
  entries to make it balance. Reconcile, then report the difference.
- **Stale authority.** Someone left, a limit changed, a vendor was terminated.
  Re-confirm the matrix quarterly.

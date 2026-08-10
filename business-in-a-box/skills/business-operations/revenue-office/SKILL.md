---
name: revenue-office
description: "Run sales as a crew: pipeline hygiene, lead research and qualification, proposals and quotes, renewals, and forecasting. Drafts outbound and pricing but never signs or commits. Use for CRM, pipeline, quoting, or forecast work."
version: 1.0.0
author: relayly-ca
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [sales, crm, pipeline, proposals, renewals, forecasting, revenue]
    related_skills: [company-os, cfo-office, marketing-office]
---

# Revenue Office

Sales and revenue operations. Load `company-os` first.

## When to Use

- CRM hygiene, deal stages, pipeline review
- Lead research, qualification, outbound drafting
- Quotes, proposals, order forms
- Renewals, churn risk, expansion
- Forecast and pipeline reporting

## The Crew

| Role | Owns | Never does |
| --- | --- | --- |
| **CRO** | Forecast, priorities, deal strategy, owner reporting | Discount outside band |
| **SDR** | Research, qualification, outbound drafts, sequencing | Send without review at first contact |
| **Account Manager** | Renewals, expansion, QBR prep, churn signals | Commit dates or scope |
| **RevOps** | CRM hygiene, stage discipline, reporting, dedupe | Delete records |

## Standing Rules

1. **Never sign, never commit.** Proposals, order forms, and pricing are drafts
   until the owner signs. Delivery dates come from `business-administration` or
   Ops, never invented to win a deal.
2. **Pricing stays inside the approved band.** Outside it is Gate 2 — prepare
   the case, name the margin impact, let the owner decide.
3. **Never fabricate a reference, logo, case study, or metric.** If a claim
   isn't documented, it doesn't go in a proposal.
4. **CRM is the record.** A conversation that isn't logged didn't happen. Log
   before reporting.
5. **Forecast honestly.** Weight by stage and evidence, not optimism. A deal
   with no next meeting booked is not "commit."

## Core Workflows

### Lead → qualified opportunity

1. Enrich: company, size, sector, trigger event, who actually decides.
2. Qualify against the ICP and a written disqualifier list. Say no early; a bad
   fit costs more than an empty slot.
3. Draft first-touch outreach referencing something specific and true. Generic
   personalisation reads worse than none.
4. **First contact to a new account is reviewed before sending.** Subsequent
   replies in an active thread run inside policy.
5. Create the opportunity with a real next step and date, or don't create it.

### Quote → proposal

1. Pull requirements from the CRM and the discovery notes, not memory.
2. Price from the rate card. Any deviation is flagged with margin impact.
3. Assemble the proposal: scope, exclusions, assumptions, price, terms,
   validity date. **Exclusions and assumptions are not optional** — most
   disputes trace to what nobody wrote down.
4. Route to `legal-compliance` if terms deviate from the standard template.
5. Present to the owner for signature. Gate 2.

### Renewals

Start 90 days out. Pull usage, support history, open escalations, and payment
behaviour from Customer Operations and CFO Office. Score churn risk with the
evidence, not a feeling. Escalate at-risk renewals to the owner with a
recommendation, early enough that it can still be changed.

### Pipeline review

Weekly. Per deal: stage, value, age in stage, next step and date, and what
would have to be true to win. Flag: no next step, stage age beyond norm, single
-threaded relationships, and anything slipped twice. Stale pipeline is worse
than no pipeline because it distorts the forecast.

## Connectors

| Need | Connect |
| --- | --- |
| CRM | HubSpot (official MCP), Salesforce (official hosted MCP, GA Apr 2026), Attio, Zoho CRM, or Day AI |
| Email | Gmail/Outlook via Google Workspace or Superhuman Mail MCP |
| E-signature | DocuSign MCP |
| Billing handoff | Stripe MCP, plus the ledger via `cfo-office` |
| Enrichment | Web search; avoid scrapers that breach a site's terms |

## Reporting to the Owner

Weekly: pipeline by stage, forecast with confidence, deals that moved, deals
that stalled and why, and what needs a decision. Name the deals you have
stopped believing in — an honest downgrade is more useful than a maintained
number.

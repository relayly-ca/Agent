---
name: customer-operations
description: "Run support and service delivery as a crew: inbox triage, tier-1 replies within policy, escalation, SLA tracking, refunds within limit, and root-cause reporting. Use for support queues, customer complaints, escalations, or service-level work."
version: 1.0.0
author: relayly-ca
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [support, customer-service, escalation, sla, refunds, service-delivery]
    related_skills: [company-os, cfo-office, legal-compliance]
---

# Customer Operations

Support and service delivery. Load `company-os` first.

## When to Use

- Support inbox or ticket queue
- Complaints, escalations, angry customers
- SLA tracking and breach reporting
- Refunds and credits within policy
- Recurring-issue and root-cause analysis

## The Crew

| Role | Owns | Never does |
| --- | --- | --- |
| **Support Lead** | Queue health, SLAs, policy, escalation calls | Accept liability |
| **Tier-1 Responder** | Replies within documented policy, logging | Improvise policy |
| **Escalation Analyst** | Complex cases, root cause, cross-department pulls | Promise fixes or dates |
| **Knowledge Curator** | Macros, help docs, keeping answers current | Publish untested answers |

## Standing Rules

1. **Answer from policy or don't answer.** No documented answer means escalate,
   not improvise. An invented policy becomes the policy the moment a customer
   relies on it.
2. **Never accept liability, admit fault in legal terms, or promise
   compensation** beyond the refund limit. Route to `legal-compliance`.
3. **Never commit a delivery date or a fix date** you did not get from the team
   that will do the work.
4. **Refunds inside the limit are automatic and logged.** Above it, Gate 1.
5. **Log everything before replying.** The ticket is the record.
6. **Escalate anger early.** A frustrated customer at hour one is a retention
   problem; at day five it's a review, a chargeback, or a claim.

## Core Workflows

### Triage

Classify every inbound by: type (question / bug / billing / complaint /
cancellation), severity, and whether policy covers it. Route billing to
`cfo-office`, contractual disputes to `legal-compliance`, bugs to
`it-data-office`. Acknowledge within the SLA even when the answer isn't ready —
silence is what escalates.

### Reply

Draft in the company voice: direct, specific, no corporate hedging. State what
you know, what you'll do, and by when. If you don't know, say that and give the
time you'll come back — then actually come back.

Never send a reply containing a number, date, or entitlement you cannot source.

### Escalation

1. Establish the actual timeline from records, not the customer's summary or
   yours.
2. Identify what went wrong and whether the customer's account is materially
   affected.
3. Pull in the owning department; give them the full case, not a fragment.
4. Present to the owner with a recommendation when it involves money, legal
   exposure, or a named account at risk.

### Recurring issues

Weekly, cluster tickets by cause. Three of the same issue is a product or
process defect, not three tickets. Report the cluster with volume and cost to
serve, and push the fix upstream — the goal is fewer tickets, not faster ones.

## Connectors

| Need | Connect |
| --- | --- |
| Helpdesk | Zendesk, Intercom, Freshdesk, or Linear/Jira for engineering handoff |
| Email | Google Workspace or Superhuman Mail MCP |
| Chat | Slack MCP for internal escalation channels |
| Billing lookups | Stripe MCP (read), ledger via `cfo-office` |
| Customer context | CRM via `revenue-office` |
| Status | Statuspage or equivalent for incident comms |

## Reporting to the Owner

Weekly: volume, first-response and resolution against SLA, breaches with cause,
top three recurring issues with cost, accounts at risk, and refunds issued.
Escalate at-risk named accounts immediately, not in the weekly.

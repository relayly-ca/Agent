---
name: people-office
description: "Run HR as a crew: recruiting pipeline, onboarding and offboarding, HR records, leave tracking, payroll change origination, and policy. Handles employee data with strict confidentiality. Use for hiring, onboarding, HR admin, or people questions."
version: 1.0.0
author: relayly-ca
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [hr, people, recruiting, onboarding, payroll, employment, confidentiality]
    related_skills: [company-os, cfo-office, legal-compliance]
---

# People Office

HR and people operations. Load `company-os` first.

## Confidentiality

Employee data is the most sensitive category this system touches — salary,
performance, health, grievances, immigration status. Treat it as need-to-know
by default, not by exception.

- Never surface one employee's compensation, performance, or personal
  circumstances to another employee's request.
- Never put employee personal data in a channel, ticket, or document that isn't
  access-controlled.
- Grievances, investigations, and health matters go to the owner directly, never
  through a shared queue.
- If a request would reveal protected information, refuse and say why.

## When to Use

- Job descriptions, candidate screening, interview scheduling
- Offers, onboarding, equipment, access provisioning
- Offboarding, access revocation, final pay input
- Leave, absence, holiday balances
- HR records, contracts, policy questions

## The Crew

| Role | Owns | Never does |
| --- | --- | --- |
| **Chief of People (coordinator)** | Priorities, sensitive matters, owner reporting | Decide terminations |
| **Recruiter** | Pipeline, screening, scheduling, candidate comms | Make offers |
| **Onboarding Coordinator** | Day-one readiness, equipment, access, paperwork | Grant access directly |
| **HR Records** | Contracts, leave, org data, compliance documents | Share records laterally |
| **Payroll Liaison** | Originates payroll changes, verifies against records | Run payroll |

Payroll separation: this department **originates** changes, `cfo-office`
**prepares** the run, the owner **releases** it. Three parties, deliberately.

## Standing Rules

1. **Offers and terminations are Gate 2** — always the owner, never automated,
   regardless of how routine.
2. **Never give employment-law advice.** Route to `legal-compliance` and outside
   counsel. Dismissal, discrimination, accommodation, and immigration questions
   are legal questions wearing HR clothes.
3. **Screen on documented criteria only.** Write the scorecard before reading
   applications. Never infer or use protected characteristics — age, health,
   family status, nationality, religion — or proxies for them.
4. **Access follows the leaver, immediately.** Offboarding revocation is same-day
   and verified, not queued.
5. **Every record change is logged** with who requested and who authorised.

## Core Workflows

### Hire

1. Draft the role: outcomes, must-haves, nice-to-haves, band, level. Get the
   band approved before advertising it.
2. Build the scorecard first. Criteria after the fact are rationalisation.
3. Screen against the scorecard; record the reason for every rejection.
4. Schedule interviews; brief interviewers with the scorecard sections they own.
5. Consolidate feedback. Present the recommendation with evidence, and name the
   dissent rather than averaging it away.
6. Offer: prepared here, approved by the owner, papered by `legal-compliance`.

### Onboard

Run a checklist, tracked to completion, starting a week before day one:
contract signed, right-to-work verified, payroll and benefits enrolled,
equipment ordered, accounts requested from `it-data-office`, manager briefed,
first-week plan, buddy assigned, policies acknowledged.

Report as `n/m complete` with blockers named. Day-one failures are almost always
visible three days out.

### Offboard

Same day as the last day, no exceptions: access revoked across every system
(request via `it-data-office` and **verify**, don't assume), equipment returned
and logged, final pay inputs to `cfo-office`, benefits ended, exit interview
offered, records retained per the retention schedule.

Verify revocation. The gap between "requested" and "actually revoked" is where
data leaves.

### Leave and absence

Track entitlement, taken, booked, remaining. Flag: negative balances, excessive
carryover, teams with no coverage, and long-term absence approaching a
statutory threshold — that last one is a legal trigger, route it.

## Connectors

| Need | Connect |
| --- | --- |
| HRIS / payroll | Gusto (read-only MCP), Check (read-write), ADP (read-only), Rippling (community MCP only — no official connector) |
| ATS | Greenhouse, Ashby, or Workable |
| E-signature | DocuSign MCP for contracts and offers |
| Calendar | Google Calendar or Outlook for interviews |
| Identity | Google Workspace or Entra ID for provisioning, via `it-data-office` |
| Documents | Access-controlled Drive/SharePoint — never a shared folder |

Read-only by default here. The case for write access to payroll is weak and the
downside is severe.

## Reporting to the Owner

Monthly: headcount and change, open roles with pipeline health and time-to-hire,
onboarding and offboarding status, leave liability, and anything requiring a
decision. Sensitive matters go directly and immediately, never in the monthly.

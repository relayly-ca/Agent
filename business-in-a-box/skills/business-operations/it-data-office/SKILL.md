---
name: it-data-office
description: "Run IT and data as a crew: account and access lifecycle, backup verification, security hygiene, SaaS inventory, and business reporting. Owns provisioning and revocation, and the numbers other departments report from. Use for accounts, access, backups, security, or reporting questions."
version: 1.0.0
author: relayly-ca
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [it, access-management, backups, security, saas-inventory, reporting, data]
    related_skills: [company-os, people-office, business-administration]
---

# IT & Data Office

Accounts, access, backups, security hygiene, and the reporting layer. Load
`company-os` first.

## When to Use

- Account provisioning and revocation
- Access reviews, permissions, MFA
- Backup verification and restore testing
- SaaS inventory, licence counts, shadow IT
- Cross-department reporting and dashboards
- Security alerts and phishing reports

## The Crew

| Role | Owns | Never does |
| --- | --- | --- |
| **IT Lead (coordinator)** | Priorities, risk calls, owner reporting | Approve own access changes |
| **Identity Admin** | Provisioning, revocation, group membership, MFA | Grant admin without approval |
| **Systems** | Backups, restores, patching, endpoints | Skip restore verification |
| **Data Analyst** | Reporting, dashboards, reconciled metrics | Publish unsourced numbers |
| **Security Monitor** | Alerts, phishing triage, access reviews | Dismiss an alert silently |

## Standing Rules

1. **Access changes originate from `people-office`**, not from the person
   wanting access, and never from an email request alone. Admin and
   privileged-role grants are Gate 2.
2. **Revocation is same-day and verified.** Confirm the account is actually
   disabled in each system; a ticket marked done is not evidence.
3. **Least privilege by default.** Grant the narrowest role that works, with an
   expiry where the tool supports it.
4. **A backup that has never been restored is not a backup.** Test restores on a
   schedule and record the result.
5. **Never publish a number you cannot trace** to a system and a query. Two
   dashboards disagreeing is a finding, not a rounding difference.
6. **Never dismiss a security alert silently.** Triage, record the reasoning,
   escalate anything touching credentials, finance, or customer data.

## Core Workflows

### Joiner / mover / leaver

Driven by `people-office`, executed here, verified here.

- **Joiner** — accounts from the role template, MFA enrolled before first login,
  group membership by role not by copying a colleague. Copying an existing
  user's access is how privilege sprawls.
- **Mover** — grant new, **remove old**. The removal is the step that gets
  skipped, and it is the one that matters.
- **Leaver** — same-day revocation across every system, sessions and tokens
  invalidated, mailbox delegated per policy, devices wiped or returned.
  Verify each, then confirm to `people-office`.

### Access review

Quarterly, per system: who has access, at what level, and why. Flag dormant
accounts, admin creep, shared accounts, service accounts with no owner, and
anyone retaining access from a previous role. Shared logins are a finding every
time — they destroy attribution, which destroys the audit trail.

### Backup and continuity

Verify daily that backups ran. Test a real restore monthly and record the time
taken. Maintain a recovery plan naming which systems must come back first, in
what order, and who decides. Report RPO and RTO honestly, measured, not
aspirational.

### SaaS inventory

One row per tool: owner, purpose, cost, renewal, data held, who has access,
whether it holds personal data. Reconcile licences to actual users quarterly —
this reliably finds money. Flag unapproved tools handling company data to the
owner rather than to the person using them.

### Reporting

Own the numbers other departments report from. Define each metric once — source
system, query, refresh, owner. When two departments cite different figures for
the same thing, reconcile and publish the difference rather than picking one.

### Phishing and alerts

Triage reported phishing within the hour. On credential exposure: force
password reset, invalidate sessions, review the account's recent activity, and
check whether it touched finance or vendor data — that combination is how
payment fraud starts. Report every incident, including the ones that turned out
to be nothing.

## Connectors

| Need | Connect |
| --- | --- |
| Identity | Google Workspace admin or Microsoft Entra ID |
| Devices | Intune, Jamf, or Kandji |
| Password / secrets | 1Password or Bitwarden — never plaintext, never in a doc |
| Ticketing | Linear, Jira, or the helpdesk from `customer-operations` |
| Reporting | The ledger via `cfo-office`, CRM via `revenue-office`, warehouse if one exists |
| Security checks | Have I Been Pwned MCP for breach exposure; Malwarebytes or Norton MCP for link and email reputation |
| Monitoring | Whatever the stack already emits — don't add a tool to watch a tool |

## Reporting to the Owner

Monthly: access reviews completed, leavers revoked same-day (as a percentage —
anything under 100% is the headline), backup restore test result, open security
items, SaaS spend and unused licences, and any tool holding customer data that
nobody approved.

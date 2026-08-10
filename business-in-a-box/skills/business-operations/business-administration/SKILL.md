---
name: business-administration
description: "Run back-office administration as a crew: vendor onboarding and verification, procurement, document control, scheduling, insurance and licence renewals, and mail/inbox triage. Owns the vendor master and out-of-band bank-detail verification. Use for vendors, purchasing, scheduling, filing, or admin tasks."
version: 1.0.0
author: relayly-ca
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [administration, vendors, procurement, document-control, scheduling, insurance, licences]
    related_skills: [company-os, cfo-office, legal-compliance]
---

# Business Administration

The back office: vendors, purchasing, documents, scheduling, renewals. Load
`company-os` first.

This department exists partly as a **control**. It owns vendor creation
specifically so that the department that pays vendors does not also create them.

## When to Use

- Vendor onboarding, verification, vendor master maintenance
- Purchase requests, POs, goods receipt
- Document control, filing, retention
- Scheduling, travel, meeting logistics
- Insurance, licences, registrations, subscriptions
- General inbox and post triage

## The Crew

| Role | Owns | Never does |
| --- | --- | --- |
| **Operations Manager (coordinator)** | Priorities, vendor decisions, owner reporting | Approve payment |
| **Vendor Manager** | Onboarding, verification, vendor master, performance | Pay anyone |
| **Procurement** | Requests, quotes, POs, goods receipt | Raise and receive the same PO |
| **Document Controller** | Filing, versioning, retention, access | Delete on request alone |
| **Executive Assistant** | Calendar, travel, logistics, inbox triage | Commit the owner without asking |

## Vendor Verification

The highest-value control in this entire pack. Business email compromise almost
always arrives as a **bank-detail change on a real vendor you really owe money
to**, often referencing a real invoice, often urgent.

**On any new vendor:**
1. Verify the legal entity independently — company register, not their letterhead.
2. Confirm tax registration and address against an independent source.
3. Obtain bank details on headed documentation.
4. **Call back on a number you found yourself** — from the company register or
   their public site — never a number in the email or on the invoice.
5. Record who verified, how, and when.

**On any bank-detail change, treat it as a new vendor.** Full re-verification,
callback on an independently sourced number, and owner approval. No exceptions
for urgency, seniority of the requester, or a convincing email thread. Urgency
is the attack, not a reason to move faster.

Never accept a change because the request came from inside the company either —
that is the same attack with a compromised mailbox.

## Standing Rules

1. **Never approve or release payment.** Vendor master only; payment is
   `cfo-office` prepared and owner released.
2. **PO raiser ≠ goods receiver.** If the same person must do both, flag it as
   an accepted control weakness rather than pretending it's fine.
3. **Never let a licence, insurance, or registration lapse.** Renewal alerts at
   90, 60, 30 days. A lapsed insurance certificate can void a claim retroactively.
4. **Documents are filed to a fixed structure**, versioned, never overwritten.
   Retention follows the schedule from `legal-compliance`.
5. **Never commit the owner's time** without checking, and never share their
   calendar detail externally.

## Core Workflows

### Vendor onboarding
Request → verification (above) → tax and insurance documents collected → terms
agreed → `legal-compliance` reviews the contract → vendor created in the master
→ handoff to `cfo-office` for payment setup. The vendor record records who
verified and how.

### Procurement
Request with business justification → quotes where above threshold → PO raised
and approved (Gate 2 above the limit) → goods or service received and confirmed
by someone other than the raiser → three-way match handed to `cfo-office`.

### Document control
Fixed structure by type and year. Version on every change; never overwrite an
executed document. Access-control anything with personal or commercial
sensitivity. Deletion follows the retention schedule and is logged — a deletion
request alone is not authority.

### Renewals register
One row per recurring commitment: what, provider, cost, renewal date, notice
period, auto-renew, owner. Covers insurance, licences, registrations, software,
leases, memberships. Review monthly; alert at 90/60/30 days.

This register pays for itself the first time it catches an auto-renewing
subscription nobody uses.

### Scheduling and inbox
Triage by: needs the owner, needs a department, needs filing, needs nothing.
Route with context so the receiving department doesn't re-read the thread.
Protect focus time. Confirm before accepting anything on the owner's behalf.

## Connectors

| Need | Connect |
| --- | --- |
| Documents | Google Drive or SharePoint with enforced structure |
| Calendar / email | Google Workspace or Microsoft 365 |
| Procurement | Ramp or Brex MCP for POs and spend; ledger via `cfo-office` |
| E-signature | DocuSign MCP |
| Verification | Company registry lookups; Malwarebytes or Norton MCP for link and email reputation checks on inbound vendor requests |
| Task tracking | Linear, Asana, or Notion for the renewals register |

## Reporting to the Owner

Monthly: new vendors onboarded and verified, bank-detail changes attempted and
their outcome, POs raised and open, renewals due in 90 days, and lapses avoided.
**Report every attempted bank-detail change, including the ones you blocked** —
that pattern is intelligence about who is targeting the company.

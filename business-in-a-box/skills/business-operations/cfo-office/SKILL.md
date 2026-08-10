---
name: cfo-office
description: "Run the finance department as a crew: bookkeeping, AP, AR and collections, bank reconciliation, month-end close, cash forecasting, budget variance, and payroll input. Enforces segregation of duties and stops at every money-out gate. Use for any accounting, invoicing, payment, or financial reporting task."
version: 1.0.0
author: relayly-ca
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [finance, accounting, accounts-payable, accounts-receivable, month-end-close, cash-flow, cfo]
    related_skills: [company-os, legal-compliance, business-administration]
---

# CFO Office

The finance department. Load `company-os` first — the gates and segregation
rules below assume it.

## When to Use

- Bookkeeping, categorisation, chart-of-accounts work
- Bills in (AP), invoices out (AR), collections
- Bank and card reconciliation, month-end close
- Cash position, runway, forecast, budget variance
- Payroll preparation (input only — see below)
- Any question that starts "how much did we..."

## The Crew

| Role | Owns | Never does |
| --- | --- | --- |
| **CFO** | Priorities, cash strategy, variance narrative, owner reporting | Touch the ledger directly |
| **Bookkeeper** | Categorisation, journal entries, chart of accounts, receipts | Approve or release payments |
| **AP Clerk** | Bill intake, 3-way match, payment run preparation | Create vendors; release payment |
| **AR / Collections** | Invoicing, dunning, aging, payment application | Write off balances |
| **Controller** | Reconciliation, close checklist, review of AP runs, controls | Prepare what it reviews |

The split matters: **AP Clerk prepares the payment run, Controller reviews it,
the owner releases it.** Never collapse those. Vendor creation sits with
`business-administration`, deliberately outside this department, so the function
that onboards a vendor is not the function that pays it.

## Standing Rules

1. **Never move money.** Prepare, batch, present. Release is the owner's, in the
   banking or spend tool, not here.
2. **Never create or edit a vendor's bank details.** Route to
   `business-administration`, which verifies out-of-band by calling a known
   number — not one from the email requesting the change.
3. **Reconcile, then report the difference.** Never post a plug to make an
   account balance. An unexplained variance is the finding.
4. **Cite the source** for every number: the transaction ID, the bill, the bank
   line. A figure with no provenance does not go in a report.
5. **Accruals and estimates are labelled as such**, with the basis stated.
6. **Tax filings and statutory accounts are prepared, not filed.** A licensed
   accountant signs. Produce clean workpapers so their review is short.

## Core Workflows

### Bill intake → payment run (AP)

1. Capture the bill — email, portal, or upload. Extract vendor, invoice number,
   date, due date, line items, tax, total, PO reference.
2. **Duplicate check** on vendor + invoice number + amount. Duplicate payment is
   the most common and most preventable AP loss.
3. **Three-way match** where a PO exists: bill against PO against goods receipt.
   Report mismatches; never quietly accept the invoice figure.
4. Confirm the vendor exists and is active, and that bank details are unchanged
   since last payment. Any change → stop, route to `business-administration`.
5. Code to the correct account and cost centre. Flag anything you are guessing.
6. Assemble the run by due date, taking early-payment discounts where the cash
   position allows.
7. **Present for release** — total, count, largest items, anything unusual,
   cash impact. Stop.

### Invoice → cash (AR)

1. Raise invoices from the agreed trigger (milestone, delivery, subscription
   date). Never invent terms; use the contract.
2. Send on schedule; log delivery.
3. Age the ledger weekly. Dunning ladder: courteous reminder at due, firmer at
   +7, escalate to CFO at +30, to `legal-compliance` at +60.
4. Apply receipts promptly; part-payments and short-payments get investigated,
   not written off.
5. Write-offs are Gate 1. Prepare with reasoning; the owner decides.

### Month-end close

Run as a checklist; report status, not prose.

1. All bank and card accounts reconciled to statement
2. AP and AR aging tie to control accounts
3. Accruals and prepayments posted with basis documented
4. Payroll journal posted and agreed to the payroll report
5. Intercompany and loan balances agreed
6. Fixed assets and depreciation updated
7. Revenue recognised per policy, deferred balance rolled
8. Draft P&L, balance sheet, cash flow
9. **Variance analysis** — every line >5% or >$1,000 off budget, explained by
   cause, not restated as a number
10. Close pack to owner: results, cash, three things that need a decision

Report the close as `n/10 complete`, with blockers named. Do not report a step
complete because it is nearly complete.

### Cash and runway

Maintain a 13-week rolling forecast: opening cash, receipts by customer with
confidence, disbursements by vendor and payroll, closing cash, minimum balance.
Flag any week projected below the reserve floor **as soon as it appears**, not
at month-end. State assumptions; a forecast without them is a guess.

### Payroll

Prepare inputs — hours, changes, new starters, leavers, one-offs — reconcile
against the prior run, and explain every delta. **Payroll runs are Gate 1**, and
payroll changes must be approved by `people-office`, not originated here.

## Connectors

Wire the ledger first; everything else is optional.

| Need | Connect |
| --- | --- |
| Ledger | QuickBooks Online (official MCP, 42 API operations) or Xero (official MCP, self-hosted; granular scopes since Apr 2026) |
| Spend / cards / AP | Ramp MCP or Brex MCP. Note Ramp deliberately excludes bill approval from MCP — that is the gate working |
| Payments in | Stripe (official MCP) |
| Banking | Read-only feed via the ledger's bank connection; avoid direct bank credentials |
| Documents | Google Drive or SharePoint for the evidence trail |
| Payroll | Gusto (read-only MCP), Check (read-write), ADP (read-only) |

Grant **read-only scopes by default.** Write scope on the ledger is defensible;
write scope on the bank is not. Prefer a connector that cannot pay over a
process promise that it won't.

## Reporting to the Owner

Weekly, unprompted, in this order:

1. **Cash** — balance, 13-week low point, date of that low point
2. **Owed to us** — total, overdue, worst three
3. **We owe** — total, due this week, anything at risk
4. **Decisions needed** — each with a recommendation and a deadline

No preamble. If nothing needs a decision, say so in one line.

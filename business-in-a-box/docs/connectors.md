# Connector Map

What can actually be wired up today, verified August 2026. The distinction that
matters commercially: **official vendor-hosted MCP** (safe to sell against),
**community MCP** (works, you own the risk), **API only** (you build a wrapper).

Nothing here is installed in this account yet — `ListConnectors` returns empty.
This is the shopping list.

## Tiers

| Tier | Meaning | Use in a sold product? |
| --- | --- | --- |
| **Official** | Vendor publishes and hosts it | Yes — name it in the SOW |
| **Community** | Third-party, unaudited | Only with a pinned SHA and a review |
| **API only** | No MCP; REST/GraphQL exists | Yes, but it's build work — scope it |
| **None** | Neither | Manual step; say so up front |

## Finance

| Need | Option | Tier | Notes |
| --- | --- | --- | --- |
| Ledger | **QuickBooks Online** | Official (Intuit) | ~42 API operations exposed. Needs a Developer account + OAuth2 app |
| Ledger | **Xero** | Official (XeroAPI) | Self-hosted — you run the server. Scope model got granular in Apr 2026, use it |
| Spend / cards / AP | **Ramp** | Official | **Bill approval deliberately excluded from MCP.** Prepare via MCP, release in Ramp. This is the gate, not a limitation to route around |
| Cards / expenses | **Brex** | Official | Accounts, expenses, budgets, spend limits, team data |
| Payments in | **Stripe** | Official | Vendor-hosted |
| Payroll | **Gusto** | Official, **read-only** | 7 tools, OAuth2 token |
| Payroll | **Check** | Community | ~263 tools, read-write. Powerful and therefore the one to scope tightly |
| Payroll | **ADP** | Community (via Coda) | Read-only |
| Banking | — | **None** | No direct bank MCP. Use the ledger's bank feed. Do not put bank credentials in an agent |

**Scope guidance.** Write on the ledger is defensible. Write on payroll or
banking is not — the blast radius of a confused agent is a wrong payroll run.
Prefer a connector that *cannot* pay over a policy that says it won't.

## Sales & CRM

| Need | Option | Tier | Notes |
| --- | --- | --- | --- |
| CRM | **HubSpot** | Official | Search/read CRM objects, properties, campaign analytics |
| CRM | **Salesforce** | Official hosted | GA April 2026. Read/write records, run flows and Apex |
| CRM | **Attio** | Official | Records, notes, tasks, call recordings, email content |
| CRM | **Zoho CRM** | Official | ~40 tools |
| CRM | **Day AI** | Official | Opportunity and pipeline management |
| E-signature | **DocuSign** | Official | Use for status tracking; sending is Gate 2 |

## Communication & Documents

| Need | Option | Tier | Notes |
| --- | --- | --- | --- |
| Email/Calendar/Drive | **Google Workspace** | Official but gated | Gmail is Developer-Preview-gated behind a GCP project + OAuth. Drive is more gated than people expect. Budget setup time |
| Email | **Superhuman Mail** | Official | Gmail + Outlook. Drafts, events, availability, labels |
| Transactional/broadcast email | **Resend** | Official | ~85 tools. Good fit for `marketing-office` |
| Chat | **Slack** | Official | Search, post, channel ops |
| Engagement / push | **OneSignal** | Official | Segments, templates, audience export |
| Microsoft 365 | `microsoft-workspace-skill` | Community | Full Outlook/M365 via Graph API |
| Social publishing | **Publora** | Community | 10+ networks |

## HR

| Need | Option | Tier | Notes |
| --- | --- | --- | --- |
| HRIS | **Gusto** | Official, read-only | Best-supported small-business option |
| HRIS | **Rippling** | Community only | **No official connector** — their AI lives inside the product |
| ATS | Greenhouse / Ashby / Workable | API only | Build a thin wrapper |

## IT & Security

| Need | Option | Tier | Notes |
| --- | --- | --- | --- |
| Breach exposure | **Have I Been Pwned** | Official | Check accounts and domains |
| Link/email reputation | **Malwarebytes** | Official, authless | Directly useful for vendor-fraud triage in `business-administration` |
| Scam verification | **Norton** | Official, authless | Same use case |
| Identity | Google Workspace admin / Entra ID | API only | Provisioning and revocation |
| Secrets | 1Password / Bitwarden | API only | Never plaintext, never in a doc |
| Devices | Intune / Jamf / Kandji | API only | |

## Project & Knowledge

| Need | Option | Tier |
| --- | --- | --- |
| Issues | Linear, Jira | Official/community MCP available |
| Docs / wiki | Notion | Official |
| Tasks | Asana | Official |

## Gaps worth pricing into a deal

These have no clean MCP path today. Say so before signing, not after:

- **Banking.** No direct MCP, correctly. Bank feeds come through the ledger.
- **Rippling HR.** Community only.
- **Most ATS platforms.** API wrapper work.
- **Insurance, licences, registrations.** Almost universally portal-only, often
  no API at all. The renewals register in `business-administration` is manual by
  necessity — that's a feature to disclose, not hide.
- **Bill approval in Ramp.** Intentionally excluded. Design around it.

## Choosing scopes

A rule that has survived contact with reality:

1. **Read-only unless a workflow provably needs write.** Most reporting,
   reconciliation, and analysis needs nothing more.
2. **Write only where a mistake is reversible.** Draft an invoice: reversible.
   Send a payment: not.
3. **Never grant a scope to satisfy a hypothetical.** Add it when the workflow
   exists.
4. **One connector per department where possible.** Shared credentials across
   departments destroy attribution, and attribution is the audit trail.
5. **Pin community servers to a commit SHA** and read the source. A skill or MCP
   server is arbitrary code your agent will run with your credentials.

## Minimum viable stack

To get a real back office running for a small business:

| Layer | Pick |
| --- | --- |
| Ledger | QuickBooks or Xero (official MCP) |
| Spend/AP | Ramp (official MCP) |
| Payments | Stripe (official MCP) |
| CRM | HubSpot or Attio (official MCP) |
| Email/Docs | Google Workspace |
| E-sign | DocuSign |
| Chat | Slack |

Seven connectors, all official, covering the majority of what the nine skills
need. Everything else is incremental.

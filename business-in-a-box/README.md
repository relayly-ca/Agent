# Business in a Box

A back office that runs on agents. Nine Hermes skills covering the
administrative work every company has — finance, sales ops, support, HR, legal
and compliance, admin, marketing, IT — under a control plane that decides what
they may do without asking.

## The idea

Most "AI for business" products automate a task. This automates a **function**,
and then makes the function auditable, because that is the part a real business
actually needs before it will let software near its bank account.

The pitch is not "agents run your company." It is:

> Agents do the preparation. A human approves the four things that are
> irreversible. Everything either agent or human did is logged well enough to
> survive an audit.

That framing is what makes it sellable into regulated and money-handling
businesses instead of demo-only.

## What's in it

| Skill | Department |
| --- | --- |
| `company-os` | **Control plane** — gates, segregation of duties, audit, routing |
| `cfo-office` | Bookkeeping, AP/AR, close, cash forecast, payroll prep |
| `revenue-office` | Pipeline, CRM, proposals, renewals, forecast |
| `customer-operations` | Support queue, escalations, SLAs, refunds |
| `people-office` | Recruiting, onboarding/offboarding, HR records, payroll origination |
| `legal-compliance` | Contract review, obligations, filings calendar, data protection |
| `business-administration` | Vendors, procurement, documents, renewals, scheduling |
| `marketing-office` | Content, campaigns, brand, analytics |
| `it-data-office` | Access lifecycle, backups, security hygiene, reporting |

Load `company-os` first in every session. It sets the rules the others assume.

## The three design decisions

**1. Four gates.** Money out, binding commitments, external statements under the
company name, and regulatory filings are never autonomous. Agents draft, batch,
and recommend; a human releases. Vendors are converging on this independently —
Ramp's MCP connector deliberately excludes bill approval.

**2. Segregation of duties.** Departments are split along fraud-control lines,
not org-chart aesthetics. `business-administration` owns vendor creation
specifically so `cfo-office` — which prepares payments — cannot also invent the
payee. One generalist agent with every connector is a single point of
compromise; this is the reason not to build that.

**3. The licensed boundary.** Tax filings, audited accounts, legal advice, and
regulated submissions stay with the licensed human who signs them. Agents
produce the work product; the professional forms the judgement. Sell that as the
feature — regulated buyers aren't looking for something that files without them,
they want the ninety minutes before signing to take nine.

## Install

```bash
./business-in-a-box/install.sh          # links into $HERMES_HOME/skills
hermes
> load company-os and cfo-office, then set up my authority matrix
```

The first session should be the setup interview in
[`docs/deployment.md`](docs/deployment.md) — the authority matrix, the approval
limits, and the connector inventory are what turn this from a document into a
working back office.

## Docs

- [`docs/connectors.md`](docs/connectors.md) — the integration map: what has an
  official MCP server today, what's community-only, what has no MCP and needs
  an API wrapper, and which scopes to grant
- [`docs/deployment.md`](docs/deployment.md) — setup interview, rollout order,
  cron schedule, what to automate first
- [`docs/verticals.md`](docs/verticals.md) — how to extend to an industry, with
  customs brokerage / freight forwarding as the worked example
- [`docs/commercial.md`](docs/commercial.md) — packaging, pricing shape, and the
  liability posture to sell this without taking on risk you can't carry

## Status

The nine skills and the control model are complete and installable. What is
**not** built yet: the audit-log store (currently a convention, should be an
append-only file or table), connector credential management, and any vertical
pack. `docs/verticals.md` specifies the customs-brokerage pack rather than
shipping it — that's the next build, per the "general first, drill down after"
sequence.

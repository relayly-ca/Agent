# Commercial Notes

Packaging, pricing shape, and the liability posture. Written to be argued with —
these are starting positions, not conclusions.

## What is actually being sold

Not "AI agents for your business." That's a category, not a product, and it
prices like a category — badly.

What's defensible here is narrower and better:

> A back office that prepares everything and stops at the four things that are
> irreversible, with an audit trail good enough to hand an auditor.

The controls **are** the product. Anyone can wire an LLM to QuickBooks in an
afternoon. What they cannot do in an afternoon is a segregation-of-duties model,
a defensible approval matrix, and a licensed-work boundary that a compliance
officer will sign off. That's the moat, such as it is, and it's a real one
because it's tedious rather than clever.

## Packaging

Three tiers that map to the rollout phases in `deployment.md`:

| Tier | Contents | Who |
| --- | --- | --- |
| **Visibility** | Read-only across ledger, CRM, docs. Reporting, reconciliation, renewals register, deadline tracking. No write anywhere | Anyone. Low trust required, fast to deploy, immediately useful |
| **Operations** | Adds draft/prepare: AP runs prepared, invoices raised, support drafted, CRM maintained. All gates enforced | The core product |
| **Vertical** | Adds an industry pack — the domain unit of work, its documents, its regulator | Higher price, narrower market, much stickier |

Visibility tier is the wedge. It requires almost no trust, deploys in days, and
finds money (unused subscriptions, missed renewals, aged receivables) in the
first week. That finding is what earns write access.

## Pricing shape

Per-seat pricing is wrong here — the whole pitch is that it replaces seat-hours.
Pricing per seat means the better it works, the less you earn.

Better anchors:

- **Per department activated**, monthly. Maps to value, scales with adoption,
  easy to explain.
- **Per transaction volume** for finance-heavy deployments — bills processed,
  invoices raised, shipments filed.
- **Setup fee that is real.** The setup interview, connector wiring, and
  authority matrix are genuine consulting work. Charging nothing for it attracts
  customers who won't do the interview, and those deployments fail.

The customer's alternative is a bookkeeper, an admin, or an ops coordinator.
Price against that, not against software.

## The liability posture

This is where an agent business gets itself into trouble. Be deliberate.

**What to state plainly in the contract:**

1. **The system prepares; the customer approves.** Every gate is theirs. You are
   not a decision-maker and the product is architected so you cannot be.
2. **No licensed advice is provided.** Not tax, legal, medical, or regulated
   filing advice. The customer's licensed professional signs. This is not
   boilerplate — it is enforced by the gate design, which is why you can say it
   credibly.
3. **Output requires review.** Especially anything financial or regulatory.
4. **Connector scope is the customer's decision**, documented at setup, with the
   read-only recommendation on record.
5. **Liability capped at fees paid.** An agent with write access to a ledger can
   in principle cause loss well beyond your revenue. Uncapped liability here is
   not survivable.

**What not to do:**

- Do not market autonomy you deliberately prevented. "Fully autonomous finance"
  contradicts your own gates and hands a plaintiff the quote.
- Do not offer accuracy guarantees on extraction or classification. Offer a
  process guarantee — every item is flagged, cited, and reviewable.
- Do not accept custody of customer funds or credentials you don't need. The
  moment you hold bank credentials you're a different, more regulated business.
- Do not sell into a licensed vertical without reading that licence's
  supervision rule. `verticals.md` works one example; every vertical has one.

Get an actual lawyer to paper this. Everything above is the shape of the
argument, not the argument.

## Objections you will hear

**"What if it makes a mistake?"** — It will. The design assumes it. Show them
the gates: the four irreversible action classes it cannot take. Then show the
audit log. This objection is where the controls stop being overhead and start
being the sale.

**"Can it just pay the bills?"** — No, and explain why that's deliberate.
Point at Ramp excluding bill approval from its own MCP connector. When the
vendors building this are drawing the same line, it stops sounding like a
limitation.

**"We already have QuickBooks/HubSpot AI."** — Those are assistants inside one
tool. This is a function that works across tools, with controls between them.
The cross-system reconciliation is the part no single vendor can do.

**"Our data is sensitive."** — Read-only tier, self-hosted Hermes, scoped
connectors, no data leaves their infrastructure except to the model provider.
Be precise about that last part rather than glossing it.

**"Who's accountable?"** — They are, for approvals. You are, for the system
behaving as specified. That split is why the gates exist and it's a clean answer.

## What to build before selling

Honest gaps, in priority order:

1. **The audit log as a real store.** Currently a convention. Insert-only
   Postgres or SQLite, outside the agent's writable path. Non-negotiable for a
   regulated buyer — it is the first thing their compliance function asks for.
2. **Connector credential management.** Per-customer, scoped, rotatable, never in
   a config file.
3. **The authority matrix as enforced config**, not a memory entry. Right now a
   sufficiently persuasive conversation could talk an agent past its own limits.
   That's the most serious weakness in the current design and it should be
   structural, not behavioural.
4. **A reference deployment.** One real business, running for a quarter, with
   the audit log as evidence. Worth more than any deck.

Item 3 deserves emphasis: everything in `company-os` is currently instructions
to a model. Instructions are persuadable. Before this handles real money for
someone else, the gates need to live somewhere the agent cannot argue with —
a config file it reads but cannot write, or better, a tool it simply doesn't
have.

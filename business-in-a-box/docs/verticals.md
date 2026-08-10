# Extending to an Industry

The nine departments are horizontal — every company has them. A vertical pack
adds the domain layer on top: the industry's documents, its regulator, its
systems, and the specific places a human must stay in the loop.

## The method

For any industry, answer six questions. They determine the whole pack.

1. **What is the unit of work?** A shipment, a matter, a job, a patient visit,
   a policy. Everything else hangs off it.
2. **What documents define it?** These become extraction targets and the
   evidence trail.
3. **Who regulates it, and what is filed?** Filings are Gate 4 by default.
4. **What licence is required, and for which decisions specifically?** This is
   the boundary. Get it exactly right or the product is unsellable.
5. **What systems already exist?** Verticals almost always have an incumbent
   platform. Integrate; do not attempt to replace it.
6. **Where does money move, and on whose behalf?** Handling client funds raises
   the control requirement sharply.

Then: add a `<industry>-operations` skill defining the unit of work and its
workflow, extend `legal-compliance` with the regulator's calendar, extend
`cfo-office` if there is client money, and write the licensed-decision boundary
into `company-os` as a hard gate.

## Worked example — customs brokerage / freight forwarding

Anchoring on this one because it is unusually well-suited: document-heavy,
deadline-driven, high-volume, and with a bright regulatory line that makes the
human-in-the-loop design obvious rather than something you have to justify.

### The regulatory boundary — get this right first

US customs brokerage is a **licensed profession**. Under 19 CFR 111.28 a
licensed broker must exercise *responsible supervision and control* over all
customs business. In practice: **final decisions on tariff classification,
valuation, duty determination, and what gets filed cannot rest on automation
output.** A licensed broker decides and is accountable.

This is not a limitation to work around. It is the product:

> The agent assembles the entry, classifies with cited precedent, flags every
> uncertainty, and presents a review-ready package. The licensed broker reviews
> and files. What took forty minutes takes six.

Anyone selling "AI files your customs entries" is selling a licence violation.
Selling "AI prepares, your licensed broker reviews faster" is selling a
productivity tool to a firm whose constraint is licensed-broker hours. The
second is a better business anyway — you're selling into the bottleneck.

The same shape applies to freight forwarding's adjacent regulated roles: FMC
licensing for OTIs/NVOCCs, IATA accreditation for air.

### Unit of work

The **shipment file** — one per consignment, from booking to delivery and
post-entry. Every document, message, milestone, and cost attaches to it.

### The documents

Extraction targets, roughly in order of value:

| Document | Carries |
| --- | --- |
| Commercial invoice | Value, currency, Incoterms, parties, goods description |
| Packing list | Pieces, weight, dimensions, marks |
| Bill of lading / air waybill | Carrier, vessel/flight, ports, container, terms |
| Certificate of origin | Origin claim, preference eligibility |
| ISF (10+2) filing data | Importer security filing elements |
| Entry summary (CBP 7501) | Classification, value, duty, fees |
| Arrival notice | ETA, terminal, free time |
| Delivery order | Release authority |
| Proof of delivery | Completion |

Cross-checking these against each other is where most of the value sits.
Invoice value disagreeing with the BOL description, or an origin claim
unsupported by the certificate, is exactly the kind of finding that costs money
when missed and is tedious for a human to catch at volume.

### Deadlines — the real driver

Most of the pain in this industry is timing, and timing is what agents handle
well.

| Deadline | Window |
| --- | --- |
| ISF filing | 24h before vessel loading at origin |
| Entry filing | Before or on arrival |
| Entry summary + duty | Within 10 working days of release |
| Free time / demurrage | Per terminal, typically 3–5 days after discharge |
| Detention | Per carrier, after container leaves terminal |
| ACH duty payment | Statement-driven |
| Post-summary correction | Within the liquidation window |
| Protest | 180 days from liquidation |

Demurrage and detention accrue daily and are almost entirely preventable with
attention. A department that watches free-time clocks across every open file and
escalates at 48 hours pays for itself immediately, and requires no licensed
judgement at all — it is pure vigilance.

**Start a vertical pack here.** Not at classification.

### Systems

| Layer | Reality |
| --- | --- |
| Filing to CBP | **ABI** into **ACE** — ~96% of import filings. Software must be CBP-certified (Magaya/Acelynk, MIC, CustomsCity, Strix). You do not build this; you integrate |
| Forwarding platform | **CargoWise** dominant; Magaya, Descartes in the mid-market. Integrate, don't replace |
| Container visibility | **Vizion** (API-native, normalised carrier/terminal events), **project44** (enterprise, ~700 ports, AIS + EDI) |
| Rates | Freightos and carrier APIs |
| EDI | X12 300/301/315/214, EDIFACT IFTMIN/IFTSTA — still how carriers actually talk |

The CBP-certified filing software is a hard boundary: transmission to ACE goes
through a certified vendor, and that vendor's software is where the licensed
broker acts. The agent layer sits *before* it, preparing.

### Pack shape

Add to the nine horizontals:

- **`customs-operations`** — shipment file lifecycle, document extraction and
  cross-validation, deadline clocks, exception queue. Classification support
  produces *candidates with cited precedent and a confidence statement*, never a
  decision.
- **`freight-operations`** — bookings, carrier milestones, demurrage/detention
  watch, exception escalation, POD chase.
- **`legal-compliance` extension** — CBP calendar, licence and bond renewals,
  denied-party screening, recordkeeping (5 years from entry).
- **`cfo-office` extension** — duty disbursement and client-funds handling,
  which is a materially higher control bar than ordinary AP.
- **`company-os` extension** — hard gate: *no filing, classification, or
  valuation decision is final without licensed broker sign-off, recorded with
  the broker's identity and timestamp.*

### Where the money is, honestly

Ranked by value delivered per unit of build effort:

1. **Demurrage and detention prevention.** No licence needed, immediately
   measurable, customers feel it.
2. **Document extraction and cross-validation.** High volume, mechanical, catches
   real errors.
3. **Deadline management across open files.** Pure vigilance.
4. **Classification support with cited precedent.** Genuinely valuable, but it is
   *support* — and the moment you describe it as anything else, you have a
   regulatory problem.
5. **Client status communication.** "Where is my container" consumes enormous
   staff time and is fully answerable from tracking APIs.

Note that four of the five need no licensed judgement at all. The pack is
sellable without ever touching the regulated decision.

## Other verticals, sketched

Same method, different answers:

| Industry | Unit of work | Licensed boundary | Incumbent system |
| --- | --- | --- | --- |
| Accounting practice | Client engagement | Signed accounts, tax filings | Xero/QBO, practice mgmt |
| Law firm | Matter | All advice; client funds are heavily regulated | Clio, practice mgmt |
| Medical clinic | Patient encounter | Diagnosis, prescription; PHI rules dominate | EHR |
| Construction / trades | Job | Certifications, building control sign-off | Job mgmt, accounting |
| Insurance brokerage | Policy | Advice, placement; client money rules | AMS |
| Recruitment agency | Placement | Right-to-work checks | ATS/CRM |
| Property management | Tenancy | Deposit handling, safety certificates | PMS |

The pattern repeats: the licensed decision is small, the administrative work
around it is enormous, and the administrative work is what you automate.

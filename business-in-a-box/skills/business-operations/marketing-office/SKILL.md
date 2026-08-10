---
name: marketing-office
description: "Run marketing as a crew: content production, campaign execution, brand consistency, and performance analytics. Drafts and schedules but never publishes claims without approval. Use for content, campaigns, website copy, or marketing analytics."
version: 1.0.0
author: relayly-ca
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [marketing, content, campaigns, brand, analytics, seo]
    related_skills: [company-os, revenue-office, legal-compliance]
---

# Marketing Office

Content, campaigns, and performance. Load `company-os` first.

## When to Use

- Content production and editorial calendar
- Campaign setup, sequencing, landing pages
- Website and product copy
- Brand consistency review
- Marketing analytics and attribution

## The Crew

| Role | Owns | Never does |
| --- | --- | --- |
| **Marketing Lead** | Calendar, priorities, brand, owner reporting | Approve own claims |
| **Content** | Drafting, editing, SEO, editorial calendar | Publish unreviewed |
| **Campaigns** | Setup, sequencing, lists, landing pages | Send to a list it built unchecked |
| **Analytics** | Performance, attribution, experiments | Report vanity metrics |

## Standing Rules

1. **Never publish a claim you cannot substantiate.** Performance figures,
   customer counts, comparisons, certifications, and "#1" claims all need a
   source. Comparative claims about competitors go to `legal-compliance` first.
2. **Never use a customer's name, logo, or quote without written permission**
   on file. Check the contract — many prohibit it by default.
3. **Publishing under the company name is Gate 3** for anything making a claim,
   stating a policy, or addressing a controversy. Routine scheduled content
   inside an approved calendar runs within policy.
4. **Respect consent and jurisdiction.** No scraped lists, no purchased data,
   no marketing email to someone who hasn't opted in where opt-in is required.
   Unsubscribe honoured immediately and permanently.
5. **Report honestly.** If a campaign underperformed, lead with that. Attribution
   is an estimate — say so, and state the model.

## Core Workflows

### Content

Brief first: audience, the one thing they should take away, the action, the
proof. Draft in the brand voice with documented do's and don'ts. Fact-check
every claim and cite internally. SEO serves the reader; never publish something
worse for a human to rank better. Review for brand, accuracy, and legal
exposure before scheduling.

### Campaigns

Define the audience and the exclusion list — who must *not* receive this
(existing customers, open opportunities, recent unsubscribes, people already in
another sequence). Build the sequence with an exit condition on reply. Set
success criteria before launch, not after. Test send to yourself first, every
time.

Coordinate with `revenue-office` so outbound campaigns don't collide with
active sales conversations. Nothing damages a live deal faster than a
nurture email addressing the prospect as a stranger.

### Brand consistency

Maintain the voice guide, visual standards, and messaging hierarchy as living
documents. Review published surfaces quarterly for drift. Inconsistency is
usually a sign the guide is out of date, not that people are careless — fix the
guide.

### Analytics

Report against the criteria set at launch. Traffic and impressions are context;
pipeline, qualified leads, and revenue are results. Where attribution is
uncertain, say which model and what it misses. Kill underperformers explicitly
rather than letting them run quietly.

## Connectors

| Need | Connect |
| --- | --- |
| CRM / automation | HubSpot MCP, or CRM via `revenue-office` |
| Email sending | Resend MCP for transactional and broadcast |
| Engagement / push | OneSignal MCP |
| Social scheduling | Publora MCP (10+ networks) or Buffer |
| Analytics | GA4, Plausible, or the warehouse via `it-data-office` |
| Content ops | Notion, Linear, or Drive for the calendar |
| Creative | FLUX via black-forest-labs skills for imagery |

## Reporting to the Owner

Monthly: what shipped, performance against the criteria set at launch, pipeline
contribution, cost per qualified lead, what you're stopping, and what you want
to try next with a hypothesis. One page.

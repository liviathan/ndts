---
id: ST-01-diagnose
title: 'Stage record: Diagnose (v0.1)'
block: chain
status: known
owner: NDTS maintainer
stage: diagnose
authoring: ai
last_reviewed: '2026-12-03'
started: '2026-12-03'
ended: ''
release_tag: v0.1.0
---

## What v0.1 is

v0.1 opens the **Diagnose** stage of the open strategy. It restructures the November 2026 draft of the National Digital Transformation Strategy (draft v3, not published) into a transformation Canvas: a Frame, twelve blocks, a decision register and this stage record.

Every file in v0.1 was **drafted by AI** from that draft (`authoring: ai`) and is **pending verification** (`verification: pending`). Nothing here has yet been checked by a person against its sources.

## Evidence that fed this stage

- The 2026 draft strategy (v3) and the sources it cites, listed in `src/evidence/sources.yml`. All are unverified.
- No new evidence has been collected yet.

## How the draft's statements were mapped

| Draft label | v0.1 status |
| --- | --- |
| Established fact (with source) | `known`, pending verification |
| Proposal | `decided` (a choice of the strategy, not yet adopted by Government), or an operation |
| Target | `assumed` (provisional) or `decided` (the firm targets CM-1 to CM-8) |
| To be confirmed | `unknown`, with an owner and a due date |

## Delta from the draft (v3) to v0.1

### Contradictions found in the draft

| Item | In the draft | v0.1 handling |
| --- | --- | --- |
| Critical sites on solar plus storage | Executive summary: 55% (2035), 70% (2040). Annex A and phase plan: 80% (2029–2030), 100% (2035) | Annex A used; flagged in `AR-critical-sites-target-conflict` |
| Phase 1 cost envelope | Shown in the executive summary (USD 350–638 m); section 10.8 says it is not published | Recorded as unknown (`RC-h1-cost-envelope`) |
| Number of firm targets | "Seven firm targets" in one place; eight listed (CM-1 to CM-8) in another | All eight kept (`AR-firm-targets-without-instruments`) |
| Guaranteed floor | "To be backed by law (Annex B)"; the instrument listed is "none yet" | Flagged in `AR-firm-targets-without-instruments` |
| Cybersecurity score | "3.4 out of 10" on an index that does not use a 10-point scale | Source flagged for checking (`CS-cybersecurity-rankings`) |
| Digital-sector jobs baseline | 23,000, with no source | Changed from fact to `assumed` (`CS-digital-sector-jobs`) |

### Gaps the Canvas method exposes

- **Targets had one level.** v0.1 adds a full potential and a floor where the draft gives a range or an early-warning threshold. Elsewhere the floor is marked "to be set at the Design stage".
- **No stops.** The draft stops little apart from a procurement freeze and legacy retirement. v0.1 adds the retirement of the 2023–2028 project list (`OP-retire-project-list`) for decision.
- **No stakeholder stances.** Every stakeholder's current stance is `unknown` (`OP-stakeholder-mapping`).
- **No people-transition analysis.** v0.1 drafts one for 13 groups (`people/people-transition/`). The richest gaps are ministry digital units, front-line staff and legal drafters.
- **No reference-class check** of the Phase 1 calendar and costs (`OP-reference-class-check`, `RC-absorptive-capacity`).
- **Change load not measured.** 12–13 legal instruments and Platform Core fall in the 2027 election period (`CO-legal-instrument-load`, `AR-platform-core-timing`).
- **No retirement of temporary structures** (`SU-retire-temporary-structures`).
- **Untested design assumption:** that trust in mobile money carries over to government services (`AR-mobile-money-trust-transfers`).

### Frame

First recorded in v0.1: mixed challenge, uncertain domain, high change load, horizon 2027–2040, costly-to-irreversible main moves (`FR-national`).

## Exit criteria for Diagnose (proposed)

The stage closes when:

1. Every `known` claim is verified against its source (`verification: verified`), or downgraded.
2. Owners have confirmed or corrected the contradictions listed above.
3. The baseline survey is designed and the stakeholder mapping is done.
4. Every `unknown` that a Design decision depends on has an owner and a date.
5. The Frame has been reviewed by people other than the maintainer.

**Readiness at v0.1:** 0 of 5 criteria met.

## Gate decision

Not yet taken.

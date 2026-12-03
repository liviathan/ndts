---
id: CO-electricity
title: Unreliable and limited electricity
block: constraints
status: known
evidence: moderate
verification: pending
owner: Ministry of Energy
firmness: rigid
role: blocking
blocks: [TS-guaranteed-floor, TS-critical-sites-power, TS-internet-use]
sources: [wb-wdi-electricity]
depends_on: [CS-electricity-access]
authoring: ai
last_reviewed: '2026-12-03'
---

**Rigid in the short term.** Only about 36% of people have electricity, and the grid is unreliable. This strategy cannot change national access within its first phase.

**Response.** Separate the two problems. Power the platform's own critical sites and the assisted service points independently, whatever happens to JIRAMA reform (`OP-power-mandate`, `OP-microgrid-pilots`, `OP-powered-service-points`). Support the Energy ministry's reform without claiming its results.

**Rule.** No service is scaled to a site before the site meets the minimum power standard (`DEC-0013-power-before-expansion`).

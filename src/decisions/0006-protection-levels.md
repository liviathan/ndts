---
id: DEC-0006-protection-levels
title: Three levels of protection and a definition of sovereign cloud
block: decisions
status: decided
evidence: weak
verification: pending
owner: Digital Transformation Authority (proposed)
date: '2026-11-30'
depends_on: []
authoring: ai
last_reviewed: '2026-12-03'
---

> **Status of adoption:** proposed in the 2026 draft strategy. Not yet adopted by the Government. Becomes binding only through the instrument named under Consequences.

## Context

Some systems must never be controlled from outside Madagascar.

## Options considered

Uniform rules for all systems; or graded protection.

## Decision

Graded protection:
- **Level 1, nationally critical** (identity and biometric databases, signature roots and keys, national login and payment credentials, Command Centre administration):
  - Malagasy custody;
  - no foreign administrator rights or keys;
  - source code in escrow;
  - annual independent audits;
  - data hosted in Madagascar.
- **Level 2, critical** (sovereign cloud, backbone, security tools, microgrid controls, core network):
  - two evaluated suppliers;
  - an exit plan and share limits;
  - audits;
  - logged remote access.
- **Level 3:** standard open purchasing.

**Sovereign cloud** means Malagasy jurisdiction and law, Malagasy-controlled keys, and no foreign administrator access without legal authorisation. It may be hosted in an audited partner facility, except for Level 1 data.

## Consequences

In-country hosting of Level 1 data has no legal instrument yet (`AR-firm-targets-without-instruments`).

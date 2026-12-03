---
id: DEC-0021-canvas-structure
title: Restructure the strategy as an open transformation Canvas
block: decisions
status: decided
evidence: weak
verification: pending
owner: NDTS maintainer
date: '2026-12-03'
depends_on: []
authoring: ai
last_reviewed: '2026-12-03'
---

## Context

The 2026 draft (v3) was a single document. It mixed facts, proposals, targets and open questions in prose. Its numbers were hard to trace to their sources, and its changes were hard to review.

## Options considered

1. Keep a single document and revise it.
2. **Restructure the content as a Canvas:** a Frame, twelve blocks, a Canvas Chain, and a status on every claim. Keep it in an open repository under CC BY 4.0, and compile the reader's document from it.

## Decision

Option 2, for v0.1. Every claim carries a status (known, assumed, decided, unknown) and is marked AI-drafted and pending verification until a person checks it.

## Consequences

- The reader's document is regenerated from `src/`.
- Contradictions and gaps in the draft are recorded openly instead of being smoothed over (`src/chain/01-diagnose.md`).
- Reviewers can propose changes claim by claim.

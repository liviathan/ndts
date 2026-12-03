---
id: DEC-0003-national-digital-platform
title: Five shared building blocks (the Malagasy Stack)
block: decisions
status: decided
evidence: weak
verification: pending
owner: Digital Transformation Authority (proposed)
date: '2026-11-30'
depends_on: []
authoring: ai-assisted
last_reviewed: '2026-12-03'
---

> **Status of adoption:** proposed in the 2026 draft strategy. Not yet adopted by the Government. Becomes binding only through the instrument named under Consequences.

## Context

Each service otherwise rebuilds identity, payments and data lookup.

## Options considered

Build per service; buy a vendor suite; or build a small set of shared blocks.

## Decision

Five shared building blocks, owned by the State, run by the Authority and governed by law:
1. **Digital identity**, with three levels of checking: an ID number plus a one-time code sent to the phone; a credential tied to the user's device; and a fingerprint or face match that detects fake samples.
2. **Data exchange** (Rahaka). Registries stay with their owners.
3. **Payment links** to mobile money, banks and agents. No State payment switch; the Central Bank regulates.
4. **An open catalogue of connection points (APIs).**
5. **A monitoring centre** (Government Command Centre), which watches platform health, never citizens' content.

The platform sits in layers: services, building blocks, standards and rules, infrastructure. Any service, supplier or standard can be replaced without rebuilding the rest.

## Why

Without shared building blocks, every new service has to solve the same problems again: who is this person, how do they pay, what does the State already know about them. Each ministry then builds its own answer. That is how the country ended up with systems that do not talk to each other. Buying one vendor's complete suite avoids the rebuilding but ties the State to one supplier's product, prices and timetable.

Five blocks were chosen because almost every service needs them, and because they are the parts where duplication costs most. Identity, data exchange and payments are what citizens experience. The open catalogue is what lets others build. The monitoring centre is what lets everyone see whether it works.

The blocks are kept small and the platform is built in layers for the same reason: any one service, supplier or standard can then be replaced without rebuilding the rest. The boundaries are deliberate. Registries stay with the ministries that own them, the Central Bank keeps payment regulation, and the monitoring centre watches the health of the platform, never what citizens say or do.

Splitting delivery into Platform Core and Platform Full gives two dates that can be checked by clear tests, instead of one distant promise.

## Consequences

Two verifiable stages: Platform Core (Q4 2027) and Platform Full (Q4 2028).

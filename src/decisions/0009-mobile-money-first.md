---
id: DEC-0009-mobile-money-first
title: Design for mobile money and basic phones first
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

Only about 35% have a smartphone. Over 10 million people use mobile money, which is trusted more than government services.

## Options considered

App-first design; or a channel order matched to how people actually connect.

## Decision

Design services first for the mobile-money user, through USSD, text messages, agents and light apps. Richer smartphone experiences are added on top. Every essential service has at least one usable channel. Not every service must work on a basic phone. Five deployment tiers set the channels by area.

## Why

Designing first for the smartphone would design for a minority. About one person in three owns one, and most people covered by 4G do not use mobile internet. Mobile money, by contrast, has over 10 million accounts and works on any phone through simple menus. It is already more trusted and more used than any government digital service. Starting where people already are is cheaper and reaches more of them.

The rule is not that every service must work on a basic phone; some cannot. It is that every essential service must have at least one channel a person can actually use: a phone menu, a text message, an agent or a counter. Richer apps are added on top for those who can use them. The five deployment tiers apply this to geography, so that a remote commune is not served the same way as the capital.

## Consequences

Some design ambition is given up in the early years. Rests on an untested assumption (`AR-mobile-money-trust-transfers`).

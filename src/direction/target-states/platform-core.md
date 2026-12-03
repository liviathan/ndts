---
id: TS-platform-core
title: Platform Core accepted
block: target-states
status: assumed
evidence: weak
verification: pending
owner: Digital Transformation Authority (proposed), Platform Operations
due: '2027-12-31'
baseline: Rahaka operational; ID register exists; no catalogue, trust root or command centre
full_potential: Ten tests passed by Q4 2027 with five flagship services on secure login
committed: Ten acceptance tests passed by Q4 2027
floor: Tests 1 (data exchange), 2 (identity), 6 (security) and 9 (handover) passed by Q2 2028
definition_of_done: The ten tests below are passed and independently checked.
metrics: [MT-indicator-set]
sources: []
depends_on: [DEC-0003-national-digital-platform, AR-platform-core-timing]
authoring: ai
last_reviewed: '2026-12-03'
---

The ten acceptance tests:

1. **Data exchange.** Rahaka runs across two core sites and survives a site-failure drill, with at least 15 agencies and 30 services connected. The counts are to be confirmed.
2. **Identity.** Secure login is live for at least three flagship services, the third check level is piloted, and citizens can see who has looked at their data.
3. **Open connections.** A first catalogue lists at least 20 documented connection points, with a live external gateway.
4. **Digital signatures.** A national trust root exists under strict custody, with time-stamping and certificate checking.
5. **Monitoring.** The Command Centre shows the status of services, infrastructure, power and security, and a public dashboard is live.
6. **Security.** An independent attack test leaves no open critical weakness, and the design of the security operations centre is approved.
7. **Power.** The first microgrid passes a four-hour island test.
8. **Disaster recovery.** A tested recovery plan exists, and the decision on the recovery site is signed.
9. **Handover.** Operating records are handed to at least three Authority staff per component.
10. **Transparency.** A public log of changes and access is running.

The Q4 2027 date is very tight. The Authority would only be decreed in Q1 2027, and the flagship services are selected in Q3 2027 (`AR-platform-core-timing`). The floor is a v0.1 proposal.

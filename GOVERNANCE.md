# Governance

This is an open strategy. Anyone may propose a change. A small group of maintainers is accountable for what is merged and released.

## Roles

| Role | Responsibility |
| --- | --- |
| **Maintainers** | Review and merge pull requests, keep the build working, enforce the Code of Conduct. |
| **Block owners** | Maintainers or trusted contributors who answer for one Canvas block or one pillar Canvas: its accuracy, open unknowns and reviews. |
| **Sponsor** | The person or body with the mandate to adopt the strategy. They decide at stage gates. Until an official sponsor exists, the maintainers act as an interim sponsor for releases. |
| **Contributors** | Anyone who opens an issue or pull request. |

## Maintainer

The current maintainer is **Liva Ramarolahy** <liva.ramarolahy@gmail.com>.

Any entity reviewing the strategy can contact the maintainer directly. This includes ministries, regulators, partners, civil society, researchers and journalists. Reviews can also be submitted as GitHub issues or pull requests.

The maintainer holds no official mandate. This open edition is a proposal to the Government of Madagascar and to the public. Adopting it is a decision for the Government.

Block owners will be listed in `.github/CODEOWNERS` once named.

## How decisions are made

- **Facts and evidence** (`known`) are merged after one maintainer checks that the cited source supports the claim.
- **Assumptions and unknowns** are merged after one maintainer checks that an owner (and, for unknowns, a date) is set.
- **Decisions** (`decided`) need a record in `src/decisions/` that explains the alternatives considered. Merging one needs two maintainers. If the maintainers disagree, the matter stays open as an issue until it is resolved; it is not settled by vote of whoever is present.

## Releases are stage gates

A tagged release (for example `v0.1.0`) closes a stage of the Canvas Chain:

1. The stage record in `src/chain/` is complete: what changed, why, and what triggered the move.
2. `make validate` passes.
3. `build/` has been regenerated from `src/` and reviewed.
4. The release PDF is built by CI and attached to the GitHub Release.

A release is cut when the exit criteria for the stage are met, not because a date has arrived.

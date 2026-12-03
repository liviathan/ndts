# src/ — the strategy's source of truth

Everything the published strategy says starts here, as small Markdown files with YAML front matter (see `schemas/frontmatter.schema.json`).

The tree follows the transformation Canvas:

| # | Folder | Question |
| --- | --- | --- |
| 0 | `frame/` | What kind of challenge is this? |
| **Direction** | | |
| 1 | `direction/current-state/` | Where do we stand, in measured terms? |
| 2 | `direction/target-states/` | Where are we going, and what is "done"? |
| 3 | `direction/value-beneficiaries/` | Who gains what, and who pays? |
| 4 | `direction/metrics-triggers/` | How will we know? |
| **Means** | | |
| 5 | `means/constraints/` | What limits movement? |
| 6 | `means/resources-capacity/` | What can we draw on, and how fast can people take in change? |
| 7 | `means/operations/` | What can actually be done? |
| 8 | `means/pathways/` | In what order, with what decision points? |
| **People & Durability** | | |
| 9 | `people/stakeholders-ownership/` | Which actors matter, and who answers for each result? |
| 10 | `people/people-transition/` | What must people do differently? |
| 11 | `people/assumptions-risks/` | What must be true? |
| 12 | `people/sustainment/` | How does it last? |

Cross-cutting folders:

| Folder | Holds |
| --- | --- |
| `portfolio/` | One lighter Canvas per pillar or programme, with the same 0–12 shape |
| `chain/` | The Canvas Chain: one record per stage, and what changed between stages |
| `decisions/` | Records of `decided` claims: context, options, choice, consequences |
| `evidence/` | `sources.yml` (every citable source) and `data/` (datasets) |
| `narrative/` | Reader aids, not claims: the method primer, the book's storyline, and the illustrative persona. Every persona event links by `depends_on` to the claim that makes it true |
| `glossary.md` | Terms and acronyms |
| `outline.yml` | The reader's document: which source files feed which chapter |

The reader's document is not organised like the Canvas. `outline.yml` maps sources to chapters, so the same fact can serve several chapters without being copied.

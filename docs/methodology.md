# Methodology

This strategy is written as a **transformation Canvas** rather than a classic policy document. This page explains the approach in brief. The repository applies it; contributors do not need any other material to take part.

## Why not a classic strategy document?

National digital strategies often fail in familiar ways:
- they describe outputs (systems, portals) rather than changes in how the State and citizens work;
- they treat confident statements as facts;
- they plan as if everything will go right;
- they are never revised as evidence arrives.

This structure is designed against those failures.

## The pieces

**The Frame** (`src/frame/`) says what kind of challenge we face before anyone decides what to do. Can specialists solve it with known methods (technical), or does it depend on people and institutions changing habits, roles and interests (adaptive)? How predictable are causes and effects? How much other change lands on the same people? Over what period does it play out, and can the big moves be undone?

**Twelve blocks in three bands:**

| Band | Blocks | In one line |
| --- | --- | --- |
| Direction | Current State, Target States, Value & Beneficiaries, Metrics & Triggers | Starting point, destination, benefit, measures |
| Means | Constraints, Resources & Capacity, Operations, Pathways | Obstacles, assets, actions, sequence |
| People & Durability | Stakeholders & Ownership, People Transition, Assumptions & Risks, Sustainment | Owners and stakeholders, the people affected, our bets, staying power |

The blocks are filled roughly in this order: reality and framing first, then direction, feasibility, people, uncertainty and, last, sustainment.

**Claim statuses.** Every file is `known`, `assumed`, `decided` or `unknown`. An open question that someone is responsible for answering by a set date is worth more than an assured sentence with nothing behind it. When evidence goes against an assumption, the strategy changes: we revise the plan, rethink the problem, or drop the work. Defending the original text is not an option.

**The Canvas Chain** (`src/chain/`). The strategy moves through stages: Diagnose, Design, Mobilize, Deliver, Embed. Each stage inherits what is still true and records what changed and why. Releases of this repository close stages.

**Portfolio** (`src/portfolio/`). Pillars and programmes get their own lighter Canvases. Reading them together shows where too much change lands on the same people, and which assumptions many pillars share.

## How this maps to files

See `src/README.md` for the folder map, `CONTRIBUTING.md` for the front-matter rules, and `compiler/README.md` for how the sources become the published document.

## Role of AI

AI drafts source files, compiles the reader's document and checks consistency. It does not decide. Every AI-drafted file is marked, every claim it states as known must cite a checkable source, and a person reviews it before merge.

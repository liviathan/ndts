# Changelog

Changes to the strategy are recorded per stage in `src/chain/`. This file records releases and repository changes.

## [0.1.0] - 2026-12-03

First version of the open strategy. Opens the Diagnose stage (see `src/chain/01-diagnose.md`).

### Added
- 243 source files in `src/`, drafted by AI from the November 2026 draft strategy (v3) and restructured as a transformation Canvas:
  - the Frame;
  - 31 Current State facts;
  - 18 targets;
  - 7 value streams;
  - 7 metrics and trigger sets plus `indicators.csv`;
  - 17 constraints;
  - 11 resources;
  - 50 operations;
  - 11 pathways;
  - 27 stakeholders;
  - 13 people-transition groups;
  - 20 assumptions and risks;
  - 8 sustainment mechanisms;
  - 21 decision records;
  - glossary;
  - 8 pillar folders.
- 26 sources in `src/evidence/sources.yml`, all unverified.
- The stage record lists contradictions found in the draft and gaps the Canvas exposes.
- Maintainer: Liva Ramarolahy <liva.ramarolahy@gmail.com>.

### Known limitations
- Every claim is `verification: pending`: no source has yet been opened and checked by a person.
- `build/` has not yet been compiled from these sources.


### Added
- Repository structure: Canvas-shaped `src/`, LLM compiler contract, AsciiDoc → PDF pipeline, validator, templates and contributor docs.
- Visual identity: Barlow Semi Condensed (body), Bricolage Grotesque (headings), Madagascar landscape palette, status badges, style specimen (`make specimen`).

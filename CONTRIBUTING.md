# Contributing

Thank you for helping build Madagascar's digital transformation strategy. You do not need to be a developer. If you can edit a text file, or open an issue on GitHub, you can contribute.

## Ways to contribute

- **Add evidence.** Bring a source, dataset or measurement that confirms, contradicts or refines a claim. Use the *New evidence* issue template, or add it to `src/evidence/`.
- **Challenge an assumption.** If you think an `assumed` claim is wrong, say why, and say what evidence would settle it.
- **Correct a fact.** Use the *Correction* issue template.
- **Write or improve a source file** in `src/` (see below).
- **Translate** (French, Malagasy). This will be organised under `i18n/`.

## Workflow

1. Fork the repository and create a branch.
2. Edit or add Markdown files under `src/`. Start from a file in `templates/`.
3. Run `make validate`.
4. Open a pull request and fill in the template.
5. A maintainer reviews it (see GOVERNANCE.md). After review, the LLM compilation in `build/` is regenerated in a separate pull request, so prose changes can be read as a diff.

Do not edit `build/` by hand except to fix compiler output. Regenerating it from `src/` overwrites manual edits.

## Source files

One file = one claim or one topic. Every file starts with YAML front matter:

```yaml
---
id: CS-energy-access        # unique, prefixed by block (see below)
title: Electricity access
block: current-state
status: known               # known | assumed | decided | unknown
evidence: strong            # strong | moderate | weak | none
owner: ""                   # required for assumed, unknown and target files
due: ""                     # required for unknown (YYYY-MM-DD)
sources: []                 # keys from src/evidence/sources.yml
depends_on: []              # ids of other source files
authoring: human            # human | ai | ai-assisted
last_reviewed: 2026-12-03
---
```

The full schema is in `schemas/frontmatter.schema.json`.

### The four statuses

| Status | Meaning |
| --- | --- |
| `known` | Backed by evidence or established fact. Cite it in `sources`. |
| `assumed` | We are acting on it, but the evidence is still thin. Needs an `owner`. |
| `decided` | A choice we have made on purpose, knowing some facts are still open. Link the record in `src/decisions/`. |
| `unknown` | We do not know and do not rely on it yet. Needs an `owner` and a `due` date. |

### Id prefixes

`FR` frame · `CS` current state · `TS` target states · `VB` value & beneficiaries · `MT` metrics & triggers · `CO` constraints · `RC` resources & capacity · `OP` operations · `PW` pathways · `SH` stakeholders & ownership · `PT` people transition · `AR` assumptions & risks · `SU` sustainment · `ST` stage record · `DEC` decision · `GL` glossary.

## AI-written content

AI may draft source files and compiles `build/`. The rules:

- Mark AI-drafted files `authoring: ai` or `authoring: ai-assisted`.
- A person reviews every AI-drafted file before it is merged and remains responsible for it.
- AI must not invent facts, figures or sources. A claim without a verifiable source is `assumed` or `unknown`, never `known`.
- See `AGENTS.md` for the full instructions given to AI agents.

## Style

Write in plain English for a general reader. Use short sentences. Define acronyms in `src/glossary.md`. Give numbers with their unit, date and source.

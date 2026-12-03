# National Digital Transformation Strategy — Madagascar (open source)

An open, community-maintained **National Digital Transformation Strategy (NDTS)** for Madagascar, written as source code.

The strategy is not kept as one large word-processor file. It is a set of small Markdown files, one claim or topic per file. Each file says how certain it is, where the evidence comes from and who owns it. An LLM "compiles" these sources into an AsciiDoc document, and Asciidoctor turns that into the PDF people read.

```
src/   (Markdown: facts, targets, decisions, evidence)  ── written by people and AI
  │  LLM compiles, following compiler/
  ▼
build/ (AsciiDoc: the reader's document)                 ── committed, reviewed as a diff
  │  asciidoctor-pdf (Docker)
  ▼
dist/  (PDF / HTML)                                      ── released, not committed
```

## How the strategy is structured

The sources follow a transformation **Canvas**:

- a **Frame** says what kind of challenge this is;
- twelve blocks in three bands describe it:
  - **Direction**: the starting point, the destination, the benefit and the measures;
  - **Means**: the obstacles, the assets, the actions and their sequence;
  - **People & Durability**: the institutions and people involved, the bets we are making and what keeps the change in place;
- a **Canvas Chain** records how the strategy changes from one stage to the next.

Every claim carries one of four statuses: **Known**, **Assumed**, **Decided** or **Unknown**. See [docs/methodology.md](docs/methodology.md).

## Repository map

| Path | What it holds |
| --- | --- |
| `src/` | Source of truth: the national Canvas, pillar Canvases, evidence, decisions |
| `compiler/` | Rules and prompts the LLM uses to turn `src/` into `build/` |
| `build/<lang>/` | Generated AsciiDoc (committed) |
| `dist/<lang>/` | Generated PDF/HTML (git-ignored, attached to releases) |
| `assets/` | Images, diagrams, PDF theme, fonts |
| `templates/` | Starter files for each kind of source file |
| `schemas/` | Front-matter schema |
| `tools/` | Validator and build helpers |
| `docs/` | Contributor documentation |
| `i18n/` | Translations (French, Malagasy) — planned |

## Quick start

Requirements: Python 3.10+ with PyYAML, Docker, make.

```sh
make validate   # check every source file's front matter and cross-links
make pdf        # render build/en/ndts.adoc to dist/en/ndts.pdf (Docker)
make html       # same, as HTML
```

## Contributing

Anyone can propose evidence, challenge an assumption or correct a fact. Start with [CONTRIBUTING.md](CONTRIBUTING.md). Everyone taking part is expected to follow the [Code of Conduct](CODE_OF_CONDUCT.md). [GOVERNANCE.md](GOVERNANCE.md) explains how decisions are made.

## Status and contact

**Version 0.1** (December 2026) opens the *Diagnose* stage. All content was drafted by AI from an earlier draft strategy, and is awaiting verification by people. See [CHANGELOG.md](CHANGELOG.md) and [src/chain/01-diagnose.md](src/chain/01-diagnose.md).

**Maintainer:** Liva Ramarolahy <liva.ramarolahy@gmail.com>. Any entity reviewing the strategy can contact the maintainer.

## Licence

- Strategy text, data we author and assets we author: [Creative Commons Attribution 4.0 International (CC BY 4.0)](LICENSE).
- Code (`tools/`, `compiler/`, `Makefile`, CI workflows, schemas): [MIT](LICENSE-CODE).
- Third-party data and images keep their own licences, as recorded next to them.

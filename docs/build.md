# Build guide

## Requirements

- Python 3.10+ with `pyyaml` (and, optionally, `jsonschema`): `pip install pyyaml jsonschema`
- Docker, for Asciidoctor PDF. No Ruby installation is needed.
- GNU make

## Commands

| Command | What it does |
| --- | --- |
| `make validate` | Checks all source files in `src/` |
| `make pdf` | `build/en/ndts.adoc` → `dist/en/ndts.pdf` |
| `make html` | `build/en/ndts.adoc` → `dist/en/ndts.html` |
| `make DOC_LANG=fr pdf` | Builds another language, once `build/fr/` exists |
| `make specimen` | Renders the style specimen to `dist/specimen.pdf` |
| `make fonts` | Downloads the fonts again (needs `pip install fonttools`) |
| `make clean` | Removes `dist/` |
| `make annexes` | Regenerates the data annexes (indicators, decisions, pillars, glossary, sources) |
| `make compile` | Prints the compile procedure (the LLM step is run by an agent following `compiler/README.md`) |

## Theme and fonts

- `assets/themes/ndts-theme.yml` is the asciidoctor-pdf theme. Reference: https://docs.asciidoctor.org/pdf-converter/latest/theme/
- Fonts: Barlow Semi Condensed (body) and Bricolage Grotesque (headings), both under the SIL Open Font License. See `assets/fonts/README.md`.
- Palette and type rules: `assets/themes/README.md`.

## Releases

Push a tag `v*` (for example `v0.1.0`). CI validates the sources, builds the PDF and attaches it to a GitHub Release.

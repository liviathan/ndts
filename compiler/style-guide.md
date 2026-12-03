# Style guide for the compiled document

## Voice

- Plain English for a general reader: a minister, a mayor, a civil servant, a journalist or a student.
- Short sentences. Active voice. One idea per paragraph.
- Concrete before abstract: say what changes for a citizen in a commune before describing the architecture.
- Neutral and factual about partners, institutions and past programmes.
- Spell out each acronym on first use in each chapter. Acronyms are in the glossary.

## Numbers

- Always give the unit, the year and the source: "about 36% of households had electricity in 2023 <<src-KEY>>".
- Round to the precision the source supports. Prefer a range to a falsely precise figure.
- Use ISO dates in tables (2027-06-30) and plain dates in prose (30 June 2027).

## Claim statuses in AsciiDoc

| Status | Rendering |
| --- | --- |
| known | plain text + citation (`[.status-known]#Known#` only where the status needs stressing, e.g. in tables) |
| assumed | `[.status-assumed]#Assumed#` before the sentence; name the owner if it matters |
| decided | `[.status-decided]#Decided#`, with a link to the decision in the register annex |
| unknown | `[.status-unknown]#Unknown#`, followed by "owner, due date" |

When a whole section rests on one status, use an admonition block instead (for example `[IMPORTANT]` for a critical assumption).

## Structure

- Level-1 sections (`==`) are chapters, matching `outline.yml`. Go no deeper than `====`.
- Put any table of more than 15 rows in an annex.
- Diagrams come from `assets/diagrams/` (rendered SVG), included with `image::`.

## Visual style

Colours and fonts are set in `assets/themes/ndts-theme.yml` and documented in `assets/themes/README.md`. Do not set colours or fonts inline in AsciiDoc: use roles and admonitions, so the theme stays the single source of style.

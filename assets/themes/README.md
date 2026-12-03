# Visual identity

`ndts-theme.yml` styles the PDF. `specimen.adoc` shows every styled element. Run `make specimen` and open `dist/specimen.pdf` after any change to the theme.

## Type

| Role | Font | Weights used |
| --- | --- | --- |
| Body, tables, captions, footer | **Barlow Semi Condensed** | Regular, Italic, Medium, SemiBold (as bold) |
| Headings, title page, admonition labels | **Bricolage Grotesque** | Bold (headings), ExtraBold (title and chapter titles) |
| Code | M+ 1mn (bundled with asciidoctor-pdf) | Regular |
| Fallback glyphs | Noto Sans, Noto Sans Math | — |

## Palette

Colours are drawn from Madagascar's landscapes. In the theme, refer to them by token (`$palette-terracotta-600`), never by raw hex value.

| Token | Hex | Landscape | Used for |
| --- | --- | --- | --- |
| `terracotta-600` | `#C2410C` | Highlands | Subtitle, list bullets, quote rule, *Unknown* badge, important admonition |
| `terracotta-700` | `#B84724` | Highlands | Level-2 headings, inline code, ordered-list numbers, *Assumed* badge text, warnings |
| `canopy-green-600` | `#059669` | Eastern forest | *Known* badge, tip admonition |
| `canopy-green-700` | `#15803D` | Eastern forest | Level-3 headings |
| `dune-beige-50` | `#F8F3EC` | Western desert | Title-page background, table stripes, code and sidebar background |
| `dune-beige-200` | `#E5D5BE` | Western desert | *Assumed* badge, highlights, table grid |
| `dune-beige-400` | `#D4A373` | Western desert | Table and sidebar borders, rules, TOC leaders |
| `lagoon-azure-50` | `#E0F2FE` | Ocean | *Decided* badge background |
| `lagoon-azure-600` | `#0284C7` | Ocean | Links, note admonition, revision line |
| `lagoon-azure-800` | `#0F4C81` | Ocean | Title, chapter headings, table header, *Decided* badge text, footer |
| `deep-slate-900` | `#0F172A` | — | Body text |

## Claim status badges

| Status | AsciiDoc | Look |
| --- | --- | --- |
| Known | `[.status-known]#Known#` | white on canopy green |
| Assumed | `[.status-assumed]#Assumed#` | terracotta on dune beige |
| Decided | `[.status-decided]#Decided#` | ocean blue on pale azure |
| Unknown | `[.status-unknown]#Unknown#` | white on terracotta |

Tables are striped only if the document sets `:table-stripes: even`. The master `ndts.adoc` sets it.

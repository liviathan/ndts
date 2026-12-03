# Fonts

All fonts are under the SIL Open Font License 1.1. Run `make fonts` (needs `pip install fonttools`) to download them again. The steps are in `tools/fetch-fonts.sh`.

| Files | Font | Use | Licence |
| --- | --- | --- | --- |
| `BarlowSemiCondensed-*.ttf` | Barlow Semi Condensed (Google Fonts) | Body text, tables, captions | `OFL-BarlowSemiCondensed.txt` |
| `BricolageGrotesque-*.ttf` | Bricolage Grotesque (Google Fonts) | Headings, title page | `OFL-BricolageGrotesque.txt` |
| `NotoSans-*.ttf` | Noto Sans | Fallback for rare Latin characters | `OFL-NotoSans.txt` |
| `NotoSansMath-Regular.ttf` | Noto Sans Math | Fallback for arrows, bullets, check marks | `OFL-NotoSans.txt` (same Noto project licence) |

Bricolage Grotesque is published only as a variable font. asciidoctor-pdf needs static fonts, so `fetch-fonts.sh` cuts static instances (Regular 400, SemiBold 600, Bold 700, ExtraBold 800) at optical size 32 and full width, using fontTools.

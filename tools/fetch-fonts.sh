#!/usr/bin/env bash
# Download the project fonts (SIL Open Font License) into assets/fonts/.
# Bricolage Grotesque ships only as a variable font; asciidoctor-pdf needs static
# TTFs, so static instances are cut with fontTools (pip install fonttools).
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
OUT="$ROOT/assets/fonts"
GF="https://github.com/google/fonts/raw/main/ofl"
mkdir -p "$OUT"

# Body: Barlow Semi Condensed
for s in Regular Italic Medium MediumItalic SemiBold SemiBoldItalic Bold BoldItalic; do
  curl -fsSL -o "$OUT/BarlowSemiCondensed-$s.ttf" "$GF/barlowsemicondensed/BarlowSemiCondensed-$s.ttf"
done
curl -fsSL -o "$OUT/OFL-BarlowSemiCondensed.txt" "$GF/barlowsemicondensed/OFL.txt"

# Headings: Bricolage Grotesque (variable → static instances)
TMP="$(mktemp -d)"; trap 'rm -rf "$TMP"' EXIT
curl -fsSL -o "$TMP/Bricolage.ttf" "$GF/bricolagegrotesque/BricolageGrotesque%5Bopsz,wdth,wght%5D.ttf"
curl -fsSL -o "$OUT/OFL-BricolageGrotesque.txt" "$GF/bricolagegrotesque/OFL.txt"
# opsz 32 suits heading sizes (14–34 pt); full width.
for w in "Regular 400" "SemiBold 600" "Bold 700" "ExtraBold 800"; do
  set -- $w
  python3 -m fontTools.varLib.instancer "$TMP/Bricolage.ttf" wght=$2 wdth=100 opsz=32 \
    --static -q -o "$OUT/BricolageGrotesque-$1.ttf"
done
# Fallbacks: Noto Sans (Latin extended) and Noto Sans Math (arrows, bullets, check marks)
NOTO="https://github.com/notofonts/notofonts.github.io/raw/main/fonts"
for s in Regular Bold Italic BoldItalic; do
  curl -fsSL -o "$OUT/NotoSans-$s.ttf" "$NOTO/NotoSans/hinted/ttf/NotoSans-$s.ttf"
done
curl -fsSL -o "$OUT/NotoSansMath-Regular.ttf" "$NOTO/NotoSansMath/hinted/ttf/NotoSansMath-Regular.ttf"
curl -fsSL -o "$OUT/OFL-NotoSans.txt" "https://raw.githubusercontent.com/notofonts/latin-greek-cyrillic/main/OFL.txt"

echo "Fonts written to $OUT"

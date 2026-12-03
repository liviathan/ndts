# Diagrams

Keep the editable source in `src/` (Mermaid `.mmd`, draw.io `.drawio` or `.svg`) and commit the rendered `.svg` next to this README with the same base name. Chapters include the SVG, so the PDF build needs no diagram tooling.

Render Mermaid with: `npx -y @mermaid-js/mermaid-cli -i src/name.mmd -o name.svg`

## Hand-drawn diagrams

`roadmap.svg` (phases and stages) and `canvas.svg` (the twelve blocks and the chapters that answer them) are hand-written SVG in the theme palette. Edit them directly. The chapter numbers in `canvas.svg` follow the order in `src/outline.yml`: update them if chapters are added or moved.

# Diagrams

Keep the editable source in `src/` (Mermaid `.mmd`, draw.io `.drawio` or `.svg`) and commit the rendered `.svg` next to this README with the same base name. Chapters include the SVG, so the PDF build needs no diagram tooling.

Render Mermaid with: `npx -y @mermaid-js/mermaid-cli -i src/name.mmd -o name.svg`

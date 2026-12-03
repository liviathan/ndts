# Prompt: compile one annex

Compile annex {{annex.id}} ("{{annex.title}}") into `build/{{lang}}/annexes/{{annex.id}}.adoc`, following `compiler/README.md`.

- **Indicators**: one table per band or theme, with these columns: indicator, baseline (value, year), target, floor, source, owner.
- **Decision register**: one row per DEC- file: id, title, date, owner, status (current or superseded).
- **Glossary**: an AsciiDoc description list (`term:: definition`), in alphabetical order.
- **Sources**: one `[[src-KEY]]` anchor per entry in `sources.yml`, formatted as author, year, title, URL and accessed date. Sort by author.

Use only the given inputs:
{{sources}}

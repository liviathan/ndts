# The compiler contract: src/ → build/

An LLM "compiles" the Markdown sources into the AsciiDoc document readers see. This file is the contract the LLM must follow. Anyone should be able to rerun it and get a document that differs only in wording, not in substance.

## Inputs

- `src/outline.yml`: chapters, their purpose and the source paths that feed each one.
- The source files listed there (front matter + body).
- `src/evidence/sources.yml`: for citations.
- `compiler/style-guide.md`: the writing style (audience, chapter shape, section pattern, persona rules, length). It is binding.
- `src/narrative/`: the method primer, the storyline and the persona. They are included as sources for every chapter.
- Only for `build/<lang>/` where `<lang>` is not `en`: the matching files under `i18n/<lang>/`.

The compiler must not read `model/` or any file outside the inputs above.

## Outputs

```
build/<lang>/
  ndts.adoc                  master: document attributes + include:: of every chapter, in outline order
  chapters/<chapter-id>.adoc one per outline chapter
  annexes/<annex-id>.adoc    one per outline annex
```

Each generated file starts with a header comment:

```
// GENERATED from src/ at commit <short-sha> by <model id> on <YYYY-MM-DD>.
// Edit src/, not this file. Prompt: compiler/prompts/compile-chapter.md
// Sources: <list of source ids used>
```

## Rules

1. **No new substance, plenty of explanation.** Every fact, number, date, name, target, owner and decision in the output comes from a source file. The compiler is expected to connect, order and *explain*: define terms, give the reasons found in `src/`, draw out consequences, signpost and recap, and use the illustrative persona from `src/narrative/persona.md`. Section 2 of `style-guide.md` draws the line between the two.
2. **Statuses stay visible.** Render a claim that is `assumed`, `unknown` or `decided` with its marker (see the style guide). `known` claims carry their citation.
3. **Cite by key.** Write citations as `<<src-KEY>>` cross-references to the Sources annex, which is generated from `sources.yml`.
4. **Trace.** Add each source id as an AsciiDoc anchor comment next to the paragraph it supports (`// src: CS-energy-access`), so reviewers can trace every paragraph back to its source.
5. **Report gaps instead of filling them.** If a chapter's purpose cannot be met from its sources, write a clearly marked `[NOTE]` admonition that says what is missing. Do not improvise.
6. **Stable ids.** Use `[[ch-<chapter-id>]]` anchors for chapters and `[[annex-<annex-id>]]` for annexes, matching `outline.yml` (AsciiDoc ids must not start with a digit), so cross-references stay stable across rebuilds.

## Procedure

1. Run `make validate`. Do not compile from invalid sources.
2. For each chapter: run `prompts/compile-chapter.md` with the chapter entry and its sources.
3. Generate the annexes with `make annexes` (`tools/build_annexes.py`). They are pure transformations of data, so no LLM is involved. Use `prompts/compile-annex.md` only for an annex the script does not cover.
4. Regenerate `ndts.adoc` from the outline.
5. Run `prompts/review-consistency.md` over the whole build and fix what it reports, in `src/` where the fault is in the sources.
6. Run `make pdf` and check the result.
7. Open a pull request titled `build: recompile from <sha>`.

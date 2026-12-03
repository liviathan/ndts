# Instructions for AI agents

This file applies to every AI agent (Claude, Codex, Copilot, …) that works in this repository. `CLAUDE.md` is a symlink to it.

## What this repository is

An open-source National Digital Transformation Strategy for Madagascar. `src/` (Markdown) is the source of truth. `build/` (AsciiDoc) is compiled from it by an LLM. `dist/` (PDF) is rendered from `build/` by Asciidoctor.

## Hard rules

1. **`model/` is private.** It is git-ignored and holds private reference material: a methodology handbook and the earlier NDTS v3 draft. You may read it locally for guidance. You must never:
   - copy its text, examples, tables or distinctive phrasing into any tracked file;
   - cite it as a source in `src/evidence/`;
   - send its content to any external service;
   - suggest adding it to git.
   Content from NDTS v3 may be *restated* in `src/` only as claims that carry their own public sources.
2. **No invented facts.** Every `known` claim cites a key in `src/evidence/sources.yml` that a person can check. If you cannot find a verifiable source, use `assumed` or `unknown`. Never fabricate a citation, URL, figure or quotation.
3. **Mark your work.** Files you draft get `authoring: ai`. Files you substantially edit get `authoring: ai-assisted`.
4. **People decide.** You may propose `decided` claims only as drafts in a pull request. A person merges decisions.
5. **Run `make validate`** before you finish any change to `src/`.

## Authoring in `src/`

- One claim or topic per file. Start from `templates/`. Follow `schemas/frontmatter.schema.json`.
- Put the file in the folder of the Canvas block it answers (see `src/README.md`).
- Link dependencies with `depends_on`, so the logic can be traced: from current state to target, from target to operations, and from operations to the assumptions they rely on.

## Compiling `src/` → `build/`

Follow `compiler/README.md` exactly. In short:
- `src/outline.yml` defines the reader's chapters and which source files feed each one;
- write one AsciiDoc file per chapter in `build/<lang>/chapters/`;
- follow `compiler/style-guide.md`, which is binding: explain, give reasons, use the chapter shape and the persona rules;
- add no facts that are not in `src/`;
- keep status markers and source references;
- record the source commit in the chapter header comment.

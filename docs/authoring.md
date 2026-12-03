# Authoring guide

1. **Find the block.** Ask which question your content answers (see `src/README.md`), and put the file in that folder.
2. **Copy a template** from `templates/`: `claim.md` for most blocks, `target.md`, `operation.md`, `assumption.md`, `stakeholder.md`, `decision.md`, `stage-record.md`.
3. **Name the file** in lowercase with hyphens, matching the id slug: `energy-access.md` → `id: CS-energy-access`.
4. **Set the status honestly.** If you cannot cite a source, it is not `known`.
5. **Add sources** to `src/evidence/sources.yml` first, then cite their keys.
6. **Link dependencies** with `depends_on`: a target depends on the value it serves, a pathway on its operations, an operation on the assumptions it relies on.
7. **Run `make validate`.**

## Good and bad examples

Bad: `status: known` — "Most Malagasy have access to mobile money." (no figure, no date, no source)

Good: `status: known`, `sources: [some-survey-2024]` — "In 2024, N% of adults reported using a mobile money account (Survey X, 2024)."

Good: `status: unknown`, `owner: identity working group`, `due: 2027-06-30` — "We do not yet know how many adults hold a valid national identity card. The baseline survey will measure it."

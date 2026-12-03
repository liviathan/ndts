# Prompt: review the compiled document for consistency

Read all of `build/{{lang}}/` together with `src/`. Report, as a list with file and line:

1. Facts in `build/` that do not come from any source file. This is the most serious finding.
2. Status markers that were lost: an `assumed`, `unknown` or `decided` source rendered as plain fact.
3. Numbers that differ between chapters, or between a chapter and its source.
4. Targets without a floor or an owner, operations missing from every pathway, or groups named in stakeholders but absent from people transition.
5. Chapters whose stated purpose is not met.
6. Acronyms that are used but not in the glossary.

Do not fix anything in this pass. Report only.

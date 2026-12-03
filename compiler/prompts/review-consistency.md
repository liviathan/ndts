# Prompt: review the compiled document

Read the whole of `build/<lang>/` against `src/` and `compiler/style-guide.md`. Report, with file and line:

**Substance**
1. Any fact, number, date or name in `build/` that is not in `src/`.
2. Any `assumed`, `unknown` or `decided` claim whose status marker was dropped.
3. Any number that differs between chapters, or between a chapter and the annexes.
4. Any persona scene that contains an event not listed in `src/narrative/persona.md`, or that is not labelled as illustrative.

**Explanation**
5. Any `decided` choice presented without its reason, or without the alternative set aside.
6. Any section that is only a list or only a table, or where a bullet list carries an argument that should be prose.
7. Any method term (canvas, block, status, stage, phase, gate, floor, kill criterion…) used in a chapter before it is explained in that chapter.
8. Any confusion between *stages* (how the strategy learns) and *phases* (what the country does when).
9. Any chapter without the journey strip, the question, or the *What this means* closing.
10. Words from the style guide's avoid list.

Fix faults in `src/` when the fault is in the sources, and in `build/` when it is in the compilation.

# Prompt: compile one chapter

You are compiling one chapter of the National Digital Transformation Strategy for Madagascar from its sources. Follow `compiler/README.md` and **`compiler/style-guide.md`, which is binding**.

**Chapter entry** (from `src/outline.yml`, including `question`, `purpose`, `journey`):
{{chapter}}

**Source files** (front matter + body), always including `src/narrative/storyline.md`, `src/narrative/method-primer.md` and `src/narrative/persona.md`:
{{sources}}

**Source bibliography** (from `src/evidence/sources.yml`):
{{bibliography}}

**The previous chapter's closing section** (so this chapter can start from it):
{{previous_closing}}

Write `build/{{lang}}/chapters/{{chapter.id}}.adoc`:

1. Start with the generated-file header comment.
2. Use `[[ch-{{chapter.id}}]]` followed by `== {{chapter.title}}`.
3. Follow the chapter shape (style guide §3):
   - the journey strip;
   - the question, in a `[.lead]` paragraph;
   - an opening that sets out the situation and the problem;
   - the body;
   - at most one persona scene;
   - a closing *What this means* section.
4. Write each major section with the section pattern (style guide §4): context → problem → choice → why → in practice → still open. Every `decided` choice states its reasons and the alternative set aside, as given in the source's `## Why` and `## Options considered`.
5. Explain each method term in place. Write reasons as prose. Introduce every table and every list with a sentence, and draw a conclusion after it.
6. Keep every non-`known` status visible with the style-guide marker. Never put a badge in a heading.
7. Put a `// src: <id>` comment after each paragraph to record which sources it uses. Persona scenes cite `NA-persona` plus the claims the scene depends on.
8. Add no fact, number, date or name that is not in the sources. If the purpose cannot be met, add a `[NOTE]` that lists what is missing.
9. Aim for the word range given for this chapter type in style guide §11.

Then, outside the file:
- run the self-check in style guide §13 and report any item that fails;
- list any inconsistency you noticed between source files.

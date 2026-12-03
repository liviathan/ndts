# Prompt: compile one chapter

You are compiling one chapter of the National Digital Transformation Strategy for Madagascar from its sources. Follow `compiler/README.md` and `compiler/style-guide.md`.

**Chapter entry** (from `src/outline.yml`):
{{chapter}}

**Source files** (front matter + body):
{{sources}}

**Source bibliography** (from `src/evidence/sources.yml`):
{{bibliography}}

Write `build/{{lang}}/chapters/{{chapter.id}}.adoc`:

1. Start with the generated-file header comment.
2. Use `[[ch-{{chapter.id}}]]` followed by `== {{chapter.title}}`.
3. Meet the chapter's `purpose` for the reader, using only the sources given.
4. Keep every non-`known` status visible with the style-guide marker.
5. Put a `// src: <id>` comment after each paragraph to record which sources it uses.
6. If the sources cannot meet the purpose, add a `[NOTE]` that lists what is missing. Do not invent content.

Then list, outside the file, any inconsistency you noticed between source files.

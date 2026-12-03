# i18n/ — translations (planned)

English (`src/`) is the canonical source. Translations will mirror its paths:

```
i18n/fr/src/direction/current-state/energy-access.md
i18n/mg/src/direction/current-state/energy-access.md
```

A translated file keeps the same `id` and front matter, and adds `lang` and `translated_from` (the git commit of the English file). Data files in `src/evidence/data/` are shared and not translated. Compiled output goes to `build/fr/`, `build/mg/` and `dist/fr/`, `dist/mg/`.

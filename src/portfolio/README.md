# portfolio/ — pillar and programme Canvases

A national strategy is a portfolio of transformations. The national Canvas (the rest of `src/`) holds what is true for the whole. Each pillar or programme with its own owner, pace and risks gets a sub-folder here, with the same shape at lighter depth:

```
portfolio/<pillar-slug>/
  README.md            scope, owner, link to the national targets it serves
  frame.md
  direction/  means/  people/   (only the files that differ from or refine the national Canvas)
```

Read across the portfolio for:
- **change collision**: several pillars landing on the same people (for example, civil servants or commune staff) in the same quarter;
- **shared assumptions**: one assumption, such as reliable power or a budget line, that several pillars rely on;
- **recurring constraints**: a constraint that keeps appearing across pillars, which signals a structural bottleneck that needs its own operation.

Ids in a pillar are prefixed with its slug, for example `identity.TS-coverage-2030`.

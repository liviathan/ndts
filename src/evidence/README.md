# evidence/ — sources and data

- `sources.yml` lists every source a claim may cite. Claims refer to sources by key (`sources: [wb-wdi-2025]`). Only publicly verifiable sources belong here.
- `data/` holds datasets (CSV preferred, UTF-8). Each dataset has a `<name>.meta.yml` that gives its origin, URL, access date, licence and any transformations applied.

Third-party data keeps its own licence. Do not add data whose licence forbids redistribution: cite it in `sources.yml` instead.

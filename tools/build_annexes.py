#!/usr/bin/env python3
"""Generate the data-driven annexes of the compiled document from src/.

The narrative chapters are compiled by an LLM (see compiler/README.md). The annexes
are pure transformations of structured data, so they are generated deterministically:

  a-indicators   from src/evidence/data/indicators.csv
  b-decisions    from src/decisions/*.md front matter
  c-pillars      from src/portfolio/*/README.md
  d-glossary     from the table in src/glossary.md
  e-sources      from src/evidence/sources.yml (anchors [[src-KEY]] used by citations)

Usage: python3 tools/build_annexes.py [--lang en]
"""
from __future__ import annotations

import argparse
import csv
import datetime as dt
import re
import subprocess
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
FM_RE = re.compile(r"\A---\s*\n(.*?)\n---\s*\n(.*)\Z", re.S)


def front_matter(path: Path) -> tuple[dict, str]:
    m = FM_RE.match(path.read_text(encoding="utf-8"))
    return (yaml.safe_load(m.group(1)) or {}, m.group(2)) if m else ({}, path.read_text(encoding="utf-8"))


def esc(text) -> str:
    """Escape table-cell separators."""
    return str(text if text is not None else "").replace("|", "\\|").strip()


def header(sources: str) -> str:
    sha = subprocess.run(["git", "rev-parse", "--short", "HEAD"], cwd=ROOT, capture_output=True, text=True).stdout.strip() or "unknown"
    return (f"// GENERATED from src/ at commit {sha} by tools/build_annexes.py on {dt.date.today().isoformat()}.\n"
            f"// Edit src/, not this file.\n// Sources: {sources}\n\n")


def source_label(entry: dict) -> str:
    author = str(entry.get("author") or "").split(",")[0].split(";")[0].strip()
    short = {
        "United Nations": "UN", "International Telecommunication Union": "ITU", "World Bank": "World Bank",
        "International Finance Corporation": "IFC", "United Nations Development Programme": "UNDP",
        "Republic of Madagascar": "Madagascar", "Presidency of the Republic of Madagascar": "Presidency",
        "Government of the People's Republic of China": "China",
    }.get(author, author)
    short = re.sub(r"\s*\(.*?\)", "", short)
    year = entry.get("year") or "n.d."
    return f"{short} {year}".replace(",", "")


def source_labels(data: dict) -> dict[str, str]:
    """Author-year labels, with a/b/c suffixes where two sources would share a label."""
    base = {k: source_label(e) for k, e in data.items()}
    labels = {}
    for k in sorted(data):
        same = sorted(kk for kk, v in base.items() if v == base[k])
        labels[k] = base[k] if len(same) == 1 else base[k] + "abcdefghij"[same.index(k)]
    return labels


def indicators() -> str:
    rows = list(csv.DictReader(open(ROOT / "src/evidence/data/indicators.csv", encoding="utf-8")))
    names = {"A": "Category A: Authority performance (reported quarterly)",
             "B": "Category B: national outcomes (reported annually)",
             "C": "Category C: enabling conditions (for transparency only)",
             "benchmark": "Additional benchmark indicators"}
    out = [header("src/evidence/data/indicators.csv"), "[[annex-a-indicators]]\n[appendix]\n== Indicators and targets\n",
           "All values are provisional and unverified in version 0.1. They will be recalibrated after the baseline survey, "
           "except the firm targets. \"TBD\" means the baseline has not been measured.\n"]
    for cat, title in names.items():
        sub = [r for r in rows if r["category"] == cat]
        if not sub:
            continue
        out.append(f"=== {title}\n")
        out.append('[cols="1,5,2,2,2,2,3",options="header"]\n|===\n| Ref | Indicator | Baseline | 2030 | 2035 | 2040 | Owner\n')
        for r in sub:
            base = esc(r["baseline"]) + (f" ({r['baseline_year']})" if r["baseline_year"] else "")
            note = f" _{esc(r['notes'])}_" if r["notes"] else ""
            out.append(f"| {r['ref']} | {esc(r['indicator'])}{note} | {base} | {esc(r['target_2030'])} | "
                       f"{esc(r['target_2035'])} | {esc(r['target_2040'])} | {esc(r['owner'])}\n")
        out.append("|===\n")
    return "\n".join(out)


def decisions() -> str:
    out = [header("src/decisions/"), "[[annex-b-decisions]]\n[appendix]\n== Decision register\n",
           "Each decision is a deliberate choice made while some facts are still open. Unless stated otherwise, "
           "decisions are proposals of this strategy and are not yet adopted by the Government. "
           "The full record (context, options, consequences) is in `src/decisions/`.\n",
           '[cols="2,6,4",options="header"]\n|===\n| Id | Decision | Owner\n']
    for p in sorted((ROOT / "src/decisions").glob("[0-9]*.md")):
        fm, body = front_matter(p)
        anchor = "dec-" + fm["id"].lower()
        decision = re.search(r"## Decision\n\n(.*?)\n\n## ", body, re.S)
        first = decision.group(1).strip().split("\n")[0] if decision else ""
        first = re.sub(r"`([A-Z]{2,3}-[^`]+)`", r"\1", first)
        out.append(f"| [[{anchor}]]{fm['id'].split('-')[1]} | *{esc(fm['title'])}.* {esc(first)} | {esc(fm.get('owner'))}\n")
    out.append("|===\n")
    return "\n".join(out)


def pillars() -> str:
    out = [header("src/portfolio/"), "[[annex-c-pillars]]\n[appendix]\n== The eight pillars\n",
           "Pillars say what Madagascar wants by 2040. Each will get its own lighter Canvas during the Design stage.\n",
           '[cols="3,5,5",options="header"]\n|===\n| Pillar | Ambition for 2040 | Why\n']
    for d in sorted((ROOT / "src/portfolio").iterdir()):
        readme = d / "README.md"
        if not d.is_dir() or not readme.exists():
            continue
        t = readme.read_text(encoding="utf-8")
        title = re.search(r"^# Pillar (.*)$", t, re.M).group(1)
        amb = re.search(r"\*\*Ambition for 2040\.\*\* (.*)", t).group(1)
        why = re.search(r"\*\*Why\.\*\* (.*)", t).group(1)
        out.append(f"| {esc(title)} | {esc(amb)} | {esc(why)}\n")
    out.append("|===\n")
    return "\n".join(out)


def glossary() -> str:
    _, body = front_matter(ROOT / "src/glossary.md")
    out = [header("src/glossary.md"), "[[annex-d-glossary]]\n[appendix]\n== Glossary\n"]
    for line in body.splitlines():
        m = re.match(r"^\| (.+?) \| (.+?) \|$", line)
        if m and m.group(1) not in ("Term", "---"):
            meaning = re.sub(r"`([^`]+)`", r"\1", m.group(2))
            out.append(f"{m.group(1)}:: {meaning}")
    return "\n".join(out) + "\n"


def sources() -> str:
    data = yaml.safe_load(open(ROOT / "src/evidence/sources.yml", encoding="utf-8")) or {}
    out = [header("src/evidence/sources.yml"), "[[annex-e-sources]]\n[appendix]\n== Sources\n",
           "In version 0.1, every source below was carried over from the 2026 draft strategy "
           "and has *not yet been verified* against the original.\n"]
    labels = source_labels(data)
    for key, e in sorted(data.items(), key=lambda kv: (labels[kv[0]].lower(), kv[0])):
        url = f" {e['url']}[{e['url']}]" if e.get("url") else ""
        flag = "" if e.get("verified") else " _(not yet verified)_"
        out.append(f"* [[src-{key},{labels[key]}]]{esc(e.get('author'))} ({e.get('year') or 'n.d.'}). "
                   f"_{esc(e.get('title'))}_.{url}{flag}")
    return "\n".join(out) + "\n"


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--lang", default="en")
    args = ap.parse_args()
    outdir = ROOT / "build" / args.lang / "annexes"
    outdir.mkdir(parents=True, exist_ok=True)
    for name, fn in [("a-indicators", indicators), ("b-decisions", decisions), ("c-pillars", pillars),
                     ("d-glossary", glossary), ("e-sources", sources)]:
        (outdir / f"{name}.adoc").write_text(fn(), encoding="utf-8")
        print(f"wrote build/{args.lang}/annexes/{name}.adoc")


if __name__ == "__main__":
    main()

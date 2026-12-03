#!/usr/bin/env python3
"""Validate the strategy sources in src/.

Checks front matter against schemas/frontmatter.schema.json (if the `jsonschema`
package is installed) and applies the Canvas quality rules that can be automated:

  * ids are unique and their prefix matches the block;
  * the block in the front matter matches the folder the file sits in;
  * each open question (Unknown) names an owner and a due date;
  * every Assumed or Decided claim has an owner;
  * every Known claim (other than glossary/chain) cites at least one source;
  * every target has an owner, a floor and a definition of done;
  * every operation has an owner and appears in at least one pathway;
  * every sustainment item has an owner;
  * every source key and every depends_on id exists.

Usage: python3 tools/validate.py [--root PATH]
Exit status 1 if any error is found.
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import sys
from pathlib import Path

import yaml

PREFIX = {
    "frame": "FR", "current-state": "CS", "target-states": "TS",
    "value-beneficiaries": "VB", "metrics-triggers": "MT", "constraints": "CO",
    "resources-capacity": "RC", "operations": "OP", "pathways": "PW",
    "stakeholders-ownership": "SH", "people-transition": "PT",
    "assumptions-risks": "AR", "sustainment": "SU", "chain": "ST",
    "decisions": "DEC", "glossary": "GL",
    "narrative": "NA",
}
NO_SOURCE_NEEDED = {"glossary", "chain", "decisions", "narrative"}
FM_RE = re.compile(r"\A---\s*\n(.*?)\n---\s*(\n|\Z)", re.S)


def normalise(value):
    """YAML turns YYYY-MM-DD into dates; compare everything as strings."""
    if isinstance(value, (dt.date, dt.datetime)):
        return value.isoformat()
    if isinstance(value, dict):
        return {k: normalise(v) for k, v in value.items()}
    if isinstance(value, list):
        return [normalise(v) for v in value]
    return value


def empty(value) -> bool:
    return value is None or (isinstance(value, str) and not value.strip()) or value == []


def expected_block(rel: Path) -> str | None:
    """The block a file belongs to, from its folder under src/ (or a pillar)."""
    parts = list(rel.parts[:-1])
    if parts and parts[0] == "portfolio":
        parts = parts[2:]  # portfolio/<pillar>/...
    if not parts:
        return "glossary" if rel.name == "glossary.md" else ("frame" if rel.name == "frame.md" else None)
    for part in reversed(parts):
        if part in PREFIX:
            return part
    return None


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--root", default=Path(__file__).resolve().parent.parent, type=Path)
    args = ap.parse_args()
    root: Path = args.root
    src = root / "src"

    errors: list[str] = []
    warnings: list[str] = []

    def err(path: Path, msg: str) -> None:
        errors.append(f"{path.relative_to(root)}: {msg}")

    # Optional JSON-schema validation
    validator = None
    try:
        import jsonschema  # type: ignore

        schema = json.loads((root / "schemas/frontmatter.schema.json").read_text())
        validator = jsonschema.Draft202012Validator(schema)
    except ImportError:
        warnings.append("jsonschema not installed: skipping schema validation (pip install jsonschema)")

    # Sources
    sources_file = src / "evidence/sources.yml"
    source_keys: set[str] = set()
    if sources_file.exists():
        data = yaml.safe_load(sources_file.read_text()) or {}
        if not isinstance(data, dict):
            err(sources_file, "must be a mapping of key -> source")
        else:
            source_keys = set(data)
            for key, entry in data.items():
                if not isinstance(entry, dict) or empty(entry.get("title")):
                    err(sources_file, f"source '{key}' needs at least a title")

    # Load every source file
    docs: dict[str, tuple[Path, dict]] = {}
    for path in sorted(src.rglob("*.md")):
        if path.name == "README.md":
            continue
        text = path.read_text(encoding="utf-8")
        m = FM_RE.match(text)
        if not m:
            err(path, "missing YAML front matter (--- ... ---)")
            continue
        try:
            fm = normalise(yaml.safe_load(m.group(1)) or {})
        except yaml.YAMLError as e:
            err(path, f"invalid YAML front matter: {e}")
            continue
        if not isinstance(fm, dict):
            err(path, "front matter must be a mapping")
            continue

        if validator:
            for e in sorted(validator.iter_errors(fm), key=lambda e: list(e.path)):
                loc = ".".join(str(p) for p in e.path) or "(root)"
                err(path, f"schema: {loc}: {e.message}")
        else:
            for field in ("id", "title", "block", "status", "authoring", "last_reviewed"):
                if empty(fm.get(field)):
                    err(path, f"missing required field '{field}'")

        fid = fm.get("id")
        if isinstance(fid, str):
            if fid in docs:
                err(path, f"duplicate id '{fid}' (also in {docs[fid][0].relative_to(root)})")
            else:
                docs[fid] = (path, fm)

        block = fm.get("block")
        rel = path.relative_to(src)
        exp = expected_block(rel)
        if exp and block != exp:
            err(path, f"block is '{block}' but the file sits in the '{exp}' folder")
        if isinstance(fid, str) and block in PREFIX:
            bare = fid.split(".", 1)[-1]
            if not bare.startswith(PREFIX[block] + "-"):
                err(path, f"id '{fid}' should start with '{PREFIX[block]}-' for block '{block}'")

        status = fm.get("status")
        if status == "unknown":
            if empty(fm.get("owner")):
                err(path, "Unknown claim needs an owner")
            if empty(fm.get("due")):
                err(path, "Unknown claim needs a due date")
        if status in ("assumed", "decided") and empty(fm.get("owner")):
            err(path, f"{status.capitalize()} claim needs an owner")
        if status == "known" and block not in NO_SOURCE_NEEDED and empty(fm.get("sources")):
            err(path, "Known claim must cite at least one source")

        if block == "target-states":
            for field in ("owner", "floor", "definition_of_done"):
                if empty(fm.get(field)):
                    err(path, f"target needs '{field}'")
        if block in ("operations", "sustainment") and empty(fm.get("owner")):
            err(path, f"{block} item needs an owner")
        if fm.get("authoring") in ("ai", "ai-assisted") and status == "known" and block not in NO_SOURCE_NEEDED and empty(fm.get("sources")):
            err(path, "AI-written Known claim without sources")

    # Cross-references
    referenced_by_pathways: set[str] = set()
    for fid, (path, fm) in docs.items():
        for key in fm.get("sources") or []:
            if key not in source_keys:
                err(path, f"unknown source key '{key}' (add it to src/evidence/sources.yml)")
        for field in ("depends_on", "prerequisites", "metrics", "owns", "blocks"):
            for ref in fm.get(field) or []:
                if ref not in docs:
                    err(path, f"{field}: no source file has id '{ref}'")
        if fm.get("block") == "pathways":
            referenced_by_pathways.update(fm.get("depends_on") or [])
        sup = fm.get("supersedes")
        if not empty(sup) and sup not in docs:
            err(path, f"supersedes: no decision with id '{sup}'")

    for fid, (path, fm) in docs.items():
        if fm.get("block") == "operations" and fid not in referenced_by_pathways:
            err(path, f"operation '{fid}' is not used by any pathway (list it in a pathway's depends_on)")

    pending = sum(1 for _, fm in docs.values() if fm.get("verification") == "pending")
    if pending:
        warnings.append(f"{pending} source file(s) still have verification: pending")
    for w in warnings:
        print(f"warning: {w}", file=sys.stderr)
    for e in errors:
        print(f"error: {e}", file=sys.stderr)
    print(f"{len(docs)} source files checked, {len(errors)} error(s).")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())

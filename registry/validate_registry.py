"""Validator for the clean registry. No network, standard library only."""
import json
import re
import sys
from pathlib import Path

ALLOWED_STATUS = {"real", "dokumentiert", "geplant", "unbelegt"}
ALLOWED_TYPES = {"entity", "notebook"}
ALLOWED_SOURCES = {"csv_201", "json_86"}
REQUIRED = ("id", "name", "type", "ring", "domain", "status", "source", "evidence", "possible_match")
# Generic sensitive categories only; no personal values are stored here.
BANNED = re.compile(
    r"(\bakte\b|polizei|police|jugendamt|minderj|gesundheit|biometr|sealed_ex_tunc|"
    r"master_seal|pending_bind|https?://|\b[0-9a-f]{32,}\b)",
    re.IGNORECASE,
)


def validate(doc):
    errors = []
    entries = doc.get("entries", [])
    ids = [e.get("id") for e in entries]
    if len(ids) != len(set(ids)):
        errors.append("duplicate ids")
    for e in entries:
        for field in REQUIRED:
            if field not in e:
                errors.append(f"{e.get('id')}: missing {field}")
        if e.get("status") not in ALLOWED_STATUS:
            errors.append(f"{e.get('id')}: bad status")
        if e.get("type") not in ALLOWED_TYPES:
            errors.append(f"{e.get('id')}: bad type")
        if e.get("source") not in ALLOWED_SOURCES:
            errors.append(f"{e.get('id')}: bad source")
        if e.get("status") == "real" and not e.get("evidence"):
            errors.append(f"{e.get('id')}: real without evidence")
        if e.get("possible_match") and e["possible_match"] not in ids:
            errors.append(f"{e.get('id')}: unknown possible_match")
    counts = doc.get("counts", {})
    actual = {
        "entries": len(entries),
        "entities": sum(e.get("type") == "entity" for e in entries),
        "notebooks": sum(e.get("type") == "notebook" for e in entries),
    }
    if counts != actual:
        errors.append(f"counts {counts} != {actual}")
    if BANNED.search(json.dumps(entries, ensure_ascii=False)):
        errors.append("sensitive or unverified pattern in entries")
    return errors


def main():
    path = Path(__file__).with_name("clean_registry.json")
    errors = validate(json.loads(path.read_text(encoding="utf-8")))
    if errors:
        print("\n".join(errors))
        return 1
    print("clean registry valid")
    return 0


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""Sanity checks for data/verses-web.json (MIT)."""
import json
import sys
from pathlib import Path

data = json.load(open(Path(__file__).resolve().parent.parent / "data" / "verses-web.json", encoding="utf-8"))
errors = []
seen = set()
for v in data:
    if v["ref"] in seen:
        errors.append(f"duplicate {v['ref']}")
    seen.add(v["ref"])
    if v["ref"] != f"{v['book']} {v['chapter']}:{v['verse']}":
        errors.append(f"ref mismatch {v['ref']}")
    if v["chars"] != len(v["text"]):
        errors.append(f"length mismatch {v['ref']}")
    if v["translation"] != "WEB":
        errors.append(f"translation {v['ref']}")
print(f"{len(data)} verses, {len(errors)} problems")
for e in errors:
    print(" -", e)
sys.exit(1 if errors else 0)

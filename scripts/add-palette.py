#!/usr/bin/env python3
"""Add one palette to the local Chromatic Archive."""
from pathlib import Path
import json, re
folder = Path(__file__).resolve().parents[1] / "src/data/palettes"
folder.mkdir(parents=True, exist_ok=True)
name = input("Palette name: ").strip()
if not name:
    raise SystemExit("Name is required. Nothing saved.")
colors = ["#" + c.lstrip("#").upper() for c in re.split(r"[\s,]+", input("HEX colors (separated by spaces or commas): ").strip()) if c]
if len(colors) < 2 or any(not re.fullmatch(r"#[0-9A-F]{6}", c) for c in colors):
    raise SystemExit("Enter at least two six-digit HEX colors. Nothing saved.")
tags = [t.strip() for t in input("Tags (comma-separated): ").split(",") if t.strip()]
source = input("Source (optional): ").strip()
notes = input("Notes (optional): ").strip()
for f in folder.glob("*.json"):
    if json.loads(f.read_text())["name"].casefold() == name.casefold():
        raise SystemExit("A palette with that name already exists. Nothing saved.")
number = max([int(m.group(1)) for f in folder.glob("*.json") if (m := re.match(r"(\d+)-", f.name))] or [0]) + 1
slug = re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-") or "palette"
path = folder / f"{number:04d}-{slug}.json"
with path.open("x", encoding="utf-8") as f:
    json.dump(dict(name=name, colors=colors, tags=tags, source=source, notes=notes), f, ensure_ascii=False, indent=2)
    f.write("\n")
print("Added:", path.name)
print("Preview About, then npm run publish when ready.")

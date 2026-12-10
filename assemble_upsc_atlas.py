#!/usr/bin/env python3
"""Rebuild the original UPSC_ATLAS.html from its ordered repository parts."""
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent
PARTS_DIR = ROOT / "UPSC_ATLAS_PARTS"
OUTPUT = ROOT / "UPSC_ATLAS.html"
PART_COUNT = 12
EXPECTED_BYTES = 8_239_124

parts = [PARTS_DIR / f"part-{number:03d}.txt" for number in range(1, PART_COUNT + 1)]
missing = [str(path.relative_to(ROOT)) for path in parts if not path.is_file()]
if missing:
    sys.exit("Missing source part(s): " + ", ".join(missing))

with OUTPUT.open("wb") as destination:
    for part in parts:
        destination.write(part.read_bytes())

actual_bytes = OUTPUT.stat().st_size
if actual_bytes != EXPECTED_BYTES:
    OUTPUT.unlink(missing_ok=True)
    sys.exit(f"Rebuild size check failed: expected {EXPECTED_BYTES:,} bytes, got {actual_bytes:,}.")

print(f"Rebuilt {OUTPUT.name} successfully ({actual_bytes:,} bytes).")
print("Open UPSC_ATLAS.html in a web browser.")

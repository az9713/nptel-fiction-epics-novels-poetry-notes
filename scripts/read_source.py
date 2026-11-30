"""Print every caption word, grouped in minute blocks for sequential reading."""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
number = int(sys.argv[1])
low = int(sys.argv[2]) if len(sys.argv) > 2 else 0
high = int(sys.argv[3]) if len(sys.argv) > 3 else 10000
rows = json.loads((ROOT / f"sources/normalized/lecture-{number:02d}.json").read_text(encoding="utf-8"))
groups = {}
for row in rows:
    minute = int(row["start"] // 60)
    if low <= minute < high:
        groups.setdefault(minute, []).append(row["text"])
print(f"LECTURE {number}; original normalized caption text; minute-block labels are approximate")
for minute, texts in groups.items():
    print(f"\n[minute {minute}] " + " ".join(texts))

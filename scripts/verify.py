"""Check every image link in docs/ resolves to a file."""
import re
from pathlib import Path

missing, total = [], 0
for md in sorted(Path("docs").rglob("*.md")):
    for m in re.finditer(r"!\[.*?\]\((.*?)\)", md.read_text(encoding="utf-8")):
        total += 1
        if not (md.parent / m.group(1)).exists():
            missing.append(f"{md}: {m.group(1)}")

print(f"refs: {total}, missing: {len(missing)}")
for line in missing:
    print(line)
raise SystemExit(1 if missing else 0)

"""Check internal documentation links, workspace paths and planning metadata."""
import json
import re
from pathlib import Path

root = Path(__file__).resolve().parents[1]
for file in root.rglob("*.md"):
    for link in re.findall(r"\]\(([^)]+)\)", file.read_text()):
        if "://" not in link:
            target = file.parent / link.split("#")[0]
            assert target.exists(), (file, target)
plan = json.loads((root / "tools/backlog.json").read_text())
labels = {row[0] for row in plan["labels"]}
numbers = set()
for row in plan["issues"]:
    assert 0 <= row["milestone"] < len(plan["milestones"])
    assert set(row["labels"]) <= labels
    assert row["number"] not in numbers
    numbers.add(row["number"])
    assert f'/issues/{row["number"]})' in (root / "docs/ROADMAP.md").read_text()
for path in re.findall(r"^  - (.+)$", (root / "pubspec.yaml").read_text(), re.M):
    assert (root / path / "pubspec.yaml").is_file(), path
print(f"Checked docs, workspace and {len(numbers)} issue mappings")

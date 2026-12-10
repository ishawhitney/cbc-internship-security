# Day 5: File integrity checker
# Run: python day-05/integrity.py

import hashlib
import json
import pathlib


def snap(folder):
    return {
        str(p.relative_to(folder)): hashlib.sha256(p.read_bytes()).hexdigest()
        for p in sorted(pathlib.Path(folder).rglob("*"))
        if p.is_file()
    }


def compare(old, new):
    for f in sorted(set(old) | set(new)):
        if f not in new:
            print("DELETED ", f)
        elif f not in old:
            print("NEW     ", f)
        elif old[f] != new[f]:
            print("CHANGED ", f)


folder = pathlib.Path("day-05/watch")
folder.mkdir(parents=True, exist_ok=True)

(folder / "config.txt").write_text("port=80\n")
(folder / "notes.txt").write_text("hello\n")
(folder / "old.txt").write_text("bye\n")

base = snap(folder)
pathlib.Path("day-05/baseline.json").write_text(
    json.dumps(base, indent=1)
)

print("Baseline saved for", len(base), "files")

# Simulate file changes
(folder / "config.txt").write_text("port=8080\n")
(folder / "old.txt").unlink()
(folder / "backdoor.sh").write_text("nc -l 4444\n")

compare(
    json.loads(pathlib.Path("day-05/baseline.json").read_text()),
    snap(folder)
)

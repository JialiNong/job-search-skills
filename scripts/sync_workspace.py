#!/usr/bin/env python3
"""Copy shared/workspace.md into every skill's SKILL.md between the workspace markers.

Each skill must work on its own (claude.ai uploads skills one by one, so a relative
link to ../../shared would break). Edit shared/workspace.md, then run:

    python3 scripts/sync_workspace.py
"""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parent.parent
START = "<!-- workspace:start (generated from shared/workspace.md; edit there and run scripts/sync_workspace.py) -->"
END = "<!-- workspace:end -->"
block = (ROOT / "shared" / "workspace.md").read_text(encoding="utf-8").strip()
wrapped = f"{START}\n{block}\n{END}"

pattern = re.compile(r"<!-- workspace:start.*?<!-- workspace:end -->", re.S)
changed = 0
for skill in sorted((ROOT / "skills").glob("*/SKILL.md")):
    text = skill.read_text(encoding="utf-8")
    if pattern.search(text):
        new = pattern.sub(lambda _: wrapped, text)
    else:
        # insert after the first H1 heading and its intro paragraph
        lines = text.split("\n")
        h1 = next(i for i, l in enumerate(lines) if l.startswith("# "))
        j = h1 + 1
        while j < len(lines) and not lines[j].startswith("## "):
            j += 1
        new = "\n".join(lines[:j] + [wrapped, ""] + lines[j:])
    if new != text:
        skill.write_text(new, encoding="utf-8")
        changed += 1
        print("updated", skill.relative_to(ROOT))
print(f"{changed} file(s) changed")
sys.exit(0)

#!/usr/bin/env python3
"""Check that every bot is listed everywhere it should be.

Reads bots/TASKS.md (the source of truth for role bots and their folders) and
checks that:
- every folder under bots/ is used by a role bot in TASKS.md (or is a known extra);
- every role bot name appears in README.md;
- every role bot name appears in any extra file given on the command line
  (for example a one-prompt setup or a guide page).
Exit code 1 if anything is missing.
"""
import pathlib, re, sys

root = pathlib.Path(__file__).resolve().parent.parent
tasks = (root / "bots/TASKS.md").read_text()
readme = (root / "README.md").read_text()

roles, folders_used = [], set()
for line in tasks.splitlines():
    cells = [c.strip() for c in line.strip().strip("|").split("|")]
    if len(cells) < 4 or not re.match(r"^[A-C]?\d+$", cells[0]):
        continue
    if len(cells) >= 5 and re.match(r"^(A\d|B\d|A\d or B\d)$", cells[1]):
        name, folder_cell = cells[2], cells[3]          # core team table
    else:
        name, folder_cell = cells[1], cells[2]          # pack tables
    name = re.sub(r"\s*\(.*?\)", "", name).strip()
    for f in folder_cell.split(","):
        folders_used.add(f.strip())
    if name:
        roles.append(name)

extras = {"orchestrator"}  # old name kept for older links
problems = []
for d in sorted(p.name for p in (root / "bots").iterdir() if p.is_dir()):
    if d not in folders_used and d not in extras:
        problems.append(f"bots/{d}/ is not used by any role bot in bots/TASKS.md")

import html
def check(label, text):
    text = html.unescape(text)
    for r in roles:
        if r.startswith("skill on"):
            continue
        if r.lower() not in text.lower():
            problems.append(f"{label} does not mention the {r} bot")

check("README.md", readme)
for extra in sys.argv[1:]:
    check(extra, pathlib.Path(extra).read_text())

print(f"{len(roles)} role bots: " + ", ".join(roles))
if problems:
    print("\n".join("MISSING: " + p for p in problems))
    sys.exit(1)
print("All bots listed.")

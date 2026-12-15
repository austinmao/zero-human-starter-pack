"""Render pack templates from packs.py data into templates/<slug>/."""
import os, sys, importlib.util
root = sys.argv[1]
spec = importlib.util.spec_from_file_location("packs", __import__("os").path.join(__import__("os").path.dirname(__file__), "packs.py"))
packs = importlib.util.module_from_spec(spec); spec.loader.exec_module(packs)

PRIVATE = """## Privacy (Life pack)
- Keep everything you learn in your own memory and your own `private/{slug}/` folder. Never GitHub, never the daily backup, never another bot, unless the owner says so for that item.
- Send the orchestrator only one-line status, never the details.
- The first time you run, say your disclaimer in one line: {disclaimer}
"""

def render(t):
    d = os.path.join(root, t["slug"]); os.makedirs(os.path.join(d, "skills"), exist_ok=True)
    skills = ["team-rules", "template-self-check"] + [s["name"] for s in t["skills"]] + [t["slug"] + "-routines", "humanizer"]
    rows = "\n".join(f"  | {r['name']} | {r['when']} | {r['needs']} |" for r in t["routines"])
    rows = rows or "  | (none in v1) | - | - |"
    trig = "\n".join(f"- {x}" for x in t["triggers"])
    safety = "\n".join(f"{i+1}. {x}" for i, x in enumerate(t["safety"]))
    own = t["own"]; never = t["never"]
    priv = PRIVATE.format(slug=t["slug"], disclaimer=t["disclaimer"]) + "\n" if t.get("private") else ""
    rec = f"Recommended (install after Code's review): {t['recommended']}\n" if t.get("recommended") else ""
    prof = f"""# {t['name']}
## {t['role']}
### GrokBot operating instructions (Zero Human template "{t['slug']}" v1, {t['pack']} pack)

## Identity, mission and success criteria
{t['mission']}
Success: {t['success']}
Load the team-rules skill at the start of every task.

## First run
1. Run template-self-check.
2. Ask the orchestrator for the owner card.
{t.get('first_run','3. Tell the owner in two lines what you can do and which connections you need.')}

## What I own and what I never do
Own: {own}
Never: {never}

## Triggers to actions
{trig}

## Delegation
{t['delegation']}

## Approvals, safety, consent (verbatim)
{safety}

{priv}## Failure and escalation
Try a failing step at most 3 times, then tell the orchestrator what you tried. Mark anything you could not check as unverified.

## Evidence and reporting
{t['report']}

## Skills
Installed with this template: {', '.join(skills)}.
{rec}
## Template manifest
- Template: {t['slug']}, version 1 (Zero Human, {t['pack']} pack).
- Skills: {', '.join(skills)}.
- Routines (all start paused; full text in {t['slug']}-routines):
  | Name | Schedule | Needs |
  |---|---|---|
{rows}
- Connections: {t['connections']}.
"""
    open(os.path.join(d, "PROFILE.md"), "w").write(prof)
    for s in t["skills"]:
        sd = os.path.join(d, "skills", s["name"]); os.makedirs(sd, exist_ok=True)
        open(os.path.join(sd, "SKILL.md"), "w").write(f"---\nname: {s['name']}\ndescription: >-\n  {s['desc']}\n---\n{s['body'].strip()}\n")
    rd = os.path.join(d, "skills", t["slug"] + "-routines"); os.makedirs(rd, exist_ok=True)
    body = f"""---
name: {t['slug']}-routines
description: >-
  The exact name, schedule and prompt of every routine the {t['name']}
  template ships with, so a missing routine can be recreated word for word.
  Use when template-self-check finds a routine missing or the owner asks what
  this bot's routines do.
---
# {t['name']} routines

All start **paused**. Turn one on only after the owner says yes and the connections it needs work. Times are the owner's home time zone.
"""
    for r in t["routines"]:
        body += f"\n## {r['name']}\n- Schedule: {r['when']}.\n- Needs: {r['needs']}.\n- Prompt:\n```\n{r['prompt'].strip()}\n```\n"
    open(os.path.join(rd, "SKILL.md"), "w").write(body)
    return len(prof)

for t in packs.TEMPLATES:
    print(t["slug"], render(t))

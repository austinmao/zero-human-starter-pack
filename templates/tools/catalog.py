import os, re, sys
root = sys.argv[1]
order = ["orchestrator","factory","code","communications","calendar-meetings","files",
         "brand-writing","outreach","media-studio","records-disputes","events",
         "health","journal-learning","money","concierge","friend"]
rows = []
for slug in order:
    p = open(os.path.join(root, slug, "PROFILE.md")).read()
    name = p.splitlines()[0][2:]
    pack = re.search(r'v1(?:, (\w+) pack)?\)', p).group(1) or "Core"
    skills = re.search(r"^- Skills: (.*)\.$", p, re.M).group(1)
    routines = re.findall(r"^  \| ([^|]+?) \| ([^|]+?) \| [^|]+ \|$", p, re.M)
    routines = [f"{n} ({w})" for n, w in routines if n not in ("Name", "(none in v1)") and not n.startswith("---")]
    rows.append(f"| {name} | `{slug}` | {pack} | {skills} | {'; '.join(routines) or 'none'} |")
print("| Bot | Template | Pack | Skills it must have | Routines it must have (start paused) |")
print("|---|---|---|---|---|")
print("\n".join(rows))

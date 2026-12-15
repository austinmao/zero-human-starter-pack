# Bot templates (v1, Dec 2026)

Finished, generic bots for a Zero Human team. Each one is shared as a **GrokBot template link**: adding the link gives you your own copy of the bot with its instructions, skills and routines. Your logins, memory and chats are never part of a template, and you connect your own accounts afterwards.

These files are the source of each template. You don't need them to add a bot: the link carries everything. They are here so you can read what a bot does, and so a bot can restore a skill or routine that a copy dropped.

## Getting the links
Links are handed out directly by the Zero Human team. They are not listed on the Grok Bot Marketplace or in this repo. Then follow `prompts/15-add-bots-from-templates.md`.

## The templates
| Pack | Templates |
|---|---|
| Core | orchestrator, factory, code, communications, calendar-meetings, files |
| Growth | brand-writing, outreach, media-studio |
| Operations | records-disputes, events |
| Life (private) | health, journal-learning, money, concierge, friend |
Marketing, Sales and Front Door are coming in v2. Until then, build them with `prompts/14-add-more-bots.md`.

## What a template contains
```
templates/<slug>/PROFILE.md             the bot's instructions, ending in a "Template manifest"
templates/<slug>/skills/<skill>/SKILL.md   its own skills, including <slug>-routines (full routine text)
templates/_shared/skills/               skills every template bot also has
  team-rules           approvals, one owner per area, handoffs, proof
  template-self-check  the bot checks itself against its manifest, recreates missing routines paused
  humanizer            blader/humanizer (MIT, LICENSE included)
  voice-learning       Communications only
```
- **Generic.** No names. Your name, time zone and accounts go on the **owner card**, which your Orchestrator keeps and each bot asks for on its first run.
- **Every routine ships paused.** You turn routines on after your accounts are connected (the Orchestrator's setup, phase 4).
- **Under 12,000 characters** per bot. Safety, approval and privacy rules are written out in full in each bot's instructions.
- **Life bots stay private.** Health, Journal & Learning, Money, Concierge and Friend keep their data out of GitHub and the backup.

## Fixing bots you already have
If your Factory built your bots before templates existed, add the Factory template and ask it to run template-audit (prompt 15, part B). It lists what each bot is missing and offers the smallest fix.

## For maintainers
To change a template, edit its files, bump the version in its PROFILE.md (header and manifest) and in `factory/skills/template-audit` (catalog), update the template bot, and publish a new link. Pack templates are rendered from `templates/tools/packs.py` with `python3 templates/tools/render.py templates` (run from the repo root). The catalog table comes from `python3 templates/tools/catalog.py templates`.

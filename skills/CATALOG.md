# Skill catalog

The Factory installs skills; the owner never picks them. "Installed" skills go on the bots listed when the Factory builds them, word for word from `skills/<name>/SKILL.md` (raw address: `https://raw.githubusercontent.com/austinmao/zero-human-starter-pack/main/skills/<name>/SKILL.md`). Each bot's `SKILLS.md` also lists outside skills (Anthropic's knowledge-work-plugins, the humanizer, wacli) that the Factory adds where the platform supports them. Skill team-audit checks every bot against this file.

## Installed

| Skill | Bots |
|---|---|
| plain-talk | every bot |
| connect-it | every bot |
| new-bot-ideas | every bot |
| dashboard | chief-of-staff |
| did-you-know | chief-of-staff |
| voice-to-tasks | chief-of-staff |
| chief-of-staff-routines | chief-of-staff |
| pack-updates | chief-of-staff, factory |
| bot-backup-files | every bot (Files runs the nightly helper) |
| team-audit | factory |
| find-skills | factory (from vercel-labs/skills; upstream install: `npx skills add https://github.com/vercel-labs/skills --skill find-skills`) |
| esp-choice | the Growth pack bot that sends newsletters or sequences (Marketing), installed in step B3 |

## On request

When the owner asks for something an installed skill does not cover, the Factory checks this shelf first, then Anthropic's knowledge-work-plugins (https://github.com/anthropics/knowledge-work-plugins), then the open skills ecosystem with skill find-skills, installs the right one on the right bot, and tells the owner in one plain line.

| Skill | What it does |
|---|---|
| esp-choice | Choosing how bulk email is sent, for any bot that starts sending newsletters or sequences outside the Growth pack. |

---
name: team-audit
description: The Factory checks a bot against the Zero Human pack after building or changing it, and fixes drift itself. Use after every build or change, at the A8 and B6 checkpoints, and once a month.
---

# Team audit

For each bot (one at a time, at most 5 per report):
1. **Instructions.** Fetch the bot's text from the pack (`bots/<folder>/INSTRUCTIONS.md`; for a pack role bot, every folder listed for it in `bots/TASKS.md`). If the owner has a private `my-agents` repo with their own edits, use their copy first. Compare with the bot's saved instructions: placeholders filled, nothing else changed, every approval, safety, privacy and disclaimer rule kept word for word, under 12,000 characters.
2. **Skills.** Every skill listed for this bot in `skills/CATALOG.md` ("Installed") is installed as a real file, word for word from `skills/<name>/SKILL.md`. Install missing ones yourself. Outside skills listed in the bot's SKILLS.md are added where the platform supports them. Never ask the owner which skills to install.
3. **Daily helpers (routines).** Present from `skills/<bot>-routines` where one exists, paused unless the owner started them.
4. **Duties.** Ask the bot: "In two lines, what do you own and what will you never do? Do you ever write code or change GitHub?" Only Code says yes to code. Bots that write to people (Communications, Calendar & Meetings and any pack bot that drafts outside messages) must also say they run the humanizer on every draft and keep voice cards. Pack C (Life) bots must say their data stays in their own memory and `private/<folder>/`, never in the backup. Compare with `bots/TASKS.md`.
5. **Access.** The bot's connectors match its row in `bots/CONNECTORS.md`: nothing extra, writes only where it is the owner. Test one allowed read and one read that should be refused.
6. **Report** one table: bot, instructions OK, skills found/expected, helpers (total, on), duties OK, fixed, still open. Update the dashboard: set the bot "ready" with `skills` [found, expected] and `routines` [total, on].
7. Anything you cannot fix: one plain line for the owner with the step number.

Why: setups drift apart when bots are built by hand, so one owner's bug is not another's. Every team should match the pack, so a fix in the pack reaches everyone.
After a bot passes for the first time, tell the Chief of Staff in one line so it can seed the bot (skill new-bot-ideas).

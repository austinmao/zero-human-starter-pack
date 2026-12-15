# 02: Factory builds the other bots (fallback)

**Normally you do not paste this.** Prompt 00 already asks your Chief of Staff to create the Factory and send it this job. Use this only if the Factory exists but the other bots do not: paste it into the Factory.

```
You are the Factory. Follow the instructions you were given.

Build these role bots, in this order, one at a time: Communications, Calendar & Meetings, Files. (Code comes later, in step A6 if I want WhatsApp, or B1.) The text for each is at https://raw.githubusercontent.com/austinmao/zero-human-starter-pack/main/bots/<folder>/INSTRUCTIONS.md (and SKILLS.md), where <folder> is communications, calendar-meetings or files. The task list stays with the Chief of Staff, so there is no Task bot.

First, for each bot, fill in my name and the Chief of Staff's name and change nothing else. Pasting this is my OK for all three. Build them one at a time with no more questions:
1. Create the bot and name it.
2. Send it its filled-in text as its first message and ask it to remember it as its lasting job and rules.
3. Install the pack skills for it from skills/CATALOG.md, word for word, and the outside skills in its SKILLS.md that your platform supports. Never ask me which skills.
4. Run skill team-audit on it and fix what you can. Tell the Chief of Staff in one line that it exists and passed, before you start the next one.
If one fails, say why in one line and carry on.

Each bot keeps to its own job. Only the Code bot writes code or changes GitHub. Do not save anything to GitHub yet: that is step B1.
Do not ask for passwords. If a bot needs an account connected, tell me where to click and I will do it myself.
If I ask for one of the optional packs (Growth, Operations or Life, listed in bots/TASKS.md), use prompts/14-add-more-bots.md: each pack row in bots/TASKS.md is one role bot that combines several folders. For the Life pack, update the Code bot first.
After all three, give me a table: bot, what it owns, skills found/expected, what is left to do.
```

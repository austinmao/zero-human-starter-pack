# Zero Human Starter Pack

A set of ready-to-paste instructions that turn an agentic assistant (Grok Bot, or any similar system) into a small team of bots that run your email, calendar, tasks, messages and files.

You do not need to be technical. If you have used ChatGPT or Claude, you can do this.

## What you end up with

| Bot | Job |
|---|---|
| Orchestrator | The default bot. Takes your request, hands it to the right bot, keeps your one task list. |
| Factory | Builds and updates the other bots from the files in this pack. |
| Code | Writes and fixes files and small scripts. Saves your work to GitHub. |
| Communications | Email, WhatsApp and iMessage. Learns how you write, drafts in your voice, and is the only bot that sends, always after your OK. |
| Calendar & Meetings | Reads your calendars, finds time, drafts invites, sets up video meetings. |
| Files | Finds and organises files in Google Drive, Dropbox and similar. |

Bots are built **by role, not one per task**. Smaller jobs become skills on the bot that owns that area. Fewer bots means fewer bot-to-bot messages, which use up your allowance faster than anything else. Each bot's saved instructions stay under 12,000 characters, with longer procedures as skills.

Every bot can be connected to **more than one account** (for example, two Google calendars).

**Optional packs (Part 3).** When the core team works, add more role bots one pack at a time with `prompts/14-add-more-bots.md`: Growth (5 bots covering 12 jobs), Operations (3 bots covering 9 jobs) and Life (5 bots covering 9 jobs). Life bots keep their data private and out of the GitHub backup.

## Templates (recommended)

The bots now come as **template links**: finished bots with their skills and routines included. If you were given links, follow `prompts/15-add-bots-from-templates.md` instead of the quick start below. If your Factory already built bots that are missing skills or routines, part B of that prompt fixes them. Sources: `templates/`.

## Quick start

1. Sign up for Grok, pay for a plan that includes Grok Bot, and install the desktop app (x.ai/bot).
2. Open `START-HERE.md` (or the interactive guide) and follow Part 1.
3. Paste `prompts/00-paste-into-your-first-bot.md` into your first bot. It becomes your Orchestrator and builds the rest.
4. At the end, connect GitHub for a daily backup. Optional Part 2 moves your old Claude and ChatGPT work across. Optional Part 3 adds more bots.

## What is in this pack

- `bots/<name>/INSTRUCTIONS.md`: the text for each core bot, and the building blocks the Factory combines into pack role bots (`bots/TASKS.md` lists which).
- `bots/<name>/SKILLS.md`: skills worth adding to each bot, with links.
- `templates/`: the source of each template bot (instructions, skills, routines). See `templates/README.md`.
- `prompts/`: step-by-step prompts, from setup to moving your old ChatGPT and Claude knowledge across.
- `knowledge/`: where your own notes go, in your private copy only (Part 2). `knowledge/HOW-TO-EXPORT.md` explains how to get your work out of Claude and ChatGPT.

## Safety rules built into every bot

- A bot never asks for or stores a password. You log in yourself.
- A bot asks before it sends, pays for, deletes or shares anything.
- A bot says which account it is using every time.
- A bot never moves data from one account to another without asking.

## Licence

MIT. See `LICENSE`. Zero Human by Austin Mao.

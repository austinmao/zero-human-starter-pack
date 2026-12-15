# Zero Human Starter Pack

A set of ready-to-paste instructions that turn an agentic assistant (Grok Bot, or any similar system) into a small team of bots that run your email, calendar, tasks, messages and files.

You do not need to be technical. If you have used ChatGPT or Claude, you can do this.

## What you end up with

| Bot | Job |
|---|---|
| Chief of Staff | Your first hire and the one bot you talk to. Runs setup, hands each request to the right bot, keeps your task list and your dashboard. |
| Factory | Builds, updates and checks the other bots from the files in this pack. You never pick skills. |
| Code (engineering) | Your engineering bot. Writes files, scripts, web pages and small apps; installs Claude Code, Codex, Herdr and the engineering kit of skills; builds all front-end work with hallmark and runs gstack's design and engineering reviews and QA; backs your team up to GitHub (Part B). |
| Communications | Email, WhatsApp and iMessage. Learns how you write, drafts in your voice, and is the only bot that sends, always after your OK. |
| Calendar & Meetings | Reads your calendars, finds time, drafts invites, sets up video meetings. |
| Files | Finds and organises files in Google Drive, Dropbox and similar. |

Optional bots, added in Part B one pack at a time (`bots/TASKS.md` has the full list and which folders each combines):

| Pack | Bot | Job |
|---|---|---|
| Growth | Marketing | Campaign plans and reports, and your email campaigns in Resend (written in React Email, designed with hallmark, sent only on your yes). Also social, SEO, analytics and newsletter. |
| Growth | Sales | Call reminders, follow-up drafts, a simple pipeline log. |
| Growth | Brand & Writing | Each brand's voice, facts and claims; turns your brand files into DESIGN.md; longer drafts and edits. |
| Growth | Outreach | Media list, press, podcast and speaking pitches. |
| Growth | Media Studio | Talks and decks, videos with a spend cap. |
| Operations | Front Door | Answers from a help document, a brief before each client call. |
| Operations | Back Office | Invoice checks, legal log, HR and records. Never moves money or signs. |
| Operations | Events | Events from idea to debrief. |
| Life (private) | Health, Journal & Learning, Money, Concierge, Friend | Personal bots whose data stays private and out of GitHub. |

Bots are built **by role, not one per task**. Smaller jobs become skills on the bot that owns that area. Fewer bots means fewer bot-to-bot messages, which use up your allowance faster than anything else. Each bot's saved instructions stay under 12,000 characters, with longer procedures as skills.

Every bot can be connected to **more than one account** (for example, two Google calendars).

**Two parts.** Part A (steps A1 to A8) builds the core team and gets quick wins: inboxes sorted, the week laid out, files mapped, voice notes turned into tasks. Part B (B1 to B6) backs the team up to GitHub and, only if you want, adds optional packs: Growth (5 bots covering 12 jobs), Operations (3 bots covering 9 jobs) and Life (5 bots covering 9 jobs). Life bots keep their data private and out of the GitHub backup.

## Templates (recommended)

The bots now come as **template links**: finished bots with their skills and routines included. If you were given links, follow `prompts/15-add-bots-from-templates.md` instead of the quick start below. If your Factory already built bots that are missing skills or routines, part B of that prompt fixes them. Sources: `templates/`.

## Quick start

1. Sign up for Grok, pay for a plan that includes Grok Bot, and install the desktop app (x.ai/bot).
2. Paste `prompts/00-paste-into-your-first-bot.md` into your first bot. It becomes your Chief of Staff and runs the rest on its own, step by step, with a dashboard after each step. You only sign in, scan a QR code and say yes before anything is sent.
3. When Part A is done, say "start part b" to back up your team and add more bots. `START-HERE.md` has the whole walk-through.

## What is in this pack

- `bots/<name>/INSTRUCTIONS.md`: the text for each core bot, and the building blocks the Factory combines into pack role bots (`bots/TASKS.md` lists which).
- `bots/<name>/SKILLS.md`: the pack skills each bot always gets, and outside skills worth adding, with links.
- `runbooks/`: the setup steps the Chief of Staff runs: Part A (A1 to A8) and Part B (B1 to B6), with the rules for running on its own and never stalling (`runbooks/README.md`).
- `skills/`: the pack's own skills (plain talk, connecting services, the dashboard, ideas, team check-up and more), `skills/CATALOG.md` (which bot loads which) and `skills/SOURCES.md`.
- `dashboard/`: the pre-built progress dashboard. Bots fill in its data and never change its design (`dashboard/DESIGN.md`).
- `templates/`: the source of each template bot (instructions, skills, routines), an alternative way to build the team from shared template links. See `templates/README.md` and `prompts/15-add-bots-from-templates.md`.
- `prompts/`: prompts for doing a step by hand, and for moving your old ChatGPT and Claude knowledge across.
- `knowledge/`: where your own notes go, in your private copy only (step B2).
- `CHANGELOG.md`: what changed, one line per change. `knowledge/HOW-TO-EXPORT.md` explains how to get your work out of Claude and ChatGPT.

## Safety rules built into every bot

- A bot never asks for or stores a password. You log in yourself.
- A bot asks before it sends, pays for, deletes or shares anything.
- A bot says which account it is using every time.
- A bot never moves data from one account to another without asking.

## Licence

MIT. See `LICENSE`. Zero Human by Austin Mao.

# 14: Add more bots (optional packs)

**Normally you do not paste this.** Your Chief of Staff offers each pack in Part B (steps B3 to B5). Use this to add a pack by hand, after Part A is done. It adds **role bots** for more of your life and work, one pack at a time. Each role bot combines several jobs as skills, so the team stays small:

- **Pack A, Growth (5 bots):** Marketing (with social, SEO, analytics and newsletter), Sales, Brand & Writing, Outreach (with PR), Media Studio (presentations and video).
- **Pack B, Operations (3 bots):** Front Door (customer care and client prep), Back Office (finance prep, legal admin, HR, records), Events. Note taking becomes a skill of Calendar & Meetings.
- **Pack C, Life (5 bots):** Health (with workouts), Journal & Learning, Money, Concierge (trips, home errands, selling), Friend.

Add only the packs you will use. The core 6 plus all three packs is 19 bots, instead of 36 with one bot per job. Grok Bot may limit how many bots one account can have (a third party reports 50, which xAI has not confirmed). If it refuses, the Factory stops and tells you.

**Pack C is private.** Those bots keep what they know in their own memory and in a `private/` folder on the shared computer. It is never saved to GitHub and never in the daily backup. Because every bot shares one computer, this is a rule the bots follow, not a lock. Health, Journal & Learning and Money (and Friend) also say a plain-language disclaimer the first time they run: they are not therapy, medical advice or financial advice.

Open your Chief of Staff's chat in Grok Bot and paste the prompt below. There is no browser agent. Your Chief of Staff hands the building to the Factory.

```
Add one optional pack of bots to my team. Work from a checklist, not from memory. You hand the building to the Factory. Do not build bots yourself.

First ask me which pack: A Growth, B Operations or C Life. My answer is my OK to create every bot in that pack; do not ask again.

Rules:
- Never ask for or type a password. If a login or code is needed, tell me to do it myself.
- Do not send, pay, delete or share anything.
- Never overwrite or delete a bot that already exists. If a bot with the same name exists, skip it and say so. The one exception is the Code bot in Step 2, and only after my OK.
- If something looks different from what you expect, stop and describe it.
- Keep replies short. Show the checklist after every change.

Step 1. Read https://raw.githubusercontent.com/austinmao/zero-human-starter-pack/main/bots/TASKS.md
Under "Optional packs", copy the table for my pack as your checklist. Each row is one role bot and lists the folders it combines.

Step 2 (Pack C only). The Code bot needs a newer rule before any private bot exists. Ask the Factory to read https://raw.githubusercontent.com/austinmao/zero-human-starter-pack/main/bots/code/INSTRUCTIONS.md, fill in my name and your name, and tell me in one line what is new compared with the Code bot's current rules (it never backs up private folders or the notes of any Life bot). Ask me: "OK to update the Code bot?" and wait. After my OK, the Factory sends the Code bot the new text and asks it to remember it as its lasting rules, replacing the old. Touch no other existing bot.

Step 3. Ask the Factory to prepare every role bot in the pack: for each, fetch the INSTRUCTIONS.md and SKILLS.md of every folder in its row, fill in my name and your name, and write one text: who it is, what it owns, every approval, safety, privacy and disclaimer rule from every folder kept word for word (shared rules written once), and each folder's procedures as a skill on that bot. Old bot names become role names (see "Old names" in TASKS.md). Keep each text under 12,000 characters. A row marked "skill on Calendar & Meetings" adds a skill to that existing bot, no new bot. The Factory shows me one table: role bot, folders it combines, characters, any placeholder left, any rule it could not fit. Then carry on without waiting.

Step 4. The Factory adds any skills meant for existing bots, then creates the role bots one at a time, in the order in the table, never in parallel. For each: create it, send it its filled-in text as its first message, ask it to remember it as its lasting job and rules, install its pack skills from skills/CATALOG.md, run skill team-audit on it, mark it "created", and tell you in one line so you can seed it (skill new-bot-ideas). If one fails, mark it "failed", say why in one line, and carry on. If Grok Bot refuses to create more bots, stop, tell me how many exist, and ask me what to do.

Step 5. Show me the final checklist. Then follow the matching Part B step for this pack (B3 Growth, B4 Operations, B5 Life) from https://raw.githubusercontent.com/austinmao/zero-human-starter-pack/main/runbooks/README.md, from its sub-step c (ideas and connections).
```

What a good result looks like: every role bot in the pack shows "created", and your Chief of Staff shows each new bot's three ideas and asks which connections you want (steps B3 to B5 in `runbooks/`). For an independent check, run `prompts/09-check-my-bots.md` in a new chat. It needs a browser agent, so skip it if you do not use one.

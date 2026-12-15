# 09: Check that all your bots are done

**Optional.** The Chief of Staff already does a quick check of its team during setup. Use this for a second, independent check. Run it in a **new chat** with a browser agent (Claude in Chrome or ChatGPT agent mode), after setup. If you do not use a browser agent, skip this: your Chief of Staff already checked the team in Phase 1. It only looks. It changes nothing. A fresh chat matters: the agent that built the bots tends to say "done" about its own work.

Open Grok Bot in a tab and log in yourself first.

```
Check my Grok Bot bots: the core team, and any optional pack bots that exist. You are only looking. Do not create, edit, save, send or delete anything.

Rules:
- I am already logged in. Never ask for or type a password.
- Keep your replies short.

Step 1. Open https://raw.githubusercontent.com/austinmao/zero-human-starter-pack/main/bots/TASKS.md
Copy the "Core team" table (6 bots) as your checklist. Then, under "Optional packs", add every role bot that already exists in Grok Bot, with the folders it combines. Skip the packs I have not added. If you find a bot with an old name (see "Old names"), note it.

Step 2. For each bot on the checklist, in order:
1. Open it in Grok Bot. Does it exist? If not, mark "missing".
2. Read its saved instructions.
3. Fetch the INSTRUCTIONS.md of each of its folders from the address in TASKS.md.
4. Compare. For a core bot, the only allowed differences are my name and the default bot's name. For a pack role bot, every approval, safety, privacy and disclaimer rule in each of its folders must appear in its instructions or its skills; wording may be shorter, the rules may not be missing. Mark "matches", "differs" or "rule missing" (say where, in one line) or "placeholder left" (still shows [YOUR NAME] or [CHIEF OF STAFF NAME]). Note its length; over 12,000 characters is "too long".
5. Note which accounts, if any, the bot shows as connected.
6. Duties: only the Code bot may write code or change GitHub. Mark "duty problem" if any other bot's instructions say it writes code or changes GitHub, or if it has a GitHub account connected. Chief of Staff and Factory must hand that work to Code. Also check Communications mentions both WhatsApp (wacli) and iMessage, has both "My email voices" and "My messaging voices" with their How to learn steps, keeps email cards and chat cards apart, and has the humanizer pass. Check Calendar & Meetings has the humanizer pass. Mark "voice problem" if anything is missing. For every bot that writes text for other people (every Growth and Operations role bot, and the Life bots Health, Journal & Learning, Money, Concierge and Friend), check it has the humanizer rule. Where TASKS.md says it has voice cards, check it has them too. For each Life bot, check its instructions say its data stays in its own memory and a `private/<folder>/` folder, never GitHub, never the daily backup, never shared without asking. Mark "privacy problem" if not. Check Health, Journal & Learning and Money each say a plain-language disclaimer. Check the Code bot's instructions say it never saves `private/` folders.
If you can run sub-agents or extra tabs, use one per bot for steps 1 to 6. Otherwise go in order.

Step 3. Give me one table: bot, exists, instructions (matches, differs, rule missing, placeholder left, too long), accounts connected, duties (ok, duty problem, voice problem or privacy problem).

Step 4. Under the table, list in order what is still to do, with the one prompt or click for each. Say "all done" only if every bot on the checklist exists and matches. If you could not see something, say "could not check" instead of guessing.
```

What a good result looks like: one row per bot, every bot "matches", and a to-do list that is only about connecting accounts. Anything marked "missing", "differs", "rule missing", "placeholder left", "too long", "duty problem", "voice problem" or "privacy problem": paste the same bot's name back into prompt 00 (core team) or prompt 14 (a pack) and ask the agent to redo only that bot.

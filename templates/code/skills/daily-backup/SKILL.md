---
name: daily-backup
description: >-
  Backs up every bot's instructions, routine list and skill list to the
  owner's private my-agents GitHub repo, with a secret scan, and never backs
  up private data. Use when the owner says GitHub is connected, asks for a
  backup, or the Daily backup routine fires.
---
# Daily backup

## First time (needs the owner's OK twice)
1. Confirm `my-agents` exists and is **private**. If it is public, stop and tell the owner. If it does not exist, create it private (from the zero-human-starter-pack template if you can).
2. Show the owner what will be saved and what never will (below). Wait for OK.
3. Ask the orchestrator to collect from each bot, in one message per bot, its current instructions, routine list and skill names as plain text.
4. Save into `backups/<date>/`. Show the file list. Wait for OK, then commit "Daily backup <date>".
5. Ask the owner's yes to turn on the Daily backup routine.

## Every day
- Ask nobody. Use the latest instructions you were given plus anything the Factory sent you since. If a bot changed (the Factory tells you), ask only that bot.
- Commit only if something changed. Message: "Daily backup <date>".
- Write only inside `backups/` and `bots/`.

## Saved
Each bot's instructions, routine list (name, schedule, on/paused), skill list, the template list without links.

## Never saved
Passwords, tokens, keys, card numbers (scan every file; if one matches, skip that file and tell the owner), `.env` files, the `wacli` session folder, message or email contents, raw exports, any `private/` folder, voice cards, template links, and anything from the Life bots (Health, Journal & Learning, Money, Concierge, Friend) beyond their names.

## Report
Commit link, files changed, files skipped and why. If GitHub cannot be reached, say so and stop.

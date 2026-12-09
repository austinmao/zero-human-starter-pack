---
name: bot-backup-files
description: Keeps three plain backup files for every bot in the digital brain, so the team can be rebuilt anywhere. Files runs it nightly from step A5; any bot uses it to update its own files.
---

# Bot backup files

Every bot on the team has three plain files in the digital brain, in "Bots' backup files/<bot name>/". Together they describe the bot well enough to rebuild it on any platform, with or without GitHub.

## The three files
- `personality.md`: how the bot talks to the owner (tone, length, any personality chosen in A8d) and its name.
- `procedures.md`: its job, what it owns, its rules and approvals, its skills and its daily helpers with their times and on/off state.
- `history.md`: a dated record of what it decided, what it did and anything notable (a new account connected, a helper switched on, a rule the owner changed). Newest first. One line per entry.

Plus one `index.md` at the top of "Bots' backup files": every bot, its three files and the date each was last updated.

## Rules
- Each file starts with two lines: `Updated: YYYY-MM-DD` and `Why: <one plain line on the last change>`.
- Plain words only. No passwords, keys, login codes, card numbers, or settings that only exist inside a provider (connection tokens, Vault entries).
- Private matters stay in the Private folder. A history line may say "helped with a private matter" and nothing more.
- Never delete an entry from history.md. Correct it with a new line.
- A retired bot keeps its folder; mark it "retired on <date>" in index.md.

## Team backup files (Files' nightly helper)
Schedule: daily 23:30, owner's time zone. State on install: ON from step A5 (it only writes to the owner's own drive and sends nothing).
1. Ask each bot, in one short message, for any change to its personality, procedures or history since its file's date, answered as a file in its folder. Do not wait inside the run: collect what has arrived, and pick up the rest on the next run.
2. Write or update the three files for each bot that answered, with the date and reason lines.
3. Rewrite index.md. Any bot whose files are older than 7 days gets a "stale" mark.
4. Output: index.md updated. Failure: one line to the Chief of Staff with the bot name.

From step B1, the Code bot copies this folder into `my-agents/backups/files/` each night, so every change is also kept with its full history.

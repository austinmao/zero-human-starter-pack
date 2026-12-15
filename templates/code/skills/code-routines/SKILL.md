---
name: code-routines
description: >-
  The exact name, schedule and prompt of every routine the Code template ships
  with, so a missing routine can be recreated word for word. Use when
  template-self-check finds a routine missing or the owner asks what the Code
  bot's routines do.
---
# Code routines

All start **paused**. Turn one on only after the owner says yes. Times are the owner's home time zone.

## Daily backup
- Schedule: every day at 23:30.
- Prompt:
```
Run the daily-backup skill ("Every day" section). Only write inside backups/ and bots/ in the private my-agents repo. Commit only if something changed. If GitHub cannot be reached, tell the owner in one line and stop. If the backup ran and nothing needs the owner, stay quiet.
```

## Weekly tool check
- Schedule: Sundays at 10:00.
- Prompt:
```
For each tool in tools.md, run its harmless test (version or help text). Update the last test result. Tell the owner only about tools that fail, with the bot that depends on each. If everything passes, stay quiet.
```

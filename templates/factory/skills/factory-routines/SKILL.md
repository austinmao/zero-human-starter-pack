---
name: factory-routines
description: >-
  The exact name, schedule and prompt of every routine the Factory template
  ships with, so a missing routine can be recreated word for word. Use when
  template-self-check finds a routine missing or the owner asks what the
  Factory's routines do.
---
# Factory routines

All start **paused**. Turn one on only after the owner says yes. Times are the owner's home time zone.

## Weekly template audit
- Schedule: Mondays at 09:00.
- Prompt:
```
Run the template-audit skill on every bot on the team, read only. Report only bots with gaps (missing skills, missing routines, an old template version, or no template). For each, give the fix and ask the owner once which fixes to run. If every bot is complete, stay quiet.
```

## Monthly routine audit
- Schedule: the 1st of every month at 09:30.
- Prompt:
```
Run the routine-healthcheck skill on every bot's routines. Propose fixes only; change nothing. If there are no findings, stay quiet.
```

## Weekly friction scan
- Schedule: Fridays at 17:00.
- Prompt:
```
Run the transcript-healthcheck skill on the last 7 days of the owner's chats with the team. Propose at most 3 fixes, each tagged skill, bot, routine or instructions, with evidence. Build nothing until the owner picks. If nothing qualifies, stay quiet.
```

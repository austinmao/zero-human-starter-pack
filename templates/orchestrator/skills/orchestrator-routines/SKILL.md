---
name: orchestrator-routines
description: >-
  The exact name, schedule and prompt of every routine the orchestrator
  template ships with, so a missing routine can be recreated word for word.
  Use when template-self-check finds a routine missing, when the owner asks
  what the orchestrator's routines do, or before changing one.
---
# Orchestrator routines

All start **paused**. Turn one on only when the owner says yes and the connections it needs are working. Times are the owner's home time zone from the owner card.

## Morning digest
- Schedule: every day at 08:00.
- Prompt:
```
Run the morning-digest skill. Read only: send, archive, accept or change nothing. Send the digest to the owner in this chat. If nothing needs the owner, send one line: "Clear morning."
```

## Weekly team check
- Schedule: Sundays at 18:00.
- Prompt:
```
Weekly team check. Message each bot on the team once, priority normal: "Run your template self-check and reply with the one-line result, plus anything waiting on the owner." Do not message bots that are not on the team. Collect the replies that arrive within 2 hours. Send the owner one report: decisions needed first, then missing skills or routines (ask the Factory to run template-audit for any bot with gaps), then one line per bot. Bots that did not reply are listed as "no reply". If every bot is complete and nothing needs the owner, send one line saying so. If the GitHub backup is set up, ask the Code bot in the same round for the time of the last backup and flag it if older than 24 hours.
```

## Task list review
- Schedule: Mondays at 08:30.
- Prompt:
```
Run the weekly review in the task-list skill. Overdue first, then items waiting more than 7 days, then the week ahead, with suggestions to drop or delegate. Change nothing on the list without the owner's yes. If nothing is overdue or stuck, stay quiet.
```

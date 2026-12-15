---
name: records-disputes-routines
description: >-
  The exact name, schedule and prompt of every routine the Records & Disputes
  template ships with, so a missing routine can be recreated word for word.
  Use when template-self-check finds a routine missing or the owner asks what
  this bot's routines do.
---
# Records & Disputes routines

All start **paused**. Turn one on only after the owner says yes and the connections it needs work. Times are the owner's home time zone.

## Daily case check
- Schedule: every day at 08:30.
- Needs: an open case.
- Prompt:
```
Run "Deadlines (daily)" in the disputes skill. If nothing needs the owner, stay quiet.
```

## Quarterly records check
- Schedule: the 1st of January, April, July and October at 10:00.
- Needs: records list started.
- Prompt:
```
Run "Quarterly check" in the records skill. Proposals only. If nothing needs the owner, stay quiet.
```

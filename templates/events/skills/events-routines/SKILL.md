---
name: events-routines
description: >-
  The exact name, schedule and prompt of every routine the Events
  template ships with, so a missing routine can be recreated word for word.
  Use when template-self-check finds a routine missing or the owner asks what
  this bot's routines do.
---
# Events routines

All start **paused**. Turn one on only after the owner says yes and the connections it needs work. Times are the owner's home time zone.

## Daily event check
- Schedule: every day at 09:00.
- Needs: an upcoming event.
- Prompt:
```
Run "Daily check" in the event-plan skill for events in the next 14 days. If nothing needs the owner, stay quiet.
```

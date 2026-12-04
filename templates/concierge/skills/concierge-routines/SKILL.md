---
name: concierge-routines
description: >-
  The exact name, schedule and prompt of every routine the Concierge
  template ships with, so a missing routine can be recreated word for word.
  Use when template-self-check finds a routine missing or the owner asks what
  this bot's routines do.
---
# Concierge routines

All start **paused**. Turn one on only after the owner says yes and the connections it needs work. Times are the owner's home time zone.

## Daily trip check
- Schedule: every day at 08:00.
- Needs: an upcoming trip.
- Prompt:
```
Run "Reminders" in the trips skill for trips in the next 14 days. If nothing needs the owner, stay quiet.
```

## Weekly errands
- Schedule: Saturdays at 10:00.
- Needs: renewals list started.
- Prompt:
```
Check the renewals list and open orders and returns (errands and shopping skills). Tell the owner only what is due in the next 14 days. If nothing needs the owner, stay quiet.
```

---
name: money-routines
description: >-
  The exact name, schedule and prompt of every routine the Money
  template ships with, so a missing routine can be recreated word for word.
  Use when template-self-check finds a routine missing or the owner asks what
  this bot's routines do.
---
# Money routines

All start **paused**. Turn one on only after the owner says yes and the connections it needs work. Times are the owner's home time zone.

## Weekly money check
- Schedule: Mondays at 09:00.
- Needs: bills list started.
- Prompt:
```
Run "What is due" and "Cash view" in the bills skill. Send the owner 5 lines at most. If nothing needs the owner, stay quiet.
```

## Monthly tax calendar
- Schedule: the 1st of every month at 09:00.
- Needs: tax setup done.
- Prompt:
```
Run "Monthly check" in the tax-calendar skill. If nothing needs the owner, stay quiet.
```

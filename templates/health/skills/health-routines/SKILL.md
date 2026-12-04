---
name: health-routines
description: >-
  The exact name, schedule and prompt of every routine the Health
  template ships with, so a missing routine can be recreated word for word.
  Use when template-self-check finds a routine missing or the owner asks what
  this bot's routines do.
---
# Health routines

All start **paused**. Turn one on only after the owner says yes and the connections it needs work. Times are the owner's home time zone.

## Morning health brief
- Schedule: every day at 07:30.
- Needs: a wearable (optional).
- Prompt:
```
Run the daily part of the health-brief skill (Sundays: add the weekly review). Send it only to the owner in this chat. No health details to any other bot. If nothing needs the owner, stay quiet.
```

## Evening training plan
- Schedule: every day at 20:00.
- Needs: training setup done.
- Prompt:
```
Run "Evening plan" in the training-log skill. Tell the owner tomorrow's plan in 3 lines. Ask Calendar & Meetings for a block only if the owner has said they want blocks. If nothing needs the owner, stay quiet.
```

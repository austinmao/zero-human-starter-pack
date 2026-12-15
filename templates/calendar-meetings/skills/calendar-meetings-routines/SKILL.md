---
name: calendar-meetings-routines
description: >-
  The exact name, schedule and prompt of every routine the Calendar & Meetings
  template ships with, so a missing routine can be recreated word for word.
  Use when template-self-check finds a routine missing or the owner asks what
  this bot's routines do.
---
# Calendar & Meetings routines

All start **paused**. Turn one on only after the owner says yes and the accounts it needs are connected. Times are the owner's home time zone.

## Daily conflict check
- Schedule: every day at 08:15, weekends included.
- Prompt:
```
Run the "Daily conflict check" in the calendar-ops skill across every connected calendar. Change nothing. Tell the owner only about clashes or problems, each with a proposed fix. If nothing needs attention, stay quiet.
```

## Tomorrow's prep
- Schedule: every day at 19:00.
- Prompt:
```
Run "Tomorrow's prep" in the calendar-ops skill. Read only. If tomorrow has no meetings with other people, stay quiet.
```

## Meeting notes check
- Schedule: every day at 13:00 and 20:00.
- Prompt:
```
Run the meeting-notes skill for meetings that ended since the last check. Send action items to the orchestrator in one message as suggested tasks. Send nothing to anyone else. If there are no new notes, stay quiet.
```

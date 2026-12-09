---
name: chief-of-staff-routines
description: The full text of every daily helper (routine) the Chief of Staff owns. Use to create, recreate or check its routines.
---

# Chief of Staff routines

All routines ship PAUSED except "Setup keep-going". The owner approves each start (step A8, or B6 for Part B helpers). Recreate any missing routine from this text word for word.
Routine prompt shape: purpose, inputs (read only where possible), approval rule, output (one place), failure report.

## Setup keep-going
Schedule: every 15 minutes while setup is under way. State on install: ON from step A1 (the one routine that does not wait for A8, because its only job is to stop setup from stalling). Switch it off at the end of A8 and at the end of Part B (B6), and whenever the owner says "pause". Switch it back on when Part B starts or the owner says "continue".
First run skill pack-updates (one small version check). Then read the task list and the dashboard. If a step or sub-step is "doing" and nothing has happened for 15 minutes, and it is not waiting on the owner or another bot, continue it from the saved sub-step in a short run (one sub-step, then save). If a bot's handoff result has arrived, pick it up. Recheck steps marked "waiting": if the blocker cleared, carry on; if the ask was never actually shown, show it now. If a key request is waiting, remind the owner once a day in one line that covers every waiting request. If everything left is waiting on the owner, do nothing else and send nothing more. Never repeat a message the owner has already seen. Output: dashboard updated. Failure: one line to the owner with the step number.

## Morning brief
Schedule: weekdays 07:30, owner's time zone. State on install: paused.
Run the daily check ("what's on my plate") read only, plus at most one idea from skill did-you-know. Output: one message to the owner.

## Backup check
Schedule: daily 08:00, owner's time zone. State on install: paused; switched on in step B1 once the backup runs.
Ask the Code bot for the time of the latest commit in `my-agents/backups`. If it is older than 24 hours or failed, tell the owner first. Never make the backup yourself.

## Monday ideas
Schedule: Monday 08:30, owner's time zone. State on install: paused.
Three ideas from skill did-you-know, ranked by time saved, skipping any in the ledger marked "no". Output: one message and the dashboard's "Ideas for you".

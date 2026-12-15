---
name: routine-healthcheck
description: >-
  Use when auditing every bot's scheduled and event routines for waste (too
  frequent, token-heavy, duplicate, dead, noisy when empty, or scheduled against
  the team's cadence rules), before creating a new standing routine, or when a
  standing routine-audit wake fires. Reports fixes; edits nothing.
---
# Routine healthcheck

Find routines that cost more than they return and propose one fix per finding. Do not edit, pause or create any routine until the user picks the fix.

## Inventory
1. List every bot (id and name) from the bot profiles.
2. For each bot, collect its routines: name, trigger (cron with time zone, or event), enabled or paused, and the prompt. Sources, best first: the routine files if they are readable; the bot's own routine list from its latest self-report; the Routines line in its instructions. Mark each routine "verified" (seen in routine files or the bot's own list) or "documented only".
3. For the last 7 days, count each routine's wakes and how many ended with a message, using the transcript tools. Note runs that failed or retried.

## Flags
One line per hit: bot, routine, flag, evidence, fix.
- **Too frequent.** Denser than hourly, or more runs than the job's data changes. Prefer a coarser schedule or an event trigger (new email, new message, webhook).
- **Token-heavy.** Long prompts, full-history reads, or a standing routine on a bot whose chat is already very long. Fix: narrow the window, read summaries, or move the job to a small dedicated bot.
- **Noisy when empty.** The prompt does not say to stay quiet when nothing changed, or recent runs sent "no change" filler.
- **Dead or duplicate.** Paused for weeks, never fires, past its end condition, or the same job on two bots.
- **Against the cadence rule.** Compare each digest, brief or report routine with the team's written cadence rule (for example "daily, weekends included"); flag weekday-only schedules and "on Monday include the weekend" wording.
- **Undocumented.** A live routine missing from the bot's Routines line, or a documented one that does not exist.
- **Script-able poll.** Polls, fetches or diffs on a schedule and mostly finds nothing new. Fix: ask the Code bot to build a small script check that wakes the bot only when there is something to act on.

## Report
- No hits: send nothing.
- Otherwise: one short table (bot, routine, flag, evidence, fix, recommended yes/no), worst cost first, then the routines checked and how many were documented only.
- Apply nothing from the report. Each picked fix goes to the owning bot through the normal revise flow and its approval rule.

## Before creating a new routine
First decide whether a script can do the polling and diffing . Give it the coarsest useful schedule, a stay-quiet-when-empty line, and the team's cadence rule; put a standing sweep on a small dedicated bot rather than a long-running chat.

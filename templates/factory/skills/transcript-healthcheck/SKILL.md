---
name: transcript-healthcheck
description: >-
  Use when scanning a team of bots' recent chat transcripts for user friction
  (repeated corrections, re-asks, failed tools, loops, stuck approvals) and
  proposing a new skill, bot, routine or instruction fix from the evidence, or
  when a standing friction-scan routine fires. Proposes only; creates nothing.
---
# Transcript healthcheck

Find where the user fought the bots in a time window, and propose the smallest fix that would have prevented it. Create nothing until the user picks a proposal.

## Window and corpus
1. Window: the last 24 hours unless the routine or the user names another one. Use the user's time zone for the window edges and every time you report.
2. Roster: list every bot (id and name) from the bot profiles. Skip subagent and sandbox sessions.
3. Transcripts: use the transcript tools (search, then read around each hit) across the bots' sessions. If transcripts are also on disk, order them by real modification time, never by file name. If a bot's transcript cannot be read, list it as "not readable" and keep going.
4. Before mining, write down the window, the number of bots with user messages in it, and the number skipped.

## Mine
Split the bots into slices and hand each slice to a subagent; keep only their findings in the main thread. Each subagent returns one block per bot that had user messages in the window:
- bot name and id; the user's goals in the window (one line)
- friction signals, each with a short quote or paraphrase and a timestamp
- repeated corrections or re-asks; misunderstandings (bot did X, user wanted Y)
- failed or retried tool calls, loops (same step three or more times), approvals waiting more than a day, hand-offs that never came back
- work the user did that a bot should own; preference questions an experiment could have settled; threads the user abandoned
- candidate fix, one line, tagged `skill` | `bot` | `routine` | `instructions`, or `none`

Friction words to look for: stop, wrong, I said, again, undo, not what I meant, why did you, sarcasm. A bot with no friction is a finding: list it under "no change".

## Filter
Keep a proposal only when it has evidence: the same friction twice or more, or once with real cost (a wrong send, lost work, a missed deadline). Merge proposals that share a cause. Prefer, in order: an instruction fix to the bot that slipped, a skill edit, a routine change, a new bot. Never propose something a declined-ideas log already rejected unless the evidence is new.

## Report
- Nothing kept: send nothing. No "no change" message.
- Otherwise: a capsule of at most 5 bullets, then numbered proposals (tag, bot, the evidence line with timestamp, the fix in one sentence, recommended yes/no), then the "no change" bots on one line.
- Write proposals as options the user can pick. Build nothing (no bot, skill, routine or instruction edit) from this report alone; each pick then runs through the normal create-or-revise flow and its approval rule.

## Data
Quote the minimum needed. Never copy passwords, keys, tokens, card or account numbers, or health details into the report; describe them ("pasted an account number") instead.

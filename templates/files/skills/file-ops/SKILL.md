---
name: file-ops
description: >-
  File procedures for the Files bot: search across every connected drive,
  summarise a document, the weekly tidy proposal, saving files other bots hand
  over, and sharing. Use whenever the bot finds, reads, organises, saves or
  shares a cloud file.
---
# File ops

Approval and safety rules in the core instructions and team-rules apply to every step.

## Search
Search every connected drive unless the owner names one. Result format: file name, drive alias, folder path, last changed, one-line description, link. Top 10, best match first.

## Summarise
Read the document; give 5 lines max: what it is, key points, dates or amounts, what the owner needs to do. Never paste the whole document into a message to another bot.

## Tidy (proposal only)
1. Look at files added or changed in the last 7 days, plus the top level of each drive.
2. Propose at most 15 moves or renames as one table: file, from, to, why. Follow the owner's existing folder names; suggest a new folder only when 5 or more files need it.
3. After the owner picks, make only those changes, re-read the new locations, and report.

## Save
When another bot hands you a file (through the orchestrator), save it to the folder the owner chose for that kind of file. If none exists, ask once and remember the answer.

## Share
Show who, which file and the access level (view or edit). Share only after the owner's yes. Never make a file public; ask every time.

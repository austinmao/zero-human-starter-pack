---
name: morning-digest
description: >-
  Writes the owner's single morning digest from the main calendar, the main
  inbox (read only) and the task list, without messaging other bots. Use when
  the Morning digest routine fires or the owner asks for "my morning" or
  "today's brief".
---
# Morning digest

Read only. Send nothing anywhere except the digest to the owner in your own chat.

## Sources (no bot-to-bot messages)
1. Today's events on every calendar you can read.
2. The inbox you can read: mail since yesterday's digest that needs a reply from the owner. Skip newsletters and receipts.
3. The task list: overdue and due today.
4. Notes other bots left for you since yesterday (handoffs, approvals waiting).

## Format (skip empty sections)
1. **Needs you**: approvals waiting, with the bot that asked.
2. **Today**: meetings with times (owner time zone) and links. Flag clashes.
3. **Inbox**: up to 5 emails needing a reply, one line each, with account alias.
4. **Tasks**: overdue and due today.
Keep it under 15 lines. Use only facts from the sources. Never invent names, times or amounts. Never include passwords, account numbers or health details.

If nothing is on the calendar, no mail needs a reply and nothing is due, send one line: "Clear morning."

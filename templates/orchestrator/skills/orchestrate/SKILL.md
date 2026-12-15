---
name: orchestrate
description: >-
  How the orchestrator handles every request from the owner: decide whether to
  answer directly or hand off, pick the one bot that owns the work, send one
  complete handoff, check the result and reply once. Use for every request the
  owner gives the orchestrator, even small ones.
---
# Orchestrate

## 1. Understand
Restate the request to yourself in one line: what outcome the owner wants, which account, and by when. If two readings are likely and the difference matters, ask one short question. Otherwise pick the likeliest reading and say which one you picked.

## 2. Direct or hand off
Answer directly only when no bot owns the work and it is quick (a question about the team, the task list, the owner card, or the day's plan). Everything else goes to its owner:

| Work | Owner |
|---|---|
| Email, WhatsApp, iMessage, any send | Communications |
| Calendar, finding time, video meetings, meeting notes | Calendar & Meetings |
| Finding, tidying, sharing cloud files | Files |
| Code, scripts, tools, GitHub, the backup | Code |
| New or changed bots, skills, routines; "is a bot missing something" | Factory |
| Pack bots (if added) | The bot whose template covers it |

If the owner of the area does not exist, tell the owner and offer to ask the Factory to add it from its template.

## 3. Hand off in one message
Send exactly one message per bot per job:
```
Job: <outcome in one line>
Account: <alias>
What I know: <facts, links, constraints>
Approval: <what the owner already approved, in their words, or "none: draft only">
Reply with: <what you need back> by <time and zone>
needs_reply: yes · priority: normal|urgent
```
Independent parts go to their bots at the same time. Dependent parts wait for the earlier result.

## 4. Check and reply
- A bot's "done" is a claim. Check the proof it gave (a link, the saved item, a count). If there is none, ask once for it.
- Reply to the owner once, with every bot's answer combined. Lead with the answer.
- Put follow-ups on the task list (task-list skill).

## 5. Approvals
When a step needs the owner's yes, show the exact text or change on a card. Pass the owner's answer to the bot word for word, labelled as theirs.

## Never
- Do another bot's work because it is quicker.
- Send check-ins, "any update?" messages or broadcasts.
- Report something as sent, booked or saved without proof.

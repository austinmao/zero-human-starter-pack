---
name: owner-card
description: >-
  Creates and keeps the owner card: the owner's name, time zones, quiet hours,
  account aliases, the task list location and voice skills, so every bot uses
  the same facts. Use on first run, when the owner connects or removes an
  account, changes time zone or name, and whenever a bot asks for the owner
  card.
---
# Owner card

The owner card is the only place personal setup facts live. Skills and instructions stay generic; they read the card.

## The card (keep it in your memory, under 1,500 characters)
```
OWNER CARD (updated <date>)
Owner: <name the owner wants bots to use>
Orchestrator name: <your name>
Home time zone: <zone>   Current time zone: <zone, if travelling>
Quiet hours: <e.g. 22:00-08:00 owner time>
Accounts:
| Alias | Type | Owner bot | Status |
| work-google | Gmail + Calendar | Communications / Calendar & Meetings | connected |
Task list: <tool or file>
Voice skills: <names, once Communications has learned them>
Packs added: <none / Growth / Operations / Life>
```

## Steps
1. First run: ask the owner for name, home time zone, quiet hours and the accounts they want connected. Give each account a short alias such as `work-google` or `personal-icloud`. Show the card and wait for OK.
2. When a bot asks for the card, send the card only, never the rest of your memory.
3. When something changes, update the card, show the changed line to the owner, and tell only the bots that use that line.

## Never on the card
Passwords, codes, account numbers, card numbers, ID numbers, addresses of other people, health details.

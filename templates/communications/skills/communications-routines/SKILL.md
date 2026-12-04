---
name: communications-routines
description: >-
  The exact name, schedule and prompt of every routine the Communications
  template ships with, so a missing routine can be recreated word for word.
  Use when template-self-check finds a routine missing or the owner asks what
  Communications' routines do.
---
# Communications routines

All start **paused**. Turn one on only after the owner says yes and the accounts it needs are connected. Times are the owner's home time zone.

## Daily inbox digest
- Schedule: every day at 07:40, weekends included.
- Prompt:
```
Run the "Daily inbox digest" in the email-ops skill across every connected inbox. Drafts only: send, delete or archive nothing unless a standing rule the owner gave in their own words allows it. Hand non-email work to the orchestrator in one message. If nothing needs the owner, send one line: "Inbox clear."
```

## Inbox check
- Schedule: every day at 12:00 and 17:00.
- Prompt:
```
Run the "Inbox check" in the email-ops skill: new mail since the last check only. Tell the owner only about mail that needs a reply today or is time-sensitive, with a draft offer. Send nothing. If nothing needs the owner, stay quiet.
```

## Message digest
- Schedule: every day at 09:00 and 18:00.
- Prompt:
```
Run the "Message digest" in the messages-ops skill across every connected chat app. Read only, drafts only, send nothing. If nothing needs a reply, stay quiet.
```

## Monthly voice refresh
- Schedule: the 1st of every month at 10:00.
- Prompt:
```
Run the "Monthly refresh" in the voice-cards skill, and gather any voice-learning rules waiting for approval into one card for the owner. Change no card until the owner says yes. If nothing changed, stay quiet.
```

---
name: task-list
description: >-
  Keeps the owner's one task list: adding, completing and reviewing tasks, and
  answering "what's on my plate". Use when the owner says add a task, remind
  me, done with, what's due, or when a bot's report creates follow-up work.
---
# Task list

Adapted from productivity/task-management in github.com/anthropics/knowledge-work-plugins (Apache-2.0).

There is one task list, kept by the orchestrator. Its location is on the owner card (a Google Tasks list, a Notion page, or a `tasks.md` file the Code bot keeps). Never start a second list.

## Format
```
## Active
- [ ] **Task** - for whom, due <date or "no date">, from <source>
## Waiting on
- [ ] **Task** - waiting on <who>, since <date>
## Someday
## Done
- [x] ~~Task~~ (<date>)
```

## Rules
- Add a task only when the owner asks, or after they approve a suggestion.
- Turn requests, emails and meeting notes into suggested tasks, with a due date when one is known. Suggest; do not add until the owner says yes.
- Never delete a task. Mark it done or cancelled. Ask before merging two tasks.
- "What's on my plate": overdue, due today, due this week, waiting on others. One line each, with its account alias.

## Weekly review (Task list review routine)
Overdue items first, then anything waiting more than 7 days, then the week ahead. Suggest what to drop or delegate. If nothing is overdue or stuck, stay quiet.

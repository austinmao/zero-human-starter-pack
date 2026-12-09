# Calendar & Meetings: skills

## Zero Human pack skills (always installed)
plain-talk, connect-it, new-bot-ideas, bot-backup-files. The Factory installs these word for word from `skills/<name>/SKILL.md` in the pack (see `skills/CATALOG.md`). They are not optional.

## Outside skills

Names checked in https://github.com/anthropics/knowledge-work-plugins and https://github.com/blader/humanizer on 25 Nov 2026.

| Skill | Where | Why |
|---|---|---|
| `humanizer` | https://github.com/blader/humanizer (MIT) | Removes the signs of AI writing from invite text and messages. |
| `sales/schedule-meeting` | knowledge-work-plugins | Finds a time and drafts the invite. |
| `productivity/memory-management` | knowledge-work-plugins | Remembers your meeting preferences, such as no calls before 9am. |

Connector note: you connect each calendar and meeting account yourself in your platform's settings. See `prompts/05-connect-more-accounts.md`. If your platform cannot install a skill, the rules in `INSTRUCTIONS.md` still apply.

# Communications: skills and tools

## Zero Human pack skills (always installed)
plain-talk, connect-it, new-bot-ideas, bot-backup-files. The Factory installs these word for word from `skills/<name>/SKILL.md` in the pack (see `skills/CATALOG.md`). They are not optional.

## Outside skills

Names checked in https://github.com/anthropics/knowledge-work-plugins and https://github.com/blader/humanizer on 25 Nov 2026.

| Skill or tool | Where | Why |
|---|---|---|
| `humanizer` | https://github.com/blader/humanizer (MIT) | Removes the signs of AI writing from every draft. Run it before you show a draft. |
| `partner-built/brand-voice/brand-voice-enforcement` | knowledge-work-plugins | Checks a draft against a written voice guide. Use it with your voice cards. |
| `small-business/inbox-manager` | knowledge-work-plugins | Sorts an inbox and drafts replies for approval. |
| `customer-support/draft-response` | knowledge-work-plugins | Drafts replies to customer and client emails. |
| `sales/inbox-sweep` | knowledge-work-plugins | Sweeps an inbox for what needs action. |
| `partner-built/slack/slack-messaging` | knowledge-work-plugins | Writes clear Slack messages. Drafts only. |
| `enterprise-search/search` | knowledge-work-plugins | Finds a message, thread or past conversation across connected tools. |
| `wacli` | https://github.com/openclaw/wacli (docs at https://wacli.sh) | Reads, searches and sends WhatsApp from a terminal. The Code bot installs it. |
| iMessage in the Grok Bot desktop app | Grok Bot desktop app on a Mac | Reads and sends iMessage. Turn it on in the app. |

Notes
- `wacli` is a third-party tool, not made by WhatsApp or Meta.
- The Code bot installs and maintains every tool. Communications uses a tool only after the Code bot says it is installed and tested.
- You connect each mailbox and chat app yourself. See `prompts/05-connect-more-accounts.md`. If your platform cannot install a skill, the humanizer and voice rules in `INSTRUCTIONS.md` still apply.

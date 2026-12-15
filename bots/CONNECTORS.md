# Connectors: who may use which app

The target for every bot. Default is **off**: a bot gets an app only if it has a mark here. Role bots and owners match `bots/TASKS.md`.

**R** read only. **W** read and write: this bot owns that app's writes. A dash means off. **Msg** is agent messaging (on Grok Bot: SendToAgent); it is not an app and is on for every bot. **Prompt-only** means the platform cannot enforce the limit (a browser session the owner logs in to, or one folder inside a connected account), so it is only a rule in the bot's text and the weaker safeguard.

| Bot | Email | Calendar | Drive / Dropbox | Chats | GitHub, Vercel, Supabase, DNS | Email service (Resend) | Web | Other |
|---|---|---|---|---|---|---|---|---|
| Chief of Staff | R | R | R | - | - | - | R | The task list W (its own) |
| Factory | - | - | R (pack and backup files) | - | - | - | R | - |
| Communications | W | R | - | W | - | - | - | - |
| Calendar & Meetings | R | W | - | - | - | - | - | Zoom, Teams, Meet, Calendly W; meeting notes R |
| Files | - | - | W | - | - | - | - | - |
| Code (engineering) | - | - | - | - | W | R (keys live in Vercel, not the bot) | R | Shared work folder W, prompt-only |
| Marketing | - | - | R | - | - | W (domain, audiences, broadcasts) | R | Social accounts and business listing W, prompt-only; analytics R |
| Sales | R | R | R | - | - | - | R | - |
| Brand & Writing | - | - | R | - | - | - | R | - |
| Outreach | - | - | R | - | - | - | R | - |
| Media Studio | - | - | R | - | - | - | R | Video tool W with a spend cap, prompt-only |
| Front Door | R | - | R | - | - | - | - | Help document R, contact list R |
| Back Office | R | - | R | - | - | - | R | Accounting tool R, payroll R, bank exports R. Never moves money or signs. |
| Events | - | R | R | - | - | - | R | - |
| Health | - | R | - | - | - | - | - | Own `private/health/` W, prompt-only |
| Journal & Learning | - | R | - | - | - | - | R | Own `private/journal-learning/` W, prompt-only |
| Money | - | - | - | - | - | - | R | Own `private/money/` W, prompt-only. No trades. |
| Concierge | R | R | - | - | - | - | R | Own `private/concierge/` W; grocery site W, prompt-only. Never books or pays. |
| Friend | - | R | - | - | - | - | - | Own `private/friend/` W, prompt-only |

## Owners (the one list)

Other files in the pack point here and do not restate it.

- **Email (one-to-one) and chats:** Communications is the only bot that sends.
- **Email campaigns to a list:** Marketing, from the email service, only after the owner's yes to that campaign.
- **Calendar, video meetings, Calendly:** Calendar & Meetings.
- **Drive and Dropbox file changes** (create, edit, move, share, delete): Files.
- **GitHub, hosting, database, DNS:** Code. DNS is new records only.
- **The task list:** Chief of Staff.
- **Social accounts and the business listing:** Marketing (prompt-only).
- **Bots themselves** (build, change, retire): Factory, saving files through Code and Files.

## The rules behind the table

1. **Least privilege, set in the platform.** Set each bot's connector limits in its own settings: which apps, read only or read and write, which account. A line in a bot's text is not a security boundary.
2. **One owner per app with side effects**, as above. A Drive connection grants edit, create and share together, so any file edit is a Drive write: bots read their working files directly and send edits to Files. If the platform can limit a bot to one folder, it may write to that folder only.
3. **Reads are direct.** Bots read email, calendars and files themselves, read only, on the right account. They ask the owner only for a write. Exception: chats stay behind Communications because they are private; it gives a short summary, never message bodies, and logs who asked and why.
4. **Keys.** One connection can serve several bots when the platform enforces a separate limit for each. A bot never sees, prints or stores a key. Keys live in the Vault or the hosting service's environment variables.
5. **Messages, not files.** A bot asks an owner to write by sending a real agent message. A job is running only after that message was sent. A shared log file records what happened; it is never how a job is handed over.
6. **Widening access needs the owner's yes.** The Factory and the Chief of Staff show the change and wait.
7. **Test both ways.** After setting limits, give each bot one allowed read and one read in an app that is off. The second must be refused by the platform, not just by the bot.
8. If the platform cannot set limits per bot, say so plainly, keep this table, use one account per area, and treat the rules as the weaker safeguard.

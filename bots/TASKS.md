# Task list: the team, by role

Bots are built by **role**, not one per task. A role bot owns one area and does the smaller jobs in it as skills. That keeps the team small and cuts bot-to-bot messages, which use up your allowance faster than anything else.

The Chief of Staff is your first bot (`prompts/00-paste-into-your-first-bot.md`). It creates the Factory. The Factory builds the rest in this order, following the setup steps in `runbooks/README.md`: Part A builds the first five, Part B adds Code (or step A6, if you want WhatsApp) and the optional packs. The same list is used by skill team-audit and the check-back prompt (`prompts/09-check-my-bots.md`). Which skills each bot loads: `skills/CATALOG.md`.

Raw file address for each folder: `https://raw.githubusercontent.com/austinmao/zero-human-starter-pack/main/bots/<folder>/INSTRUCTIONS.md` (and `SKILLS.md`).

## Core team: 6 bots

Bots may carry a personal name with the role in brackets, such as "Jack (Calendar)".

| # | Step | Bot | Folder | Owns |
|---|---|---|---|---|
| 1 | A1 | Chief of Staff | chief-of-staff | The default bot. Takes requests, hands them to the right bot, keeps the one task list and the dashboard, runs setup. |
| 2 | A2 | Factory | factory | Builds, updates and checks (team-audit) the other bots. |
| 3 | A3 | Communications | communications | Email, WhatsApp (wacli) and iMessage. Learns your voices. The only bot that sends. |
| 4 | A4 | Calendar & Meetings | calendar-meetings | Calendars, finding time, invites, video meetings. The only bot that writes to the calendar. |
| 5 | A5 | Files | files | Files in Google Drive, Dropbox and similar. |
| 6 | A6 or B1 | Code (engineering) | code | Files, scripts, web pages and apps, installing tools (Claude Code, Codex, Herdr and the engineering kit), GitHub, the backup. |

## Old names

Older versions of this pack had one bot per task. Wherever you see an old name, read it as its role:

| Old bot | Now |
|---|---|
| Email, Messaging | Communications |
| Calendar, Meetings, Note taker | Calendar & Meetings |
| Drive | Files |
| Task | Chief of Staff |
| Orchestrator | Chief of Staff |
| Marketing, Social, SEO, Analytics, Newsletter | Marketing |
| Brand, Writing | Brand & Writing |
| PR, Outreach | Outreach |
| Presentation, Video | Media Studio |
| Customer care, Client prep | Front Door |
| Finance prep, Legal admin, HR, Records | Back Office |
| Health, Workout | Health |
| Journal, Learn | Journal & Learning |
| Investment | Money |
| Trip planner, Home errands, Selling | Concierge |

## Optional packs (Part B, steps B3 to B5; or prompt 14)

Three packs sit on top of the core team. Nobody has to add them. Each is set up with `prompts/14-add-more-bots.md`, one pack at a time. In the packs, each **folder is a building block**, not a bot: the Factory combines the folders in a row into one role bot. Each folder's procedures become a skill on that bot, and every approval, safety, privacy and disclaimer rule from every folder is kept word for word. Each bot's saved instructions stay under 12,000 characters.

### Pack A: Growth (12 jobs, 5 bots)
| # | Role bot | Folders it combines | Owns |
|---|---|---|---|
| A1 | Marketing | marketing, social, seo, analytics, newsletter | Campaigns, email campaigns in the email service (Resend), the content calendar and posts, listings and reviews, the morning numbers digest, newsletter issues. |
| A2 | Sales | sales | Call reminders, follow-up drafts, a simple pipeline log. |
| A3 | Brand & Writing | brand, writing | Each brand's voice, facts and claims; longer drafts and edits. |
| A4 | Outreach | pr, outreach | Media list, press pitches, podcast and speaking pitches. |
| A5 | Media Studio | presentation, video | Talks and decks in stages, videos with a spend cap. |

### Pack B: Operations (9 jobs, 3 bots plus one skill)
| # | Role bot | Folders it combines | Owns |
|---|---|---|---|
| B1 | Front Door | customer-care, client-prep | Answers from a help document, a brief before each client call. |
| B2 | Back Office | finance-prep, legal-admin, hr, records | Invoice checks and cash summary (never moves money), legal log and deadlines (not legal advice), HR, records. |
| B3 | Events | events | Events from idea to debrief. |
| B4 | (skill on Calendar & Meetings) | note-taker | Finding, tagging and routing meeting notes. Read only. No new bot. |

Video meetings are already part of the core Calendar & Meetings bot.

### Pack C: Life (private tier; 9 jobs, 5 bots)
| # | Role bot | Folders it combines | Owns |
|---|---|---|---|
| C1 | Health | health, workout | Appointments, doctor questions, a workout plan and log. No diagnosis, not medical advice. |
| C2 | Journal & Learning | journal, learn | A private daily journal (not therapy) and one lesson a day. |
| C3 | Money | investment | Learning about investing. No advice, no trades. |
| C4 | Concierge | trip, home, selling | Planning trips (never books), groceries and renewals (stops before paying), selling or clearing out things. |
| C5 | Friend | friend | Staying in touch with people I care about. |

Every Life bot keeps its data in its own memory and its own `private/<folder>/` folder. Never GitHub, never the daily backup, never shared with another bot without asking. Each says a plain-language disclaimer the first time it runs.

## When a job gets its own bot

A job gets its own bot only if it needs its own context, is shared with different people, has its own approvals or schedule, or clearly does worse as a skill. Everything else is a skill on the role bot that owns that area. Grow a bot by adding skills and reference files, not by adding bots.

## Who does what (one owner per area)

- **Code is the only bot that writes code or changes GitHub.** Every other bot hands code and GitHub requests to Code, through the Chief of Staff.
- **Communications is the only bot that sends** one-to-one email or messages. Other bots hand it drafts. The one exception: Marketing sends email campaigns to a list from the email service (Resend), only after the owner's yes to that campaign.
- **Code builds all front-end work with hallmark** and runs gstack's reviews: plan-design-review before design work, plan-eng-review before back-end work (both autonomous: take the recommendation, log it, don't ask), and /qa plus /design-review before the owner sees anything.
- **Calendar & Meetings is the only bot that writes to the calendar.**
- The Factory builds bots but saves their files through Code.
- Communications keeps separate voice cards for email and for chats (one person, many people) and runs the humanizer on every draft. Calendar & Meetings runs the humanizer on invite text. The Factory gives new bots the same rule when they write text for people.
- The Chief of Staff hands work out in one message per job and keeps the task list. It does not do other bots' work.
- **Growth (Pack A)** bots plan and draft. Brand & Writing owns each brand's approved voice and facts. Marketing supplies the numbers. Nothing goes public, out or into a paid tool without my yes. Sending is Communications.
- **Operations (Pack B)** bots prepare and check. They never move money, sign, file or delete. Back Office reviews health, results and legal claims for the other bots.
- **Life (Pack C)** bots keep their own data private (see above). They are never saved to GitHub or the daily backup.

Who may use which app, and the one list of owners: `bots/CONNECTORS.md`. Routing lines for the Chief of Staff: `bots/ROSTER.md`, tested with `bots/ROUTING-TESTS.md`.

## Status values

`todo` > `drafted` (text fetched and filled in) > `created` (saved in Grok Bot) > `verified` (check-back prompt matched it).

## The same four jobs for every bot

1. **Fetch** the bot's `INSTRUCTIONS.md` from the address above.
2. **Fill in** `[YOUR NAME]` and `[CHIEF OF STAFF NAME]`. For a pack role bot, combine its folders as above. Change nothing else.
3. **Create** the bot in Grok Bot and paste the filled text into its instructions. Save.
4. **Record** the status in your checklist. Do not paste the bot's text into the chat again.

## Order and limits

- Fetch and fill in all of the bots in the set you are doing (the core team, or one pack) first. This part can run in parallel (one sub-agent or one tab per bot) if your agent supports it.
- Creating bots in Grok Bot happens **one at a time**, in the order above. Never in parallel on the same login.
- Never ask for or type a password. Never click Buy, Subscribe, Upgrade, Send, Delete or Share.
- Connecting accounts (email, calendar and so on) is yours to do after the bots exist. See `prompts/05-connect-more-accounts.md`. WhatsApp is `prompts/10-connect-whatsapp-wacli.md`.
- After connecting, run the **read-only test**: `prompts/11-read-only-connection-test.md`. It sends, creates and deletes nothing.
- Then set up the **daily backup** (step B1, `prompts/12-set-up-daily-backup.md`). The Code bot does the backup. The Chief of Staff checks it each morning.

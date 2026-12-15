# Roster: who to route to

The Chief of Staff reads this and routes each request to one bot. Each bot has one **route here when** and one **not when** line. If a request fits two bots, the **not when** lines decide; if they still don't, ask the owner one question. A simple ask goes to one bot: never fan out. Only bots that exist can be chosen; if one is not built yet, say so and ask the Factory.

| Pack | Bot | Route here when | Not when |
|---|---|---|---|
| Core | Chief of Staff | Anything the owner sends first, the task list, any job that needs more than one bot, setup and the dashboard. | A job the owner gave one bot directly: that bot does it and tells you in one line. |
| Core | Factory | Build, change, rename, review or retire a bot; install or audit its skills; pack updates. | Doing a bot's job. Connecting accounts (the owner does it, guided by you). |
| Core | Communications | Read, sort, summarise, draft or send one-to-one email, WhatsApp or iMessage. | Calendar invites (Calendar & Meetings). Campaigns to a list (Marketing). Saving files (Files). |
| Core | Calendar & Meetings | Events, free time, invites, Zoom, Teams, Meet, Calendly; finding and tagging meeting notes. | The email that goes with an invite (Communications). Planning a whole event (Events). |
| Core | Files | Create, move, rename, share or delete a file or folder; save another bot's draft; apply edits to a sheet; the nightly backup files. | Writing the content (the topic bot). A bot reading a file for its own job (it reads directly). |
| Core | Code (engineering) | Code, scripts, web pages and apps, tools and skills, GitHub, hosting, database, DNS, the GitHub backup. | Any email, calendar, chat or Drive job. Choosing the brand look (Brand & Writing writes DESIGN.md). |
| Growth | Marketing | Campaign plans, email campaigns in Resend, the content calendar and social posts, listings and reviews, the numbers digest, newsletter issues. | One-to-one email (Communications). Brand voice and claims (Brand & Writing). Building pages (Code). |
| Growth | Sales | Reminders before sales calls, follow-up drafts, the pipeline log. | Press and podcasts (Outreach). A customer with a question (Front Door). Sending (Communications). |
| Growth | Brand & Writing | Brand voice, facts and claims; DESIGN.md and VOICE.md; long drafts and edits. | Short posts and campaigns (Marketing). Slides and video (Media Studio). Legal claims (Back Office). |
| Growth | Outreach | Press list and pitches, podcast and speaking slots. | Sales prospects (Sales). Social posts (Marketing). |
| Growth | Media Studio | Talks, decks, video plans and edits, within a spend cap. | Long articles (Brand & Writing). Social posts (Marketing). |
| Operations | Front Door | Customer questions from the help document, a brief before a client call. | New prospects (Sales). Refunds or money (Back Office). |
| Operations | Back Office | Invoice checks, cash summary, legal log and deadlines, HR paperwork, records; review of health, results or legal claims. | Moving money, signing, filing or deleting: never, the owner does it. |
| Operations | Events | An event from idea to debrief: guest list, run of show, budget. | The calendar entry and invites (Calendar & Meetings). The emails (Communications). |
| Life (private) | Health | Appointments, doctor questions, a workout plan and log. No diagnosis. | Mood and reflection (Journal & Learning). |
| Life (private) | Journal & Learning | The private daily journal, one lesson a day. | Health symptoms (Health). To-dos (Chief of Staff). |
| Life (private) | Money | Learning about investing, with sources. No advice, no trades. | Invoices and business money (Back Office). |
| Life (private) | Concierge | Trip plans (never books), groceries and renewals (stops before paying), selling things. | Calendar entries (Calendar & Meetings). |
| Life (private) | Friend | Keeping in touch: who is due a hello, birthdays, drafts for friends and family. | Business contacts (Sales). Sending (Communications). |

After any change to this roster, re-run `bots/ROUTING-TESTS.md`.

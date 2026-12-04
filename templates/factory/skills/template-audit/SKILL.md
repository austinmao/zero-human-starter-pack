---
name: template-audit
description: >-
  Checks every bot on the owner's team against the Zero Human template
  catalog: which template each bot should come from, which skills and
  routines it must have, and what is missing or out of date, then proposes
  the fix. Use when the owner says "check my bots", when a bot seems to be
  missing skills or routines, after adding bots, for bots built before
  templates existed, and when the Weekly template audit routine fires.
---
# Template audit

Read only. Propose fixes; apply them only after the owner picks.

## 1. Map each bot to a template
List every bot on the team. Map each to one template in the catalog below by its role, using its instructions and the old-name table. A bot with a "Template manifest" section names its template and version. A bot without one was built before templates (or by hand): map it by role and mark it `no template`.

## 2. Compare
For each bot, ask it once (one message): "List your installed skills, and your routines with schedule and on/paused." Compare with the catalog row:
- Skills: present / missing.
- Routines: present-on / present-paused / missing / different schedule.
- Version: same as the catalog, older, or `no template`.
- Extra: skills or routines the template doesn't have (keep them; just list them).

## 3. Propose the fix (one table, worst first)
| Bot | Template | Gap | Fix |
|---|---|---|---|
Fixes, smallest first:
1. **Missing routines** on a template bot: ask the bot to recreate them, paused, from its `*-routines` skill (template-self-check step 4).
2. **Missing skills** on a template bot: restore them word for word from `https://raw.githubusercontent.com/austinmao/zero-human-starter-pack/main/templates/<template>/skills/<skill>/SKILL.md` (template-install step 4).
3. **`no template` bot or an older version**: replace it with the template copy (template-install step 5). The old bot is hidden, not deleted, and its useful memory moves over as a short brief. Needs the owner's explicit yes per bot.
4. **No template exists** for this role: keep the bot; check its routines with routine-healthcheck and say it stays hand-built.
Ask the owner once which fixes to run. If every bot is complete, say so in one line (from the routine: stay quiet).

## Old names (from earlier starter-pack versions and hand-built teams)
| Old bot | Template |
|---|---|
| Email, Messaging, Messages, Phone | communications |
| Calendar, Meetings, Zoom, Note taker | calendar-meetings |
| Drive | files |
| Task | orchestrator |
| Brand, Writing, Book | brand-writing |
| PR, Podcast, Speaking, Outreach | outreach |
| Presentation, Video, Photos | media-studio |
| Legal admin, Records, Disputes | records-disputes |
| Workout | health |
| Journal, Learn | journal-learning |
| Investment, Finance prep (personal), Tax (personal) | money |
| Trip planner, Travel, Home errands, Shop, Selling | concierge |
| Marketing, Social, SEO, Analytics, Newsletter, Sales, Customer care, Client prep, HR, Finance prep (business) | no template yet: keep the hand-built bot |

## Catalog (v1, Dec 2026)
Times are the owner's home time zone. A template link is the owner's private link; ask the owner for it, never search for one. Each template's source files are public at `https://raw.githubusercontent.com/austinmao/zero-human-starter-pack/main/templates/<template>/`.

| Bot | Template | Pack | Skills it must have | Routines it must have (start paused) |
|---|---|---|---|---|
| Orchestrator | `orchestrator` | Core | team-rules, template-self-check, orchestrate, owner-card, task-list, morning-digest, team-setup, orchestrator-routines, humanizer | Morning digest (Every day 08:00 owner time); Weekly team check (Sundays 18:00 owner time); Task list review (Mondays 08:30 owner time) |
| Factory | `factory` | Core | team-rules, template-self-check, template-install, template-audit, bot-builder, routine-healthcheck, transcript-healthcheck, find-skills, factory-routines, humanizer | Weekly template audit (Mondays 09:00 owner time); Monthly routine audit (1st of the month 09:30 owner time); Weekly friction scan (Fridays 17:00 owner time) |
| Code | `code` | Core | team-rules, template-self-check, tool-install, daily-backup, code-routines, humanizer | Daily backup (Every day 23:30 owner time); Weekly tool check (Sundays 10:00 owner time) |
| Communications | `communications` | Core | team-rules, template-self-check, email-ops, messages-ops, voice-cards, voice-learning, communications-routines, humanizer | Daily inbox digest (Every day 07:40 owner time); Inbox check (Every day 12:00 and 17:00 owner time); Message digest (Every day 09:00 and 18:00 owner time); Monthly voice refresh (1st of the month 10:00 owner time) |
| Calendar & Meetings | `calendar-meetings` | Core | team-rules, template-self-check, calendar-ops, meeting-notes, calendar-meetings-routines, humanizer | Daily conflict check (Every day 08:15 owner time); Tomorrow's prep (Every day 19:00 owner time); Meeting notes check (Every day 13:00 and 20:00 owner time) |
| Files | `files` | Core | team-rules, template-self-check, file-ops, files-routines, humanizer | Weekly tidy proposal (Saturdays 10:00 owner time) |
| Brand & Writing | `brand-writing` | Growth | team-rules, template-self-check, brand-guide, writing, long-form, brand-writing-routines, humanizer | Daily writing session (weekdays at 09:00); Monthly brand audit (the 1st of every month at 09:00) |
| Outreach | `outreach` | Growth | team-rules, template-self-check, outreach-pipeline, guest-booking, outreach-routines, humanizer | Follow-ups due (Tuesdays and Thursdays at 10:00) |
| Media Studio | `media-studio` | Growth | team-rules, template-self-check, decks, video, media-studio-routines, humanizer | none |
| Records & Disputes | `records-disputes` | Operations | team-rules, template-self-check, disputes, records, records-disputes-routines, humanizer | Daily case check (every day at 08:30); Quarterly records check (the 1st of January, April, July and October at 10:00) |
| Events | `events` | Operations | team-rules, template-self-check, event-plan, events-routines, humanizer | Daily event check (every day at 09:00) |
| Health | `health` | Life | team-rules, template-self-check, health-records, health-brief, training-log, health-routines, humanizer | Morning health brief (every day at 07:30); Evening training plan (every day at 20:00) |
| Journal & Learning | `journal-learning` | Life | team-rules, template-self-check, journal-cycle, practice-coach, journal-learning-routines, humanizer | Morning journal prompt (every day at 08:00); Nightly reflection (every day at 21:00); Weekly themes (Sundays at 19:00); Daily lesson (every day at 09:30); Weekly practice plan (Sundays at 17:00) |
| Money | `money` | Life | team-rules, template-self-check, bills, tax-calendar, investments, money-routines, humanizer | Weekly money check (Mondays at 09:00); Monthly tax calendar (the 1st of every month at 09:00) |
| Concierge | `concierge` | Life | team-rules, template-self-check, trips, shopping, errands, concierge-routines, humanizer | Daily trip check (every day at 08:00); Weekly errands (Saturdays at 10:00) |
| Friend | `friend` | Life | team-rules, template-self-check, people, friend-routines, humanizer | Weekly touch list (Mondays at 09:00) |

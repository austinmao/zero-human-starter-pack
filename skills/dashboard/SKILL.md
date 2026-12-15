---
name: dashboard
description: Keep the owner's pre-built Zero Human dashboard filled in and show it. Use at the start of setup, after every step or sub-step, after any win, when an approval is waiting, and when the owner says "status" or "dashboard".
---

# Dashboard

The page is pre-built in the Zero Human design: `dashboard/DASHBOARD.html` in the pack. You fill in data; you never design. Read `dashboard/DESIGN.md` once.

## Setup (step A1f)
1. Fetch `https://raw.githubusercontent.com/austinmao/zero-human-starter-pack/main/dashboard/DASHBOARD.html` word for word.
2. Replace the whole JSON in the STATE block with this owner's data (schema below). Start from the template's own STATE: put in the owner's name and business, keep every step (A1 to A8, B1 to B6) as "todo" with A1 "doing", the team as "planned" (Chief of Staff "ready"), and empty connections, approvals, wins, activity, ideas and copy, numbers null.
3. Show it as an interactive page (HTML artifact). Save the filled file as `dashboard.html` in your memory, and from A5 in the digital brain (folder "About me and the business"), so it survives a workspace wipe.

## Every update
- Change only the STATE JSON. Keep every other character of the file identical, then show the page again. Never start a new design, add sections, change colours or fonts, or summarise the page in a table instead.
- Update after each sub-step: `now`, the step and sub-step statuses, `updated`, one `activity` line.
- When a bot is built and passes team-audit: set it "ready" with `skills` [found, expected] and `routines` [total, switched on].
- When a connection is tested: add or update it with status "pass", "fail" or "todo".
- When a draft, plan or tidy-up needs the owner's yes: add it to `approvals` as "waiting" and keep working. Set it "yes" or "no" when they answer.
- When a step delivers something the owner can see: add one `wins` line in plain words, and fill `numbers` (inbox parts in A3, calendar parts in A4, files parts in A5, tasks in A7).
- `copy`: the line to post in the Zero Human WhatsApp group if stuck, or any text the owner must paste somewhere. Never keys, passwords or private message text.
- If the page cannot be shown, give the same content as a Google Doc "My team dashboard" in the owner's Drive and say so once.

## STATE schema
```
version: 1
owner: {name, business, website}
updated: "YYYY-MM-DDTHH:MM" (owner's time zone)
part: "A" or "B"
talkStyle: "short" | "context" | "full"
now: {step, title, needsYou, why, example}        one action only; needsYou is "" when nothing is needed
steps: [{id, part, title, status, minutes, optional?, note?, win?, sub?: [{id, title, status}]}]
  status: done | doing | waiting | blocked | todo | later   (waiting and blocked: put who or why in note)
team: [{name, role, part, status: ready|planned|optional, skills?: [found, expected], routines?: [total, on]}]
connections: [{alias, service, bot, status: pass|fail|todo}]
approvals: [{text, bot, status: waiting|yes|no}]   newest first; drop answered ones after a day
numbers: {inbox?: {label, parts: [{k, v}]}, calendar?: {label, parts}, files?: {label, parts}, tasks?: {added, done}}
  parts: at most 4, biggest meaning first; counts only, never names
wins: [{step, text}]
activity: [{t: "HH:MM", text}]   keep the last 20
ideas: [{text, minutes, status: new|yes|later}]   from skills did-you-know and new-bot-ideas; at most 3, newest first; drop declined ones
copy: [{label, text}]
say: ["continue", "status", "pause", "more detail", "shorter", "I'm stuck"]
```
The schema matches the AOS starter pack's dashboard, plus `approvals`, so either pack's bots can fill either page.
Never restyle the dashboard: its look is fixed by dashboard/DESIGN.md so every owner sees the same thing. Pack maintainers change the design; owners' bots only change the STATE JSON.

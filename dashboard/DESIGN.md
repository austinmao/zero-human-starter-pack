# Zero Human dashboard design

The dashboard is pre-built. Every owner gets the same page, in the Zero Human brand, so anyone helping them (in the Zero Human WhatsApp group or on a call) can understand it at a glance. The Chief of Staff fills in data only (skill dashboard).

## The one rule
Change only the JSON in the STATE block of `DASHBOARD.html`. Never change the CSS, the HTML, the script, the colours, the fonts, the layout or the wording of headings. If something cannot be shown with the fields in the schema, put it in `activity` or `copy`, and tell the Factory so the pack can be updated.

## Brand tokens (Zero Human design system, light theme "Paper")
| Token | Value | Use |
|---|---|---|
| paper / paper-raised / paper-sunk | #F1F0EA / #FAF9F5 / #E7E5DC | page, cards, tracks and inner tiles |
| ink / ink-2 / ink-muted | #141414 / #3A3A36 / #5E5D57 | headlines, body, captions |
| line | #D9D7CE | borders |
| signal-orange | #FF5A1F | the human only: "waiting on you" and the owner's own approvals |
| signal-blue | #2F6BFF | an agent doing work: "doing now" |
| signal-pink / signal-violet | #FF2E88 / #8B3DFF | blocked; second chart series |
| Fonts | Inter Tight 800 (titles), Host Grotesk (body), Atkinson Hyperlegible Mono (step numbers) | |
| Radius | 16px cards, 8px tiles | |

Rules from the brand: about 75% paper, 15% ink, 10% colour or less. Progress and selection are shown in ink. Colour is never text and never the only cue: every status has a word, every chart a legend and a "Show as table" view. Orange means the human and nothing else.
Chart series order (fixed): ink, signal-blue, signal-violet, ink-muted.

## What the page shows
1. Header: business, owner, website, last update; Part A / Part B switch.
2. "What I need from you": the current step number, one action, why, what to expect. Says "Nothing right now" when the team is just working.
3. Progress ring and a status bar (done, doing, waiting, blocked, to do) with minutes of the owner's time.
4. Four numbers: steps done, team members ready, connections working, wins.
5. Waiting for your yes: the approvals list.
6. Steps: filterable by status; click a step to open its sub-steps (A3a, A3b...).
7. Charts from `numbers` (inbox breakdown, week, Drive), each with hover counts and a table view.
8. Connections, by nickname, with status.
9. The team: each bot, its role, how fully it is set up, daily helpers on.
10. Wins, recent activity, ideas for you, text to copy, words the team listens for.

Wording on the page is plain: "team members", "fully set up", "daily helpers", "checked without changing anything". No skills, routines, audits or aliases.

## Interaction
Hover any bar segment for its count. Click Part A / Part B, filter chips, a step row, "Show as table", Copy. Nothing on the page sends or changes anything.

# Zero Human setup steps

The Chief of Staff runs these from the one pasted prompt (`prompts/00-paste-into-your-first-bot.md`), in order and on its own. It goes from step to step without asking the owner to confirm or say "done", and shows the dashboard after each step. It stops only for what only the owner can do (sign in, click Connect, scan a QR code) or for a yes on a send, publish, delete, booking or payment, and carries on by itself once it sees that the owner has done it. Questions with a sensible default use the default and name it in one line. Drafts and plans waiting for a yes go on the dashboard's approvals list while the work continues. The owner can say "pause" any time and "continue" later.

## Part A: your team and quick wins (about 90 minutes, a few sittings)
No GitHub, no website, no code. Just a small team that saves time from day one.

| Step | File | Bot | What the owner gets |
|---|---|---|---|
| A1 | part-a/A1-meet-your-chief-of-staff.md | Chief of Staff | A chief of staff that knows them and how they like to be spoken to; the dashboard |
| A2 | part-a/A2-factory.md | Factory | The builder that makes and checks every other bot |
| A3 | part-a/A3-email.md | Communications | Every inbox sorted; what needs a reply; drafts in their voice |
| A4 | part-a/A4-calendar.md | Calendar & Meetings | The week laid out, clashes found, focus time |
| A5 | part-a/A5-files.md | Files | Drive mapped; a tidy plan |
| A6 | part-a/A6-messages.md | Communications (Code installs the WhatsApp helper) | WhatsApp and iMessage drafts in their voice (optional) |
| A7 | part-a/A7-voice-notes.md | Chief of Staff | Voice notes and recorded calls turned into tasks |
| A8 | part-a/A8-checkpoint.md | Factory, Chief of Staff | Everything checked, daily helpers on, celebration, choose what's next |

## Part B: grow your team (only if the owner chooses; "start part b")
| Step | File | Bot | What the owner gets |
|---|---|---|---|
| B1 | part-b/B1-backup.md | Code | The team's instructions backed up to a private GitHub folder every night |
| B2 | part-b/B2-bring-your-ai-work.md | Chief of Staff | Old Claude and ChatGPT projects turned into notes the team reads (optional) |
| B3 | part-b/B3-growth-pack.md | Factory | Marketing, Sales, Brand & Writing, Outreach, Media Studio (optional) |
| B4 | part-b/B4-operations-pack.md | Factory | Front Door, Back Office, Events (optional) |
| B5 | part-b/B5-life-pack.md | Factory | Private helpers: Health, Journal & Learning, Money, Concierge, Friend (optional) |
| B6 | part-b/B6-checkpoint.md | Factory, Chief of Staff | Everything checked, new helpers on, celebration |

## How every step works
- Fetch each step fresh from `https://raw.githubusercontent.com/austinmao/zero-human-starter-pack/main/runbooks/<file>` when you start it, never from memory.
- Mark it "doing" on the dashboard (skill dashboard) and work through it on your own. When the owner must act, follow skill plain-talk: one instruction, the step number first (such as "A3c"), why, what, exact clicks, an example. Then check for yourself that it worked and carry on; never ask them to say "done".
- Connecting a service: skill connect-it. Ask which one they use (choices, recommendation first), post its connection card, then check it yourself read only and mark pass or fail. Never ask the owner to open another app and read you a status.
- Owner-only moments (sign in, click Connect, scan a QR code) are the only stops. Drafts, voice cards and tidy plans that need a yes go on the dashboard as approvals and the work continues; act on them when the owner answers.
- If a step must wait on someone, mark it "waiting on [who]" and go to the next step that does not depend on it. Never ask for something the owner has not been sent.
- If a step fails twice, mark it "blocked", give the owner one line with the step number to post in the Zero Human WhatsApp group, and move on.
- After every bot is built or changed, the Factory runs skill team-audit. The owner never chooses skills.
- After every new bot passes team-audit, the Chief of Staff seeds it with skill new-bot-ideas: three ideas shown to the owner without pausing setup.
- End every step the plain-talk way: what they now have, one idea from skill did-you-know, then go straight on to the next step (unless the owner said "pause").
- Nothing is sent, published, deleted, booked or paid without the owner's yes.

## Never stall
Grok Bot ends a long run on its own ("The agent stopped before the request was done"), so work in small pieces:
- One lettered sub-step (A3c) per run of work, then save progress to the task list and the dashboard (step, sub-step, what is next) before starting the next one.
- Never think for minutes in one go. Split big jobs (a whole inbox, a whole Drive) into batches of about 50 items and save after each batch.
- Never wait inside a run for another bot's reply. Hand the job over in one message with a file name for the result, mark the sub-step "waiting on [bot]", and go on with the next sub-step that does not need it. Pick the result up when it arrives.
- Never block on something the owner might send later (a voice note, a file, a recording). Say how to send it, mark the step "ready when you are", and move on.
- Setup keep-going: during setup the Chief of Staff runs the daily helper "Setup keep-going" (skill chief-of-staff-routines). If a run stopped part-way, it picks up from the saved sub-step without the owner typing anything. It is switched on in A1, off at the end of A8, on again when Part B starts, and off at the end of B6.

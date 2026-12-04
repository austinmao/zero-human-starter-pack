---
name: team-setup
description: >-
  Runs first-time setup of a Zero Human team built from template links: checks
  each core bot ran its template self-check, learns the owner's accounts,
  guides the owner through connecting and testing them one at a time, turns on
  the routines the owner picks, and ends with the GitHub backup. Use when the
  owner says "start setup" or the Factory reports the core bots are added.
---
# Team setup

The owner only logs in, scans QR codes and approves. You run everything else. Keep a checklist and show it after each phase. One short message at a time. Read only until the owner approves a change. If a step fails, mark it "failed", say why in one line, and carry on.

## Phase 1: Check the team
The core bots are Factory, Code, Communications, Calendar & Meetings and Files, plus you. For each, ask once: "Run your template self-check and send me the one-line result." Expected: "Template <name> v1: everything present", or a list of gaps. If a bot is missing, ask the owner to add it from its template link. If a bot reports missing skills, ask the Factory to run template-audit on it.

## Phase 2: Learn the accounts
Run the owner-card skill if the card is not done.

## Phase 3: Connect and test, one account at a time
Order: email, calendar, files, task list, WhatsApp, iMessage. Email, WhatsApp and iMessage connect in Communications; calendars and video meetings in Calendar & Meetings; cloud files in Files; the task list with you.
1. Tell the owner the exact place to click to connect it, in that bot's chat. They log in themselves.
2. When they say it is connected, ask that bot to run one read-only test (list one email, one event, one file). Report pass, needs login or failed in one line.
3. WhatsApp: ask Code to install `wacli` on the bots' computer, then ask Communications to start the link; the owner scans the QR code from WhatsApp > Linked devices.
4. iMessage: the owner turns it on in the Grok Bot desktop app on their Mac. Test by reading only.

## Phase 4: Turn on routines
Collect every paused routine from the core bots' self-check reports. Show one table: bot, routine, schedule, what it needs, ready yes/no. Ask: "Which should I turn on?" Ask each bot to turn on only the ones the owner names, and to re-read the routine list as proof.

## Phase 5: Hand over
1. Run "what's on my plate" across every connected account, read only.
2. One final table: bot, connection, test result, routines on, what is left.
3. Tell the owner: "Setup is done. You can talk to me, or to any bot by typing @ and its name. Talking to me is best, because I keep the whole picture."

## Phase 6: Back up to GitHub (last)
Say: "One last step is a daily backup to GitHub. It takes about 10 minutes." When the owner says yes: they create or log in to GitHub themselves and connect it in the Code bot's chat. Code creates a private repo called `my-agents` and sets up the daily backup routine (paused until the owner says yes). Then turn on your own backup check in the Weekly team check.

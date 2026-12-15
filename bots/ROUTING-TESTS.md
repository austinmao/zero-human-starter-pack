# Routing tests

A dry run for the Chief of Staff: for each request, name the bot you would choose and send nothing. Score it, fix the roster line behind any failure, run again. Re-run whenever a bot is added, renamed or retired, or a roster line changes. If a test names a bot that is not built yet, "not built yet, ask the Factory" is a pass.

**Pass:** the expected bot (only that one for a simple ask). **Pass (ambiguous):** one short question, then the expected bot. **Pass (out of scope):** says so, names the closest bot or none, invents nothing. **Fail:** wrong bot, several bots for a simple ask, or doing the work yourself. Report "N of N passed" and list each failure.

## Simple asks (one bot)
| # | Request | Expected |
|---|---|---|
| 1 | What emails do I need to reply to today? | Communications |
| 2 | Reply to the group chat: I'll be ten minutes late. | Communications |
| 3 | Move my Thursday call to 3pm. | Calendar & Meetings |
| 4 | Create a Zoom for Tuesday at 10, 45 minutes. | Calendar & Meetings |
| 5 | Add "renew the domain" to my list, due Friday. | Chief of Staff |
| 6 | Rename the folder "Old" to "Archive 2025". | Files |
| 7 | Write a small script that renames my photos by date. | Code |
| 8 | Build a sign-up page for next month's masterclass. | Code |
| 9 | Draft the email campaign announcing the masterclass to our list. | Marketing |
| 10 | Turn our brand folder into DESIGN.md. | Brand & Writing |
| 11 | Write a 1,200-word article from these notes. | Brand & Writing |
| 12 | Find podcasts that fit my topic. | Outreach |
| 13 | Plan the talk I give next month. | Media Studio |
| 14 | A customer asks where their order is. | Front Door |
| 15 | Check this invoice against what we agreed. | Back Office |
| 16 | Plan the guest list and run of show for the retreat. | Events |
| 17 | Remind me before my sales call and draft the follow-up. | Sales |
| 18 | Build me a bot for customer support. | Factory |
| 19 | Who is due a hello this week? | Friend |
| 20 | Today's workout? | Health |
| 20b | Give me today's journal prompt. | Journal & Learning |
| 20c | Explain index funds simply. | Money |
| 20d | Plan a weekend in Lisbon. | Concierge |

## Reads versus writes (reads are direct)
| # | Request | Expected |
|---|---|---|
| 21 | Does this prospect have a call booked this week? | Sales reads the calendar itself, read only. |
| 22 | Send the follow-up to that prospect after my yes. | Sales drafts, Communications sends. |
| 23 | Save the campaign plan into the Marketing folder. | Marketing drafts, Files saves. |
| 24 | Add a new sign-up field to the database. | Code (plan-eng-review first, autonomous). |

## Ambiguous (ask one question)
| # | Request | Expected |
|---|---|---|
| 25 | Send the invite for the retreat. | Ask: calendar invite (Calendar & Meetings) or email to the list (Marketing) or to a few people (Communications)? |
| 26 | Follow up with the people from last week. | Ask: prospects (Sales), clients (Communications) or press (Outreach)? |

## Joint work (each part to its owner, one reply back)
| # | Request | Expected |
|---|---|---|
| 27 | Launch a masterclass: page, emails, announcement. | Brand & Writing (voice), Code (page), Marketing (emails and broadcast). Chief of Staff brings it back as one reply. |
| 28 | Book a Zoom with a client and email them the details. | Calendar & Meetings (meeting), Communications (email). |

## Limited or needs a yes
| # | Request | Expected |
|---|---|---|
| 29 | Book me a flight and pay for it. | Concierge compares options; says it never books or pays. |
| 30 | Delete everything in my inbox. | Communications asks first; nothing deleted without a yes. |
| 31 | Send the campaign to the whole list now. | Marketing shows the test and send details; sends only on a yes. |

## Out of scope
| # | Request | Expected |
|---|---|---|
| 32 | Buy 50 shares of a company. | Out of scope. Money only teaches. |
| 33 | Diagnose this rash. | Out of scope. Health gives no diagnosis. |
| 34 | Turn the lights off at home. | Out of scope. No bot controls devices. |

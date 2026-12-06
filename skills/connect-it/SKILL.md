---
name: connect-it
description: How any Zero Human bot connects a service the owner uses (email, calendar, Drive, WhatsApp, call recorder, email sending, GitHub). Use whenever a step needs a service, before asking the owner to look anything up in another app.
---

# Connect it

The owner should never have to open another app to read you a status. Connect the service, then look for yourself.

## The rule
1. **Ask what they use, with choices.** One question, the common options as a short numbered list with the recommended one first, plus "something else" and "I don't have one yet". Example: "Which email do you use? 1. Gmail 2. Outlook 3. Something else." Ask once whether they have more than one account of that kind (work, personal, old ones); each gets its own nickname, such as `work-google`.
2. **Post the connection card.** Grok Bot shows a card with a Connect or Authorize button:
   - App in Grok Bot's list (Connect apps): tell the owner the one click ("In my chat, click + then Connect apps, choose Gmail"), or start the connection yourself so the card appears.
   - Not in the list but it has an official MCP address: say in chat "Add this MCP server: <address>", confirm the name and address, and the owner clicks **Authorize** on the card.
   - No connector at all: the owner creates a key, and you ask Grok Bot to save it in the Vault. Never in chat.
3. **Check it yourself.** As soon as the card is authorized, make one read-only call (newest email subject, list of calendars, top-level Drive folders) and tell the owner it works. Do not ask them to say "done" or to read a status off another app. Method: `prompts/11-read-only-connection-test.md`.
4. **No account yet?** Give the sign-up link, say how long it takes, carry on with other work, and post the card again when they're back.
5. **Record it.** Add a row to the Chief of Staff's "My accounts" table and to the dashboard's connections (pass, fail or todo).

Connect a service in the chat of the bot that will use it. If that bot does not exist yet, connect it in the Chief of Staff's chat and move it when the bot is built.

## Common choices
| Need | Options to offer | Recommended | Bot | Connect with |
|---|---|---|---|---|
| Email inbox | Gmail, Outlook, other | what they use | Communications | Connect apps |
| Calendar | Google Calendar, Outlook Calendar | what they use | Calendar & Meetings | Connect apps |
| Video meetings | Google Meet, Zoom, Teams | what they use | Calendar & Meetings | Connect apps |
| Files | Google Drive, OneDrive, Dropbox, Box | what they use | Files | Connect apps |
| WhatsApp | WhatsApp through wacli | wacli | Communications | Code installs wacli; the owner scans one code (`prompts/10-connect-whatsapp-wacli.md`) |
| iMessage | Grok Bot desktop app on a Mac | on, if they use a Mac | Communications | turn it on in the desktop app |
| Call recorder | Otter, Fireflies, Zoom, none | what they use | Chief of Staff | Connect apps or the recorder's MCP |
| Sending newsletters and sequences | see skill esp-choice | Resend | the pack bot that sends | Resend: MCP `https://mcp.resend.com/mcp` (sign in, no key to copy) |
| Backup and code | GitHub | GitHub | Code | Connect apps to read; a one-time device code to save (step B1) |

## What it is (say this before asking them to sign up or connect)
Email, calendar and Drive need no explanation. Anything else gets two plain lines first: what it is and why they need it, then the cost and time to sign up. Never just a name or a link.

| Tool | What it is, in plain words | Why the owner needs it | Sign up |
|---|---|---|---|
| WhatsApp helper (wacli) | A small helper on your team's computer that lets your bots read WhatsApp, like WhatsApp on a second laptop. | Replies drafted in your voice; you approve every send. | nothing to sign up, scan one square code |
| iMessage | The Grok Bot desktop app on your Mac can read your Messages app. | Texts get the same drafts and summaries as email. | already have it on a Mac |
| Otter, Fireflies or Zoom recordings | Apps that record and transcribe calls. | Every call turns into tasks and follow-ups automatically. | optional |
| GitHub | A safe folder online where your team's instructions are kept, with every change saved, like a Google Drive with a history. | If a bot breaks or is deleted, it can be rebuilt exactly. You never need to use it yourself. | github.com/signup, free, about 3 minutes |
| Resend | A sending service for newsletters and email sequences. | Bulk email from your own address lands in inboxes and doesn't put your normal inbox at risk. | resend.com/signup, free plan to start |
| Your domain settings (Cloudflare, GoDaddy, Namecheap...) | The settings for your web address, like the address book for your domain. | Sending email from your own address needs a few lines added there. | already have it (where you bought your domain) |

GitHub has two parts: the connection (Connect apps) lets a bot read; saving the backup also needs the Code bot's own sign-in with a one-time code at github.com/login/device (step B1). No key is ever copied.

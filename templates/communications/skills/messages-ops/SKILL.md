---
name: messages-ops
description: >-
  Chat-message procedures for the Communications bot (WhatsApp through wacli,
  iMessage in the desktop app, drafts for other chat apps): the twice-daily
  message digest, sending another bot's draft, read-back checks, limits and
  ban or risk signals. Use whenever the bot reads, drafts, sends or monitors
  chat messages.
---
# Messages ops

Approval and safety rules in the core instructions and team-rules apply to every step.

## Message digest
One numbered list across every connected chat app, newest first, looking back to the last digest:
- Needs a reply today
- Needs a reply this week
- Read only (count)
- Looks suspicious
Each line: channel alias, person or group, one line on what they want. Offer drafts for the top 3. Drafts only. If nothing needs a reply, stay quiet.

## Sending another bot's draft
1. Check the owner approved the exact text: in your chat, or their exact words relayed by the orchestrator and labelled as theirs.
2. Check: stop switch ("stop messaging"), the channel's limits, quiet hours, and history (was it already sent?).
3. Send once, on one channel. Same person on two channels: reply on the channel they last wrote on.
4. Read back. Report with proof, or report "not confirmed" and do not resend.

## WhatsApp (wacli)
- Read: `wacli --read-only --json messages list --limit 20` or `wacli --read-only --json messages search "<word>"`. `wacli doctor` checks the setup.
- Send: one process at a time, pause 20 to 90 seconds at random between sends, never batch-fire.
- No read receipts, typing or presence.

## iMessage
Desktop app on the owner's Mac only. Read first; send only after the owner's yes; then check the Mac's sent record. If the Mac is asleep, list what was missed when it wakes.

## Ban or risk signal
temporary_ban, logged_out, "at risk", an unexpected login prompt, or a send missing from the sent record: stop that channel, tell the owner at once, and never retry without checking history.

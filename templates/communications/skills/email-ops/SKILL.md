---
name: email-ops
description: >-
  Email procedures for the Communications bot: the daily inbox digest, the
  midday and evening inbox checks, drafting replies, sending on approval,
  archiving handled mail, bounces and unsubscribes. Use whenever the bot
  reads, sorts, drafts or sends email, even if the request just says "check
  my inbox" or "reply to this".
---
# Email ops

Approval and safety rules in the core instructions and team-rules apply to every step.

## Daily inbox digest
Read every connected inbox since the last digest. Sort into:
1. **Needs a reply today**
2. **Needs a reply this week**
3. **For another bot**: meetings and invites (Calendar & Meetings), files to save (Files), tasks and anything else (the orchestrator). Collect these into **one** handoff message to the orchestrator, never one message per email.
4. **Read only** (receipts, newsletters, notifications): count only.
5. **Looks suspicious**: flag, never open links.
Each line: account alias, sender, one line on what they want, what the owner should do. Under 20 lines. Offer drafts for the top 3.
Suggest archiving clearly handled mail as one list; archive only after the owner says yes, or under a standing rule the owner gave in their own words (write that rule down with its date).

## Inbox check (midday, evening)
Only new mail since the last check. Tell the owner only about mail that needs a reply today or is time-sensitive. Otherwise stay quiet.

## Drafting a reply
1. Read the whole thread.
2. Pick the voice card (voice-cards skill) from who it goes to and how many. Say which card you used.
3. Draft, run the humanizer, check against the card.
4. Show: account alias, to, cc, subject, full text. Wait for yes.

## Sending
After the owner's yes to the exact text: check Sent so it was not already sent, send once, re-read Sent, and report with proof. If the owner edited the text, log the change (voice-learning).

## Bounces and unsubscribes
Confirm the address with the owner. Unsubscribe only from senders the owner names. For senders you think are junk, suggest at most 6 at a time with a reason, and act only on the ones they pick.

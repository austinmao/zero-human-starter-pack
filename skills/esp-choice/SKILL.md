---
name: esp-choice
description: Helps the owner choose how newsletters and sequence emails are sent (the email sending service), with a plain explanation of each option and Resend recommended. Use when a Growth pack bot first needs to send email in bulk and no sending service is connected.
---

# Choosing the email sending service

Your normal inbox (Gmail or Outlook) is for one-to-one email, and Communications is its only sender. Newsletters, welcome sequences and campaigns go through a sending service, so they land in inboxes and don't put your own address at risk.

Ask once, with these options, the recommended one first. Keep each line to one sentence.

1. **Resend (recommended).** Sends from your own web address (for example mail.yourbusiness.com). Your bots connect to it with one sign-in card, with no key to copy. You pay only for what you send, and there's a free plan to start. Your contacts stay where they are, not locked inside another tool.
2. **The email built into your contact list app** (HighLevel, Keap, HubSpot). Good if you already send from it. Your team drafts the emails; you send them from that app.
3. **A newsletter tool you already pay for** (MailerLite, Brevo, ActiveCampaign, Klaviyo, Kit, beehiiv). Good if your list and templates already live there. Your team connects to it through Grok Bot's Connect apps.
4. **I don't have one yet.** Then go with Resend.

Why Resend is the default: it needs no key, sends from your own domain and works with any contact list. Choosing another option is fine: note it in the Chief of Staff's "My accounts" table, and the sending bot uses that tool's own lists and sequence features.

After the choice, follow skill connect-it:
- **Resend, with an account:** "Add this MCP server: https://mcp.resend.com/mcp", then the owner clicks Authorize and signs in. Check it yourself by listing the domains. If the domain is not verified yet, the domain records go to the Code bot through the Chief of Staff; the owner adds them only if no bot can reach the domain settings.
- **Resend, no account yet:** "Open https://resend.com/signup and sign up with your business email (about 2 minutes)." Carry on with other work, then post the card when they're back.
- **Another tool:** "In my chat, click + then Connect apps, choose [tool]." Check it yourself by listing its lists or audiences.

Nothing is sent without the owner's yes on the exact email and the audience (count and segment).

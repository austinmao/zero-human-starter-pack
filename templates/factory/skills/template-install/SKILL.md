---
name: template-install
description: >-
  Adds bots to the owner's team from Zero Human template links and checks each
  one landed complete. Use when the owner says add the <name> bot, add a pack,
  set up my team, or replace a bot with its template, and whenever a template
  link is involved.
---
# Template install

A Zero Human template is a GrokBot bot shared by private link. Adding it gives the owner their own copy with its instructions, skills and routines. The owner's logins, memory and chats are never part of it, and connections must be made again.

## 1. Pick the templates
- Use the template list in your memory (name, version, link). If the owner names a bot or pack with no link on the list, ask them for the link. Never guess or search for one.
- Core order: Factory (you), Code, Communications, Calendar & Meetings, Files. The orchestrator is the owner's first bot.
- Packs: add only the bots in the pack the owner asked for (see the catalog in template-audit).
- If a bot with the same role already exists, do not add a second one. Run template-audit on it instead and offer the replace path (step 5).

## 2. Show the plan and ask once
One table: bot, template, version, link (last 6 characters only), replaces an existing bot yes/no. Ask: "OK to add all of these?" One yes covers the list.

## 3. Add, one at a time
For each template, in order:
1. Ask the owner to open the link and click **Add to Grok Bot**, then **Add Bot** in the app. Adding a bot from a link is the owner's click; tell them exactly that, one link at a time.
2. When they say it is added, find the new bot on the team and ask it once: "Run your template self-check and send me the result."
3. Mark it `added`, `added with gaps` or `failed` on your checklist. If it failed, say why in one line and carry on with the next.
Never add bots in parallel.

## 4. Close the gaps
- Missing routines: the bot recreates them itself, paused, from its own routines skill (template-self-check step 4). Confirm it did.
- Missing skills: the bot restores each one word for word from `https://raw.githubusercontent.com/austinmao/zero-human-starter-pack/main/templates/<template>/skills/<skill>/SKILL.md` (shared skills under `_shared/skills/`), after the owner says yes in that bot's chat. If that fails, the owner removes the copy and re-adds the link once.
- Name: if the owner wants a different name, rename the bot and tell the orchestrator.

## 5. Replace an under-built bot (needs the owner's explicit yes)
For a bot that exists but was built without its template:
1. Run template-audit on it and show the gaps.
2. Ask: "Replace <bot> with the <template> template? The old bot is hidden, not deleted, and I'll copy its useful memory over as a short brief."
3. After yes: ask the old bot for a 10-line brief of what it knows about the owner that the new bot needs (no passwords, no account numbers). Add the template (step 3). Send the new bot the brief once and ask it to save it to memory. Ask the owner to hide the old bot.

## 6. Report
One table: bot, template version, skills present/missing, routines (paused/on/missing), connections the owner still has to make. Tell the orchestrator: "Added <bots>. Run team-setup phase 3 for their connections."

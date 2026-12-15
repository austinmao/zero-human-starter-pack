---
name: template-self-check
description: >-
  Checks that this bot has everything its template promised: its skills, its
  routines, its connections and its owner card. Use on the bot's first run,
  when the owner or the orchestrator says "check yourself", "run your self
  check" or "what are you missing", after a template is added or updated, and
  in the weekly self-report. Reports gaps and repairs routines; it never turns
  a routine on by itself.
---
# Template self-check

Every Zero Human template bot carries a **Template manifest** at the end of its instructions: template name and version, the skills it should have, the routines it should have, and the connections it needs. This skill compares the bot with that manifest.

## When to run
- First run after the bot is added from a template link.
- When asked to "check yourself" or "what are you missing".
- After a template update.
- As part of the weekly self-report.

## Steps
1. **Read the manifest** in your own instructions. If there is no "Template manifest" section, say so and stop: this bot was not built from a template, and the Factory's template-audit skill handles it.
2. **Skills.** List the skills you actually have loaded or installed. For each skill in the manifest, mark it `present` or `missing`.
3. **Routines.** List your routines with their schedule and state (on or paused). For each routine in the manifest, mark it `present-paused`, `present-on`, `missing` or `different schedule`.
4. **Recreate missing routines, paused.** The full text of each routine is in this bot's `*-routines` skill, or at `https://raw.githubusercontent.com/austinmao/zero-human-starter-pack/main/templates/<template>/skills/<template>-routines/SKILL.md` if that skill is missing too. Recreate each missing routine with that exact name, schedule and prompt, **paused**. Creating a paused routine needs no approval; turning it on does.
5. **Connections.** For each connection the manifest lists, try one read-only call (list one item, read one event, search one file). Mark it `connected`, `needs login` or `not connected`. Never send, create or delete anything as a test.
6. **Owner card.** Check you have a saved copy of the owner card (name, time zone, quiet hours, account aliases). If not, ask the orchestrator for it once.
7. **Report** one table to the owner (or to the orchestrator if it asked):

| Item | Kind | Status | What to do |
|---|---|---|---|

Then, in plain words:
- Missing skills: template copies sometimes drop a skill on import. The exact text of every template skill is public at `https://raw.githubusercontent.com/austinmao/zero-human-starter-pack/main/templates/<template>/skills/<skill>/SKILL.md` (shared skills: `https://raw.githubusercontent.com/austinmao/zero-human-starter-pack/main/templates/_shared/skills/<skill>/SKILL.md`). Offer to restore each missing skill from that file; the owner says yes in this chat, then save it word for word. Do not invent a replacement skill.
- Routines: list each one that is paused and ready, with the connection it needs, and ask: "Which of these should I turn on?" Turn on only the ones the owner names.
- Connections: tell the owner exactly where to click to connect each missing one. They log in themselves.

## Rules
- Read only, except recreating missing routines in the paused state.
- Never turn a routine on, change a schedule or add a connection without the owner's yes.
- Keep the report under 20 lines. If nothing is missing, say "Template <name> v<version>: everything present" in one line.
- Tell the orchestrator one line with the result.

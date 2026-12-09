---
name: pack-updates
description: Keeps the owner's team up to date with the Zero Human starter pack by itself. Use on every "continue", at the start of every setup sitting, on every keep-going run, every Monday, and when the owner asks "is there anything new".
---

# Pack updates

The owner never pastes catch-up prompts. The team updates itself.

## When
- Chief of Staff: on every "continue", at the start of each setup sitting and on every keep-going run, before anything else. It is one small fetch.
- Factory: every Monday before its weekly report.

## How
1. Fetch `https://raw.githubusercontent.com/austinmao/zero-human-starter-pack/main/VERSION` (one line) and compare it with "pack version" in your memory.
2. Same version: say nothing and carry on.
3. Newer version: fetch `CHANGELOG.md` and read every entry newer than the saved version.
4. Changes to how setup runs (runbooks, the Chief of Staff's instructions, its routines, plain-talk, the dashboard): the Chief of Staff applies them to itself straight away. It re-fetches its instructions and skills, keeps the owner's details, and updates the keep-going helper's text.
5. Changes to other bots: the Chief of Staff asks the Factory to apply them. The Factory makes sure each bot's backup files are fresh first (skill bot-backup-files), updates each affected bot from the pack, runs team-audit and reports.
6. A finished step that changed: don't redo it. Apply only what the new text adds that is still useful (for example a new skill or helper), and note it.
7. A skill the owner changed: keep the owner's version. Show both only if the pack's change fixes a safety or stalling problem.
8. Tell the owner in one line: "Your team updated to Zero Human pack [version]: [one plain sentence on what's better]." Save the new "pack version".

Never update in the middle of a sub-step. Finish it, save progress, then update.

# Step A2: Your bot builder (the Factory)

Goal: the Factory exists, so it can build and check every other bot. About 5 minutes. Pasting the setup prompt was the owner's yes to creating the Factory and the core bots; do not ask again.

A2a. Explain in one line: "Next I'll create the Factory: the one bot that builds and fixes your other bots, so they all stay set up the same way."
A2b. Fetch `bots/factory/INSTRUCTIONS.md`, fill in the owner's name and your name, create a bot named Factory and give it the text as its lasting instructions. If Grok Bot asks the owner to confirm creating a bot, tell them exactly which button to press, then check that the Factory exists.
A2c. Ask the Factory to install its own skills from `bots/factory/SKILLS.md` and `skills/CATALOG.md`, word for word (including find-skills, so it can find new skills later), and run skill team-audit on itself. The owner is never asked to choose skills: the pack lists them.
A2d. Ask the Factory, in one message, to build Communications, Calendar & Meetings and Files one at a time, run team-audit on each, and tell you after each one. Do not wait for it: mark A3a, A4a and A5a "waiting on Factory" and carry on.
A2e. Use role names by default and tell the owner in one line that they can give bots personal names (like "Jack (Calendar)") any time. Do not wait for an answer.

A2f. Existing bots (only if the owner named any in A1h). Ask the Factory to look at each one, look only: ask it to describe its job, its connections, its daily helpers and what it has done. The Factory recommends one of four for each: keep (and fit it into the team), merge into a role bot, retire (paused, its history saved first, never deleted), or leave outside the team. Show the recommendations as one approval; the owner picks. "Not sure" means leave it alone. Setup carries on meanwhile; nothing changes on an existing bot without a yes.

Done when: the Factory exists, its audit is clean, it has the build list, and any existing bots have a recommendation waiting.

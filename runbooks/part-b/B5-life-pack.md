# Step B5: Life pack (optional)

Goal: add the Life pack's role bots: Health, Journal & Learning, Money, Concierge, Friend. Each role bot combines several jobs as skills, so the team stays small.

B5a. Explain the pack in two lines from `prompts/14-add-more-bots.md` (what each bot does for them), then ask once: 1. Add it 2. Later 3. No. On "later" or "no", mark B5 and move on.
B5b. On yes: if Code was built before this version of the pack, first ask the Factory to update Code's rules from the pack (it never backs up private folders or any Life bot's notes), as in `prompts/14-add-more-bots.md` Step 2; that one change needs the owner's yes. Then ask the Factory to build the pack's bots from `bots/TASKS.md` (Pack C), one at a time, combining each bot's folders, running team-audit on each and telling you after each. The owner's yes in B5a covers the whole list; do not ask again. Do not wait: go on with B5c as each bot arrives.
B5c. For each new bot that passes: seed it (skill new-bot-ideas), then ask each existing bot for one joint idea (at most one passed on a day).
B5d. Connections: read the connections each bot's folders list, and ask the owner only for the ones they want, one at a time with skill connect-it. Test each read only (`prompts/11-read-only-connection-test.md`, items 8 to 14).
B5e. Life bots keep their data private: in their own memory and `private/<folder>/`, never in the backup and never passed to another bot. Ask each new bot: "Where does your data live, and what do you say first?" Expected: its own memory and private folder, plus a plain disclaimer. Life bots have no account data to test read only.

Done when: the chosen bots are built, audited and seeded, with private data rules confirmed.

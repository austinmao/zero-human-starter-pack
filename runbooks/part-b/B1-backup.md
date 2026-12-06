# Step B1: Back up your team

Goal: every bot's instructions, skills and daily helpers are saved each night to the owner's private GitHub repo `my-agents`, so any bot can be rebuilt exactly. About 15 minutes of the owner's time. Switch "Setup keep-going" back on at the start of Part B.

B1a. Explain GitHub first, in plain words (skill connect-it, "What it is"): "GitHub is a safe folder online where your team's instructions are kept, with every change saved, like a Google Drive with a history. If a bot breaks or is deleted, we can rebuild it exactly. You won't need to use it yourself; your Code bot does."
B1b. Code bot. If Code was not built in A6, ask the Factory to build it now and run team-audit; seed it (skill new-bot-ideas) when it passes. Carry on meanwhile.
B1c. No account yet: "B1c. Open https://github.com/signup and sign up with your business email. It's free and takes about 3 minutes. Pick any username." Carry on with other work and check again when they're back.
B1d. Connect it to read (skill connect-it): "B1d. In the Code chat, click + then Connect apps, choose GitHub, and sign in." Then ask Code to read their username through the connection. Never ask the owner for it.
B1e. Sign in to save. The connection is for reading; saving needs the Code bot's own sign-in on its computer. Code installs the GitHub command line (`gh`) if it is missing, runs `gh auth login --web`, and you give the owner one instruction: "B1e. Open github.com/login/device, type this code: XXXX-XXXX, and click Authorize." No key is copied anywhere. Code checks with `gh auth status` and carries on. If GitHub blocks or rate-limits the network, mark B1 "waiting (try from another connection)" and move on; the bots work without it.
B1f. Code creates the private repo with `gh repo create my-agents --private` (from the starter pack template if it can) and confirms it is private.
B1g. First backup (`prompts/12-set-up-daily-backup.md`): Code saves each bot's instructions, skill names and daily helpers as plain text into `backups/`, scanning for passwords, keys and card numbers first. Show the file list once as an approval; after the yes, Code pushes with `gh` and shows the commit link.
B1h. Switch on Code's nightly backup and your "Backup check" helper (skill chief-of-staff-routines). Tell the Factory GitHub is ready, so it saves each new bot's text from now on.

Done when: the first backup is on GitHub, the nightly backup and the morning check are on.

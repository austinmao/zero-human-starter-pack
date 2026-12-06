# Changelog

One line per change: `area: what changed`. The Factory reads this when it checks for pack updates.

## v0.5 (6 Dec 2026): setup improvements from the AOS starter pack
Austin approved bringing the AOS starter pack's v0.4 and v0.5 setup improvements back into this pack (the AOS pack grew out of this one).
- naming: the Orchestrator is now the **Chief of Staff** (folder `bots/chief-of-staff`, placeholder `[CHIEF OF STAFF NAME]`, prompts 01 and 13 renamed). "Orchestrator" is listed under old names. Bots may carry a personal name with the role in brackets, such as "Jack (Calendar)".
- autonomy: setup runs on its own. No "OK to create" stops (pasting prompt 00 is the OK), no "say done", no waiting for "it is connected". The Chief of Staff stops only for sign-in, Connect, a QR code, or a yes on send, publish, delete, booking or payment, checks for itself that it worked, and names defaults in one line. Approvals wait on the dashboard while work continues.
- never stall: one lettered sub-step per run, progress saved after each, batches of about 50, never wait on another bot or on something the owner might send later. New "Setup keep-going" daily helper resumes a stopped run (skill chief-of-staff-routines).
- setup: two parts with lettered steps in `runbooks/`. Part A (A1 to A8): Chief of Staff, Factory, Communications, Calendar & Meetings, Files, optional messages, voice notes, checkpoint, each with a quick win. Part B (B1 to B6): GitHub backup, moving Claude and ChatGPT work, the Growth, Operations and Life packs, checkpoint. `bots/SETUP.md` now points to `runbooks/README.md`. Code is built in A6 (only for WhatsApp) or B1, no longer first.
- dashboard: pre-built `dashboard/DASHBOARD.html` in the Zero Human design (paper and ink, Inter Tight, orange only for the human). Bots change only the STATE JSON (same schema as AOS, plus `approvals`); rules in `dashboard/DESIGN.md`.
- skills: new `skills/` folder with plain-talk (result first, one ask, why/what/how/example, step numbers, words-to-swap), connect-it (choices, connection card, check it yourself, two-line "what it is" for tools beyond email, calendar and Drive), esp-choice (Resend recommended, Growth pack), did-you-know and new-bot-ideas (three ideas from every new bot; declined ideas never return), team-audit, dashboard, voice-to-tasks, chief-of-staff-routines. `skills/CATALOG.md` says which bot loads which; `skills/SOURCES.md` credits them. Every bot's SKILLS.md lists its pack skills as always installed; the owner never picks skills.
- GitHub: the connection is for reading; the Code bot saves with its own `gh auth login --web` sign-in (a one-time code at github.com/login/device) and creates `my-agents` itself. No manual upload fallback during setup.
- Factory: installs skills from the catalog, runs team-audit after every build and change, tells the Chief of Staff after each bot so it can seed ideas.
- stuck owners post their step number in the Zero Human WhatsApp group.

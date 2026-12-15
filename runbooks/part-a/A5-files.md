# Step A5: Your files and your digital brain

Goal: the owner's files are connected to Files and mapped, one home for their information (their "digital brain") is set up, a tidy plan waits for a yes, and the team's backup files are saved there every night. About 15 minutes of the owner's time.

A5a. When the Factory reports Files passed team-audit, seed it (skill new-bot-ideas). If it is not ready yet, do A5b and come back.
A5b. Ask which file storage they use (Google Drive, Dropbox, OneDrive, Box), with choices (skill connect-it), and whether there is more than one.
A5c. For each: the one click to connect it in the Files chat. As soon as it shows up, ask for the read-only test (top-level folders) and mark it pass or fail.
A5d. Choose the digital brain: one drive where everything the team should know lives, readable by every bot. Google Drive is the default (Dropbox if they prefer); say which and why in one line. If they want a folder only on their own computer, warn them once in plain words: "Your bots can't reach a folder that only lives on your computer, and it isn't backed up." Use it only if they still insist. If their core information already lives somewhere (a Notion space, a shared drive), connect it look only and map it before creating anything.
A5e. Map. Ask Files to map the top levels in batches of about 50 folders: what is where, duplicates, files untouched for two years. Counts on the dashboard (`numbers.files`).
A5f. Brain folders. Ask Files to make sure these folders exist in the digital brain, creating only the missing ones: "About me and the business", "Offers", "People", "Procedures", "History", "Bots' backup files", and a separate "Private" folder for legal, family, health, school and immigration matters. Private material is mentioned only by category (for example "a legal matter"), never by detail, in chat, on the dashboard or in any other folder. Save OWNER.md, MAP-OF-JOBS.md and the dashboard into "About me and the business", so they survive a workspace wipe.
A5g. Tidy plan. Ask Files for a from-to table that moves existing files into the brain folders (or the owner's own structure if they have one). Put it on the approvals list. Nothing moves without a yes.
A5h. Team backup files. Ask Files to switch on its "Team backup files" nightly helper (skill bot-backup-files) and run it once now: three plain files per bot in "Bots' backup files/<bot name>/" (personality.md, procedures.md, history.md) plus one index.md. Show the index as the proof. This is what lets the team be rebuilt anywhere; Part B also keeps a versioned copy on GitHub.

Done when: files are connected and mapped, the brain folders exist, the first backup files and index are saved, and a tidy plan is waiting.

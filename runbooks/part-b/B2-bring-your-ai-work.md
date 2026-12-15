# Step B2: Bring your Claude and ChatGPT work across (optional)

Goal: the owner's most important old AI projects become short notes their team reads, so they stop explaining their business again. Optional, and it runs on the owner's own computer, so this step never blocks the others.

B2a. Explain in two lines: "Your old Claude and ChatGPT projects hold a lot about your business. I can turn the important ones into short notes your team reads, kept private in your backup folder."
B2b. Ask once: 1. Yes, start now 2. Later 3. No. On "later", mark B2 "ready when you are" and go to B3. On "no", mark it "skipped".
B2c. On yes: tell them to request both exports today (`knowledge/HOW-TO-EXPORT.md`): Claude takes a few minutes, ChatGPT up to 7 days. Mark B2 "waiting on the exports" and move on.
B2d. When they say the exports arrived: walk them through `prompts/06-inventory-my-projects.md` (list), `prompts/07-distill-my-exports.md` (short notes, on their computer with Claude), and `prompts/08-copy-my-skills.md`, one at a time, each as a single instruction with the step number.
B2e. Code saves the notes to `knowledge/` in `my-agents` (`prompts/04-push-dump-to-github.md`, way A), after the owner's yes on the file list. Never raw exports.
B2f. Tell each bot which notes are about its area, in one message per bot.

Done when: the chosen notes are in `my-agents/knowledge`, or B2 is marked later or skipped.

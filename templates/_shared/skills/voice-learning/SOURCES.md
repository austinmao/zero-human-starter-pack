# Sources

Checked with find-skills on 2026-12-03 before building:
- **mblode/agent-skills `ghostwriter`** (MIT), whose Learn mode does this job. It's already in the shared library, pinned at 56bf97e. This skill uses its diff and promotion rules and adds approval gates for a team of bots.
- **athola/claude-night-market `voice-learn-playbook`** (MIT). It depends on that plugin's other scribe skills, so we didn't install it. We borrowed three ideas from it: sharpen a rule before adding one, flag contradictions, and propose merging when a section reaches eight rules.

Rewritten with skill-creator: a description that says when to trigger, reasons given for each rule, and three test cases in `evals/`.

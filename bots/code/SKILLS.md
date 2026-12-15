# Code: skills

## Zero Human pack skills (always installed)
plain-talk, connect-it, new-bot-ideas, bot-backup-files. The Factory installs these word for word from `skills/<name>/SKILL.md` in the pack (see `skills/CATALOG.md`). They are not optional.

## Outside skills

Names checked in https://github.com/anthropics/knowledge-work-plugins on 25 Nov 2026.

| Skill | Where | Why |
|---|---|---|
| `engineering/code-review` | knowledge-work-plugins | Checks a file before it is saved. |
| `engineering/documentation` | knowledge-work-plugins | Writes plain-English notes next to what the bot builds. |
| `engineering/debug` | knowledge-work-plugins | Helps when a script fails. |

## Engineering kit (installed when web or app work starts; see INSTRUCTIONS.md)

Install with `npx skills add <source>` unless the source's README says otherwise. Read first, pin to the commit, list in `skills/INSTALLED.md`.

| Skill | Source | Why |
|---|---|---|
| find-skills | https://github.com/vercel-labs/skills | Finds and adds a skill when a job needs one. |
| prompt-master | https://github.com/nidhinjs/prompt-master | Writes strong prompts for any AI tool. |
| hallmark | https://github.com/nutlope/hallmark | Front-end design that doesn't look AI-made. Used for all front-end work. |
| gstack | https://github.com/garrytan/gstack | Garry Tan's workflows: plan-design-review and plan-eng-review (autonomous), /qa and /design-review on all front-end work. |
| resend-skills, react-email, email-best-practices | https://github.com/resend | Sending, email templates, deliverability. |
| agent-skills | https://github.com/vercel-labs/agent-skills | React and web best practices, deploying to Vercel. |
| agent-skills | https://github.com/supabase/agent-skills | Supabase and Postgres best practices, row level security. |
| gh | https://github.com/cli/cli | The official GitHub CLI skill. |
| ui-ux-pro-max (that skill only) | https://github.com/nextlevelbuilder/ui-ux-pro-max-skill (MIT) | 141 UX rules (accessibility, forms, touch, layout) used as a pre-delivery checklist. Never picks colours or fonts when DESIGN.md exists. Skip the repo's other skills: they overlap with hue and hallmark, and some fetch stock photos or need an image API key. |
| hue | https://github.com/dominikmartn/hue (MIT; install per its README) | Learns a brand from a URL, files or screenshots and writes a complete design system (tokens, type, spacing, components, light and dark), with a validator. The Claude Design-style step. |
| extract-design-system | https://github.com/arvindrk/extract-design-system (MIT) | Pulls colors, type and spacing from a live website into starter token files. |
| design-system | https://github.com/anthropics/knowledge-work-plugins | Audits, documents and extends the design system; flags hard-coded values. |
| a browser checker | most-installed official Playwright skill, found with find-skills | Screenshots for QA and design review. |

Tools on the same machine: Claude Code, the Codex CLI and Herdr (https://herdr.dev).

If your platform cannot install a skill, skip it.

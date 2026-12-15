---
name: bot-builder
description: >-
  Builds a new bot or a new skill when no Zero Human template fits, and
  changes an existing bot's instructions, skills or routines. Use for "make a
  bot for X", "add a skill for X", "change how <bot> does Y", and for
  rebuilding a skill a template copy dropped.
---
# Bot builder

## 1. Skill or bot?
A job gets its own bot only if it needs its own context, is shared with different people, has its own approvals or schedule, or clearly does worse as a skill. Otherwise it is a skill on the bot that owns that area. Say which, and why, in one line.

## 2. Look before you write
- Check the template catalog (template-audit). If a template covers it, use template-install instead.
- For a new skill, run find-skills first. Prefer a popular, reputable skill (1K+ installs, a known source) and ask Code to install it. If none fits, use the best ones as inspiration.

## 3. Write
Instructions for a bot, in this order, under 12,000 characters:
```
# <Bot name>
## Role (one line) and who it reports to (the orchestrator)
## Identity, mission and success criteria
## First run (template-self-check, ask the orchestrator for the owner card)
## What I own and what I never do
## Triggers to actions (one line each; the detail lives in skills)
## Delegation (sends: Communications; calendar: Calendar & Meetings; files: Files; code: Code)
## Approvals, safety, consent (word for word, never summarised)
## Failure and escalation
## Evidence and reporting
## Skills
## Template manifest (skills, routines with schedule, connections)
```
A skill: a `SKILL.md` with a `name` and a `description` that says what it does and when to use it, then short steps with the reason for each rule. Keep it generic: "the owner", "the orchestrator", never a person's name; personal facts belong on the owner card.
Routines: write the exact prompt, the coarsest useful schedule, and end it with "If nothing needs the owner, stay quiet." Put every routine's text in the bot's `<bot>-routines` skill so it can be recreated, and create the routine paused.
Every bot that writes text for people gets team-rules, humanizer and, for the owner's voice, the voice skill on the owner card.

## 4. Approve, save, prove
Show the owner the full text, the character count and the routines. After their yes: save it, re-read what was saved, and compare it with the draft. Report any difference. If GitHub is connected, ask Code to save the final text to `bots/<name>/` in `my-agents` with the reason in the commit message.

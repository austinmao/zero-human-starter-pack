---
name: voice-learning
description: >-
  Learns the owner's writing voice from how they change your drafts, and turns
  repeated changes into voice rules once the owner approves. Use it whenever the
  owner sends back an edited version of a draft, says what was wrong with one
  ("too formal", "I never say that", "shorter"), or the text that was actually
  sent differs from the draft you wrote, on any channel. Also use it before
  drafting any message in the owner's voice, to apply rules already approved.
---

# Voice learning

This skill is the Learn mode of the `ghostwriter` skill (mblode/agent-skills), adapted for a team of bots. Ghostwriter's diff rules and promotion rules apply as written. The changes are about permission. A bot sees only part of the owner's writing, and a voice skill is shared by several bots. So this skill only proposes rules, and nothing changes until the owner approves the exact wording.

The owner and the voice skills are named on the owner card (see team-rules). The data root is `voice-learning/` in this bot's own private folder, never a shared or backed-up folder. Only the owner may read it, because it holds fragments of private messages: create the folder with mode 700 and its files with mode 600.

## 1. Log the change

Diff the two real texts, your draft and the owner's version, never from memory. A reconstructed diff invents preferences the owner never showed.

Append one JSON line per change to `<data root>/edits-ledger.jsonl`:

```json
{"date":"2026-12-03","channel":"whatsapp","register":"1:1","voice_skill":"<voice skill>","mine":"I hope this finds you well","theirs":"Hey [name]","preference":"casual openers, no pleasantries","kind":"silent"}
```

- **register** is one of the voice skill's own registers, for example 1:1, partner, group, email or brand.
- **kind** is "stated" when the owner said what was wrong. It is "silent" when they only edited.
- Keep only the changed phrase, under 200 characters. Replace names, numbers, addresses and links with [name], [number], [address] and [link]. The ledger is for patterns, not a copy of their messages.
- Skip a change, and log nothing, if it touches health, legal, money or account details. Those details are too sensitive to keep, even in fragments.

## 2. Decide whether it is a rule

- A stated correction is a proposed rule straight away.
- The same silent edit three times in the same register is a proposed rule. One or two silent edits are only notes; a single edit is often about that one message.
- Sharpen an existing rule before adding a new one. A voice skill with too many rules starts producing caricature. If one section reaches eight rules, propose merging some of them.
- If two changes point in opposite directions in the same register, don't pick one. Show both to the owner and ask.
- Before proposing a rule, apply it to one recent draft the owner didn't touch. If the result reads like a caricature of them, narrow the rule.

## 3. Ask the owner

Collect proposed rules and send them to the orchestrator as one approval card, at most once a week, or sooner if the owner asks. Each line has three parts:
- the rule;
- the register it applies to;
- one before-and-after example, with placeholders for any personal details.

- **Approved:** append the rule to `<data root>/approved-rules.md` with the date and the owner's card answer. Then ask the orchestrator to pass it to the bot that owns that voice skill. Don't edit a shared voice skill yourself, because other bots rely on it and its owner keeps it consistent.
- **Rejected:** log it in the ledger as "not me" so it is never proposed again.

## 4. Use what was learned

When drafting in the owner's voice:
1. Read the chosen voice skill.
2. Read `approved-rules.md` next. Approved rules win over the voice skill's general guidance, because they are newer and came from the owner.
3. The live conversation and the owner's latest correction win over both.
4. Then run the humanizer pass as usual.

In the weekly self-report, list the number of edits logged, rules proposed, and rules approved.

# Turn Meeting Notes into Action Items

Paste messy meeting notes or a transcript into Claude Code and get back decisions, action items with exactly one owner each, open questions, and a ready-to-send follow-up email — for project managers and team leads who run the follow-up. It also ships an automated Excel action tracker, so the actions keep being tracked after the meeting. No setup, no API key, value in about 5 minutes.

[![tests](https://github.com/toukirtasnim/meeting-actions/actions/workflows/test.yml/badge.svg)](https://github.com/toukirtasnim/meeting-actions/actions/workflows/test.yml)

![Meeting actions: decisions with source quotes, a one-owner action log with no-owner flags, an Excel dashboard, and a follow-up email](assets/meeting-actions.svg)

**Before:** "someone should check pricing at some point" — and nobody does.
**After:** that row sits in Excel flagged ⚠ No owner, next to 3 dated, owned actions, until a real person is assigned.

## Excel workbook — track it after the meeting

Open `meeting-actions-template.xlsx`. It has three sheets:

| Sheet | What it does |
|---|---|
| **Dashboard** | Live KPI tiles (total, open, done, blocked, overdue, no owner, no date, % done), actions-by-status chart, and actions per owner — all formulas over the Action Log |
| **Action Log** | One row per action, pre-filled with the fictional worked example below and formatted for 30 actions. Owner, Priority, and Status are dropdowns; Flag and Days-to-due columns calculate themselves |
| **Instructions** | Two-minute guide: pasting from the skill, one-owner rule, replacing the example names |

Colour does the chasing: no owner turns red, blocked turns red, overdue turns
red, done turns green. Ask the skill for paste-ready rows and they land in
columns B–G in one paste. Filters are on, ID and Action are frozen, and both
sheets print landscape fit-to-width. No Excel? The skill output alone is
complete — the workbook is the tracker, not a requirement.

## One-command demo

```sh
git clone https://github.com/toukirtasnim/meeting-actions.git
cd meeting-actions
sh examples/demo.sh
```

That prints the full example output and runs the test suite. No `chmod`, no
install, Python 3 standard library only for the tests.

## What you get

Every run produces exactly four sections, in this order:

1. **Decisions made** — a bulleted list, each decision backed by a short source quote from your notes.
2. **Action items** — a table with one row per action: Action, Owner, Due date, and the source quote it came from.
3. **Open questions** — questions raised in the meeting that were not answered.
4. **Follow-up email draft** — a short, copy-paste-ready email (under 150 words) with the decisions, actions, and open questions.

## Install

Three steps. No code, no dependencies, no API key, no account.

1. Get this repo onto your machine, then move into it:

   ```bash
   git clone https://github.com/toukirtasnim/meeting-actions.git
   cd meeting-actions
   ```

   (No git? Download it as a ZIP from the repo page, unzip it, then `cd meeting-actions`.)

2. Copy the skill folder into your Claude Code skills directory:

   ```bash
   mkdir -p ~/.claude/skills/ && cp -r meeting-actions ~/.claude/skills/
   ```

   The `mkdir -p` matters: if `~/.claude/skills/` does not exist yet, a plain `cp -r` would copy the `meeting-actions` folder itself under the name `skills` — so Claude Code would look for `~/.claude/skills/meeting-actions/SKILL.md` and not find it.

3. In Claude Code, trigger it with `/meeting-actions`, or just paste your notes and say "turn these into actions".

## Quickstart

Try it with the included example. Paste the notes from [`examples/example-transcript.md`](examples/example-transcript.md) — a website launch planning meeting — and trigger the skill:

<details>
<summary>Example transcript (click to expand)</summary>

```text
Website launch planning — Tue 1 Dec, notes by Sara
Sara: ok let's get going, launch is Friday 4 Dec right?
Rahim: yes, we agreed the new website goes live Friday, 4 December
Sara: homepage hero still not final, the copy is too long
Rahim: I'll rewrite the hero copy by Wednesday, 2 December
Sara: good. pricing page — who checks the prices?
Rahim: hmm nobody said, we need someone to verify the pricing page numbers
Sara: I'll do the final QA pass before launch
Rahim: when?
Sara: Thursday morning, not sure exact time, just before launch
Tania: blog post for launch day — I can draft it
Sara: great, Tania drafts the launch blog post
Rahim: do we announce on LinkedIn same day or wait?
Sara: open question, let's decide tomorrow
Tania: also the old site — do we keep it up as backup?
Rahim: not decided yet
Sara: ok that's it, let's ship it
```

</details>

You get back the four sections. Here is the action-items part of the output (see the full output in [`examples/expected-output.md`](examples/expected-output.md)):

- We will launch the new website on Friday, 4 December. — "we agreed the new website goes live Friday, 4 December"

| Action | Owner | Due date | Source quote |
| --- | --- | --- | --- |
| Rewrite the homepage hero copy | Rahim | Wednesday, 2 December | "I'll rewrite the hero copy by Wednesday, 2 December" |
| Do the final QA pass before launch | Sara | [date not set] | "I'll do the final QA pass before launch" |
| Verify the pricing page numbers | [owner not stated] | [date not set] | "we need someone to verify the pricing page numbers" |
| Draft the launch blog post | Tania | [date not set] | "great, Tania drafts the launch blog post" |

Notice the pricing page row: nobody in the meeting owned it, so the skill says so plainly instead of guessing.

## FAQ

**Does it work without code?**

Yes. The skill is a single Markdown file (`meeting-actions/SKILL.md`) with instructions for Claude Code. There is nothing to install, configure, or run — copy the folder and use it.

**What if no owner is stated?**

The action is still listed, with the owner shown as `[owner not stated]`. It is never assigned to a team, and never given to whoever "usually does it".

**What if no date is stated?**

The due date is shown as `[date not set]`. A vague "Thursday morning" or "before launch" does not become a date.

**Does it edit my notes or send email?**

No. It only produces text in your Claude Code conversation. Your notes are untouched, and nothing is sent anywhere. The follow-up email is a draft for you to copy, check, and send yourself.

**Which model does it use? Does it work with any Claude Code setup?**

It's just a Markdown file. It works with whatever model Claude Code is already using — nothing to pick, nothing to configure, no API key.

## What it does NOT do

- Transcribe audio — paste notes or a transcript; it cannot listen to a recording.
- Book calendar events, send email or Slack messages, or sync with a task manager.
- Reformat an entire transcript.
- Add anything your notes do not support. Every decision and action must carry a source quote copied verbatim from your notes. If no quote supports it, it is left out.

## The no-invention rule

This is the rule the whole skill is built on:

> NEVER invent an owner or a date. If it is not stated in the notes, do not guess it, do not infer it from context, role, or who usually does it, and do not leave it blank.

Use exactly `[owner not stated]` where no owner is stated, and exactly `[date not set]` where no date is stated.

Two more rules follow from it:

- **Exactly one owner per action.** Never a team, never two people. If the notes name two people for one action, it is split into two actions, one per person — or marked `[owner not stated]` if the split is unclear.
- **No quote, no item.** Every decision and action carries a short source quote copied verbatim. Quotes are never paraphrased and presented as verbatim.

## Limits

- It only knows what is in the notes you paste. Messy notes, bullets, fragments, half-sentences, and typos are all fine — but it cannot recover what was never said.
- If no decisions were made, it writes `No decisions stated.` If there are no open questions, it writes `No open questions.` — instead of inventing some.
- The follow-up email draft stays under 150 words and only includes what the notes support.

## Files

- `meeting-actions/SKILL.md` — the skill itself.
- `examples/example-transcript.md` — example meeting notes to try it with.
- `examples/expected-output.md` — the full expected output for that example.
- `meeting-actions-template.xlsx` — automated Excel action tracker (Dashboard, Action Log, Instructions).
- `examples/broken-notes.md` — vague notes that must flag gaps, not fill them.
- `examples/demo.sh` — one-command demo: `sh examples/demo.sh`.
- `tests/test_skill.py` — checks the skill and the example agree (run `python3 -m unittest discover -s tests` from the repo root; stdlib only, no network).

**Is there a free meeting action items template in Excel?**

Yes — `meeting-actions-template.xlsx` in this repo: dashboard, dropdowns,
overdue/blocked/no-owner flags, and the fictional worked example filled in.
MIT licensed, no sign-up or email.

**How do I get the actions into Excel?**

Ask Claude Code for paste-ready rows after the four sections, copy the
tab-separated block, and paste into the Action Log sheet starting at column
B. `[owner not stated]` stays as-is so the Dashboard counts it; a missing
date pastes as a blank cell and flags ⚠ No date.

## Troubleshooting

| Symptom | Cause | Fix |
|---|---|---|
| Skill does not trigger | Folder copied to the wrong place | Check `~/.claude/skills/meeting-actions/SKILL.md` exists; re-run the install step with `mkdir -p` |
| An action has no owner | Nobody owned it in the notes | That is the skill working: assign a person in the meeting, then edit the Owner cell |
| Pasted rows land in the wrong columns | Paste started at column A | Paste starting at column B (Action); column A is the sheet's ID |
| Dashboard numbers look stale | Formulas set to manual calculation | Set calculation to Automatic, or press F9 |
| Due date flags overdue immediately | A past date was typed, or the example row is still there | Type real `yyyy-mm-dd` dates; clear the fictional example rows first |

## More from this series

Free PM and governance templates by the same author, same rules — worked example, no sign-up:

- [raci-matrix-template](https://github.com/toukirtasnim/raci-matrix-template) — RACI matrix in Excel with exactly-one-Accountable checks
- [decision-log-template](https://github.com/toukirtasnim/decision-log-template) — decision log in Excel: proposed, accepted, superseded, rejected
- [stakeholder-register-template](https://github.com/toukirtasnim/stakeholder-register-template) — stakeholder register with engagement-gap checks
- [raid-log-template](https://github.com/toukirtasnim/raid-log-template) — RAID log in Excel with cutover checklist and UAT tracker

## License

MIT — see [LICENSE](LICENSE).

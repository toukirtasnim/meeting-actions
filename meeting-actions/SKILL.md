---
name: meeting-actions
description: Use when you have meeting notes or a transcript and need decisions, action items with one owner each, open questions, and a follow-up email draft. Turns messy meeting notes into a clear decisions list, an action table with exactly one owner per action, open questions, and a short copy-paste-ready follow-up email — in 5 minutes, with no setup and no invented owners or dates.
---

# Meeting Actions

Turn messy meeting notes or a transcript into decisions, actions with clear ownership, open questions, and a follow-up email draft.

## When to trigger

Use this skill when the user pastes meeting notes or a transcript and asks for actions, decisions, a summary of what was decided, who does what, or a follow-up email. Trigger on phrases like "meeting actions", "action items", "who does what", "decisions from this meeting", or "/meeting-actions".

Do NOT use this skill for transcribing audio, booking a calendar event, sending email or Slack messages, syncing with a task manager, or reformatting an entire transcript. Those are out of scope.

## Input accepted

- Messy notes pasted into the conversation (bullets, fragments, half-sentences, typos — all fine).
- A full or partial meeting transcript.
- A mix of both.

No setup is needed. No code, no files, no accounts. If the user pastes notes without saying what they want, ask one short question: "Want decisions, actions, and a follow-up email from these notes?" If they say yes, proceed.

## Output format

Always produce exactly these four sections, in this exact order, and no extra sections:

### 1. Decisions made

A bulleted list. Each decision gets one bullet with a short source quote from the notes proving it was decided.

Example:

- We will launch the new website on Friday, 4 December. — "we agreed the new website goes live Friday, 4 December"

If no decisions were made, write exactly: `No decisions stated.`

### 2. Action items

A table with exactly these columns:

| Action | Owner | Due date | Source quote |

Rules for the table:

- **Exactly ONE owner per action. Never a team, never two people.** If the notes name two people for one action, split it into two separate actions, one per person — or mark the owner as `[owner not stated]` if the notes do not say who owns it. Never write a team name (e.g. "marketing team", "the devs") as an owner.
- Every action must have a source quote copied verbatim from the notes.
- If no owner is stated, write exactly `[owner not stated]`.
- If no due date is stated, write exactly `[date not set]`.
- If there are no actions at all, write exactly `No action items.` instead of a table.

### 3. Open questions

A bulleted list of questions raised in the meeting that were not answered. If there are none, write: `No open questions.`

### 4. Follow-up email draft

A short, copy-paste-ready email. Keep it under 150 words. Include: a one-line summary of the meeting, the decisions, the actions with owners and due dates, and the open questions. Use a plain subject line, a greeting, and a sign-off with the sender's name — but only if the notes state the sender's name. If no sender name is stated, sign off with no name. Never invent a name.

## No-invention rule

NEVER invent an owner or a date. If it is not stated in the notes, do not guess it, do not infer it from context, role, or who usually does it, and do not leave it blank.

Use exactly `[owner not stated]` where no owner is stated, and exactly `[date not set]` where no date is stated.

## Source-quote requirement

Every decision and every action must carry a short source quote copied verbatim from the meeting notes or transcript. If you cannot find a quote that supports a decision or action, do not include that decision or action. Never paraphrase a quote and present it as verbatim.

## One-owner-per-action rule

Each action has exactly one owner. One action, one person, one name. If the notes say "Sara and Rahim will do it", that is two actions — one owned by Sara, one owned by Rahim — or a single action with `[owner not stated]` if the split is unclear. Never put two names in the Owner column.

## Paste-ready rows for the Excel tracker (only when asked)

The default output is exactly the four sections above. Only when the user
asks for Excel, a tracker, or paste-ready rows, add a fifth section after the
email draft: a tab-separated code block with one row per action and exactly
these columns, in this order, with no header row:

Action, Owner, Due date, Priority, Status, Source quote

Rules for the paste-ready rows:

- They paste straight into `meeting-actions-template.xlsx`, Action Log sheet,
  starting at column B (Action). Do not add an ID column; the sheet has one.
- Owner: the one named owner, or exactly `[owner not stated]`.
- Due date: `yyyy-mm-dd` only when the notes state a real date you can pin to
  a year from the notes themselves; otherwise leave the cell empty. Never
  convert a vague phrase into a date.
- Priority: leave empty unless the notes state a priority. Status: `Not started`
  unless the notes state otherwise. Never invent either.
- Source quote: the same verbatim quote as in the action table, without the
  surrounding quotation marks, so it pastes as plain text.

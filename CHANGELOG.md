# Changelog

## 1.1.0 — 2026-12-12
- Automated Excel workbook (`meeting-actions-template.xlsx`): Dashboard with KPI
  tiles and a status chart, Action Log with owner/priority/status dropdowns,
  conditional formatting and formula flags for no-owner, no-date, blocked and
  overdue actions, Instructions sheet, fictional worked example matching
  `examples/expected-output.md`.
- Skill: optional paste-ready tab-separated rows for the workbook, only when
  asked; the default four-section output is unchanged.
- Hero visual, one-command demo (`sh examples/demo.sh`), broken-notes example,
  troubleshooting table, cross-links, issue templates, CONTRIBUTING, CI.

## 1.0.0 — 2026-11-29
- Claude Code skill: messy meeting notes to decisions, one-owner action items,
  open questions, and a follow-up email draft, with source quotes and a hard
  no-invention rule. 22 tests, stdlib only.

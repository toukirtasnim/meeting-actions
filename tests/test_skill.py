"""Tests for the meeting-actions Claude Code skill.

Stdlib only. No network. Run with:
    python3 -m unittest discover -s tests
from the repo root.
"""

import os
import re
import unittest

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKILL_PATH = os.path.join(REPO_ROOT, "meeting-actions", "SKILL.md")
TRANSCRIPT_PATH = os.path.join(REPO_ROOT, "examples", "example-transcript.md")
EXPECTED_PATH = os.path.join(REPO_ROOT, "examples", "expected-output.md")

NO_INVENTION_RULE = (
    "NEVER invent an owner or a date. If it is not stated in the notes, "
    "do not guess it, do not infer it from context, role, or who usually "
    "does it, and do not leave it blank."
)


def parse_frontmatter(text):
    """Parse simple `key: value` YAML frontmatter between --- markers.

    Only supports single-line scalar values, which is all this skill uses.
    """
    match = re.match(r"^---\n(.*?)\n---\n", text, re.DOTALL)
    if not match:
        raise ValueError("SKILL.md has no valid frontmatter block")
    data = {}
    current_key = None
    for line in match.group(1).splitlines():
        if re.match(r"^[A-Za-z0-9_-]+:", line):
            key, _, value = line.partition(":")
            current_key = key.strip()
            data[current_key] = value.strip()
        elif current_key and line.startswith((" ", "\t")):
            # Continuation line of a folded value.
            data[current_key] += " " + line.strip()
    return data


def action_table_rows(expected_text):
    """Return the data rows of the action table as lists of cell strings."""
    rows = []
    for line in expected_text.splitlines():
        line = line.strip()
        if not line.startswith("|"):
            continue
        cells = [c.strip() for c in line.strip("|").split("|")]
        if len(cells) != 4:
            continue
        if cells[0].lower() == "action":
            continue  # header row
        if set(cells[0]) <= {"-", " "}:
            continue  # separator row
        rows.append(cells)
    return rows


class TestSkillFrontmatter(unittest.TestCase):
    def setUp(self):
        with open(SKILL_PATH, encoding="utf-8") as f:
            self.skill = f.read()
        self.fm = parse_frontmatter(self.skill)

    def test_frontmatter_parses(self):
        self.assertIn("name", self.fm)
        self.assertIn("description", self.fm)

    def test_name(self):
        self.assertEqual(self.fm["name"], "meeting-actions")
        self.assertLessEqual(len(self.fm["name"]), 64)

    def test_description_present_and_bounded(self):
        desc = self.fm["description"]
        self.assertTrue(desc, "description must not be empty")
        self.assertLess(len(desc), 15000)

    def test_description_has_use_when_trigger(self):
        self.assertIn("Use when", self.fm["description"])

    def test_no_invention_rule_verbatim(self):
        self.assertIn(NO_INVENTION_RULE, self.skill)

    def test_one_owner_rule_present(self):
        self.assertIn("Exactly ONE owner per action", self.skill)

    def test_zero_action_fallback_present(self):
        self.assertIn("No action items.", self.skill)

    def test_email_signoff_fallback_present(self):
        self.assertIn("If no sender name is stated, sign off with no name",
                      self.skill)

    def test_readme_install_creates_skills_dir(self):
        with open(os.path.join(REPO_ROOT, "README.md"),
                  encoding="utf-8") as f:
            readme = f.read()
        self.assertIn("mkdir -p ~/.claude/skills/", readme)

    def test_skill_example_quotes_are_verbatim(self):
        # Any quote the skill presents as a source-quote example
        # (a bullet ending — "quote") must appear verbatim in the
        # example transcript, per the skill's own no-paraphrase rule.
        with open(TRANSCRIPT_PATH, encoding="utf-8") as f:
            transcript = f.read()
        quotes = re.findall(r'— "([^"]+)"', self.skill)
        self.assertGreaterEqual(len(quotes), 1,
                                "skill should show at least one example quote")
        for quote in quotes:
            self.assertIn(quote, transcript,
                          f"skill example quote not in transcript: {quote!r}")


class TestExampleConsistency(unittest.TestCase):
    def setUp(self):
        with open(TRANSCRIPT_PATH, encoding="utf-8") as f:
            self.transcript = f.read()
        with open(EXPECTED_PATH, encoding="utf-8") as f:
            self.expected = f.read()
        self.rows = action_table_rows(self.expected)

    def test_transcript_line_count(self):
        lines = [ln for ln in self.transcript.splitlines() if ln.strip()]
        self.assertGreaterEqual(len(lines), 15)
        self.assertLessEqual(len(lines), 25)

    def test_section_order(self):
        sections = [
            "## 1. Decisions made",
            "## 2. Action items",
            "## 3. Open questions",
            "## 4. Follow-up email draft",
        ]
        positions = [self.expected.index(s) for s in sections]
        self.assertEqual(positions, sorted(positions))

    def test_at_least_one_decision(self):
        decision_section = self.expected.split("## 2. Action items")[0]
        bullets = [ln for ln in decision_section.splitlines()
                   if ln.strip().startswith("- ")]
        self.assertGreaterEqual(len(bullets), 1)

    def test_action_count(self):
        self.assertGreaterEqual(len(self.rows), 3)
        self.assertLessEqual(len(self.rows), 4)

    def test_action_mix(self):
        owners = [r[1] for r in self.rows]
        dates = [r[2] for r in self.rows]
        has_owner_and_date = any(
            o != "[owner not stated]" and d != "[date not set]"
            for o, d in zip(owners, dates)
        )
        has_owner_no_date = any(
            o != "[owner not stated]" and d == "[date not set]"
            for o, d in zip(owners, dates)
        )
        has_no_owner = any(o == "[owner not stated]" for o in owners)
        self.assertTrue(has_owner_and_date,
                        "need at least one action with owner and date")
        self.assertTrue(has_owner_no_date,
                        "need at least one action with owner but no date")
        self.assertTrue(has_no_owner,
                        "need at least one action with no owner stated")

    def test_no_action_has_two_owners(self):
        for row in self.rows:
            owner = row[1]
            self.assertNotIn(" and ", owner)
            self.assertNotIn(",", owner)
            self.assertNotIn("/", owner)

    def test_every_action_quote_in_transcript(self):
        for row in self.rows:
            quote = row[3].strip().strip('"')
            self.assertTrue(quote, "action must have a source quote")
            self.assertIn(quote, self.transcript,
                          f"action quote not in transcript: {quote!r}")

    def test_every_decision_quote_in_transcript(self):
        decision_section = self.expected.split("## 2. Action items")[0]
        for quote in re.findall(r'"([^"]+)"', decision_section):
            self.assertIn(quote, self.transcript,
                          f"decision quote not in transcript: {quote!r}")

    def test_every_quoted_string_in_transcript(self):
        for quote in re.findall(r'"([^"]+)"', self.expected):
            self.assertIn(quote, self.transcript,
                          f"quoted string not in transcript: {quote!r}")

    def test_owners_come_from_transcript_or_marker(self):
        for row in self.rows:
            owner = row[1]
            if owner == "[owner not stated]":
                continue
            self.assertIn(owner, self.transcript,
                          f"owner not in transcript: {owner!r}")

    def test_dates_come_from_transcript_or_marker(self):
        for row in self.rows:
            date = row[2]
            if date == "[date not set]":
                continue
            self.assertIn(date, self.transcript,
                          f"date not in transcript: {date!r}")

    def test_open_questions_present(self):
        section = self.expected.split("## 3. Open questions")[1]
        section = section.split("## 4. Follow-up email draft")[0]
        bullets = [ln for ln in section.splitlines()
                   if ln.strip().startswith("- ")]
        self.assertGreaterEqual(len(bullets), 1)
        self.assertLessEqual(len(bullets), 2)


if __name__ == "__main__":
    unittest.main()

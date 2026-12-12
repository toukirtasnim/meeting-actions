#!/bin/sh
# Demo: show the fictional example output, then run the test suite that
# proves the skill, transcript, and expected output agree. No chmod needed.
set -eu
cd "$(dirname "$0")/.."
echo "== Example output (examples/expected-output.md) =="
cat examples/expected-output.md
echo
echo "== Tests =="
python3 -m unittest discover -s tests
echo "Demo OK: open meeting-actions-template.xlsx for the same 4 actions in Excel."

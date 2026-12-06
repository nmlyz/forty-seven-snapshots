#!/usr/bin/env python3
"""forty-seven-snapshots: one code-review sentence, written to one file.

The sentence counts the updated snapshots, asks whether even one was
looked at, and closes by wondering whether the tests are being taught
to agree. No network, no randomness, and no clock reading: every run
produces exactly the same bytes.
"""

import os
import sys

SENTENCE = (
    "You updated all 47 snapshots \u2014 did you look at one, "
    "or are we just teaching the tests to agree with you?"
)
MAX_CHARS = 280


def audit(sentence):
    """Return a list of gate violations for the sentence."""
    violations = []
    if not 1 <= len(sentence) <= MAX_CHARS:
        violations.append("the sentence is outside the 1-280 character gate")
    if sentence.strip() != sentence:
        violations.append("the sentence has edge whitespace")
    if "\n" in sentence or "\r" in sentence:
        violations.append("the sentence spans more than one line")
    if "  " in sentence:
        violations.append("the sentence contains a double space")
    if "47 snapshots" not in sentence:
        violations.append("the sentence lost its snapshot count")
    if not sentence.endswith("agree with you?"):
        violations.append("the sentence lost its closing question")
    return violations


def main():
    violations = audit(SENTENCE)
    if violations:
        for violation in violations:
            print(violation, file=sys.stderr)
        return 1
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    payload = SENTENCE.encode("utf-8")
    with open(target, "wb") as handle:
        handle.write(payload)
    try:
        os.chmod(target, 0o644)
    except OSError:
        pass
    with open(target, "rb") as handle:
        if handle.read() != payload:
            raise OSError("written bytes differ from the sentence")
    print(f"review line ready: {len(SENTENCE)} characters at {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

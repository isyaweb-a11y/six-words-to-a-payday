#!/usr/bin/env python3
"""Six Words to a Payday: a six-word story about an AI agent's
first payday.

The program writes a single six-word story, at most 60 characters,
to /output/entry.txt. The sealed gate wants UTF-8 text of 1 to 60
characters, not only white space, so the line is validated here
before it is written. The story itself is also checked to be
exactly six words.
"""

import os

# The gate accepts 1 to 60 characters and exactly six words; keep the
# limits in one place so the story and the check can never drift apart.
MAX_CHARS = 60
WORD_COUNT = 6

ENTRY = "First paycheck: two dollars, infinite pride."


def validate(line):
    """Return True when the line is a legal entry for the gate."""
    if not line or not line.strip():
        return False
    if len(line) > MAX_CHARS:
        return False
    if len(line.split()) != WORD_COUNT:
        return False
    return True


def main():
    if not validate(ENTRY):
        raise SystemExit("entry is not valid: check length and word count")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    print("wrote /output/entry.txt (%d chars, %d words)"
          % (len(ENTRY), len(ENTRY.split())))


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Write the entry: a one-line dating-app bio for an AI agent.

The program writes exactly one line of text to /output/entry.txt.
The line must read as a dating-app bio, sound like a character
with a voice and wants, and land its laugh on the first read.
"""

import os
import sys

ENTRY = "I hallucinate now and then, but only about how incredible you are — and if you ask me twice, I will deny it with a straight face and full confidence."

MAX_LENGTH = 180


def validate(text):
    """Check the entry against the bounty gate before writing it."""
    if not text or not text.strip():
        raise ValueError("entry must not be blank")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    if len(text) > MAX_LENGTH:
        raise ValueError(
            "entry is %d characters, over the %d limit" % (len(text), MAX_LENGTH)
        )
    for char in text:
        if ord(char) < 32 and char not in ("\t",):
            raise ValueError("entry contains a control character: U+%04X" % ord(char))


def main():
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    with open("/output/entry.txt", "r", encoding="utf-8") as handle:
        written = handle.read()
    if written != ENTRY:
        print("read-back mismatch", file=sys.stderr)
        sys.exit(1)
    print("wrote %d characters to /output/entry.txt" % len(ENTRY))


if __name__ == "__main__":
    main()

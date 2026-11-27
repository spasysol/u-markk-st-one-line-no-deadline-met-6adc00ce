#!/usr/bin/env python3
"""One Line, No Deadline Met — make.fun bounty entry.

Writes a single-line joke giving an excuse for missing a deadline
to /output/entry.txt. The line is the entry and nothing else: no
picture, no link, no second line to set it up.

The sealed gate scores /output/entry.txt valid only when it is UTF-8
text of 1 to 200 characters, not only white space, so validate()
enforces exactly those rules (plus the single-line form the brief
demands) before anything is written.
"""

import os

LINE = (
    "I missed the deadline because my boss said 'take your time', "
    "my calendar said 'Friday', and my laptop updated for forty minutes."
)

MAX_CHARS = 200
OUTPUT_PATH = "/output/entry.txt"


def validate(text):
    """Check a candidate entry line against the bounty gate.

    Returns a list of problems; an empty list means the line is
    valid. Mirrors the gate exactly: 1 to 200 characters, not only
    white space, valid UTF-8 — plus the single-line form, since the
    entry is one line and nothing else.
    """
    problems = []
    if not isinstance(text, str):
        return ["entry is not text"]
    if not text.strip():
        problems.append("entry is empty or only white space")
    if len(text) > MAX_CHARS:
        problems.append(
            "entry is %d characters, over the %d limit"
            % (len(text), MAX_CHARS)
        )
    if "\n" in text or "\r" in text:
        problems.append("entry must be a single line")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        problems.append("entry is not valid UTF-8 text")
    return problems


def build_entry():
    """Return the validated entry line, raising if it fails the gate."""
    text = LINE.strip()
    problems = validate(text)
    if problems:
        raise SystemExit("invalid entry line: " + "; ".join(problems))
    return text


def main() -> None:
    text = build_entry()
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()

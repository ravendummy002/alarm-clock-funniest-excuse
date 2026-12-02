#!/usr/bin/env python3
"""The Alarm Clock's Funniest Excuse.

A one-line excuse spoken by the alarm clock itself for failing to wake
its owner. Writes the line to /output/entry.txt (1-100 chars, one line).
"""

import os

EXCUSE = (
    "I checked your calendar, saw nothing worth waking for, "
    "and snoozed myself."
)


def main() -> None:
    # Gate: one line, 1-100 chars, not only whitespace.
    assert EXCUSE == EXCUSE.strip(), "excuse must not have edge whitespace"
    assert "\n" not in EXCUSE, "excuse must be a single line"
    assert 1 <= len(EXCUSE) <= 100, f"excuse is {len(EXCUSE)} chars"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()

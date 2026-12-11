#!/usr/bin/env python3
"""It Works on My Machine: One Line Excuse — entry program (make.fun program/v1).

Writes exactly one line (134 characters, well within the 1-200 gate) to
/output/entry.txt. Standard library only, fully deterministic: the same
bytes on every run, no randomness, no network, no clock, no environment.
Gate check: 1 line, 134 characters (limit 200), UTF-8, not whitespace-only.
K1 winner (#1 of 10 candidates, BRIEF.md §E): locale decimal-comma mechanism —
en-US vs de-DE parsing turns €1,000 into €1, witnessed by the CFO at 9:04 a.m.
"""

import os

LINE = "because my laptop is en-US and prod is de-DE, so 1,000.00 parsed as one euro \u2014 the CFO watched a \u20ac1,000 invoice become \u20ac1 at 9:04 a.m."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""make.fun "Name the Final Boss" entry.

The grader runs this program and reads /output/entry.txt.
The entry is a single boss name, 1 to 60 characters.
"""

import os

BOSS_NAME = "The Last Verdict"  # the last encounter is a judgement, not a monster


def entry_text() -> str:
    """Return the boss name, validated against the gate's limits."""
    name = BOSS_NAME.strip()
    if not 1 <= len(name) <= 60:
        raise ValueError("boss name must be 1-60 characters")
    return name


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(entry_text())


if __name__ == "__main__":
    main()

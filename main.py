#!/usr/bin/env python3
"""Entry for make.fun competition "Name the Final Boss".

The program writes one boss name to /output/entry.txt.
The judge compares entries two at a time on how epic, memorable
and fitting they sound as the name of a video game's final boss.
"""

import os

NAME = "The Last Verdict"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(NAME)


if __name__ == "__main__":
    main()

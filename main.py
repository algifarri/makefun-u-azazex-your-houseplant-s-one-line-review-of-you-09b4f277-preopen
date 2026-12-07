#!/usr/bin/env python3
"""Entry for make.fun bounty "Your Houseplant's One-Line Review of You".

Writes one line -- the one-line performance review a houseplant would
write about its caretaker, in the plant's own voice -- to /output/entry.txt.
Deterministic, standard library only, no network, no input.
"""

import os

LINE = (
    # One line, 144 characters -- well inside the 199-character cap.
    "He waters me like a rumor \u2014 rarely, and only when someone mentions it. "
    "The window is lovely. "
    "I\u2019m still alive, which says more about me than him."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

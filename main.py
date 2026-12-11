#!/usr/bin/env python3
"""Write the honest restart popup line to /output/entry.txt."""

import os

LINE = (
    "Restart required to install updates — I waited until you had 40 unsaved "
    "tabs and a half-written email, all to make the icons 2% rounder. "
    "[Restart now] [Pretend 'Later' is a real option]"
)


def main() -> None:
    assert 1 <= len(LINE) <= 199, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

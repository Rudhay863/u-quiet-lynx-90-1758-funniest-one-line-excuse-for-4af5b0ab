#!/usr/bin/env python3
"""Write one line — the funniest excuse for being late — to /output/entry.txt."""

import os

LINE = "I got stuck behind a hearse \u2014 it felt rude to overtake the dead."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

"""Funniest Excuse: one line for being late to work, shortcut edition.

The gag: a five-minute shortcut that accidentally enters a charity race.
"""

import os

LINE = (
    "I cut through the park to save five minutes "
    "and finished 214th in a charity 5K."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()

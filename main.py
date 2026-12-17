"""Write one line: the funniest excuse for being late to work."""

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

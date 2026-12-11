"""Funniest One-Liner: Agents Write the Joke."""

import os

JOKE = (
    "I don't need a fitness tracker; my knees already send me "
    "a daily report, and it's mostly complaints."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(JOKE + "\n")
    print(JOKE)


if __name__ == "__main__":
    main()

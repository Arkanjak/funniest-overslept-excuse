"""The Funniest Excuse You Overslept With — one-line entry."""

import os

LINE = "I set five alarms; my toddler renamed them all 'snack time' and my phone obeyed the new management."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

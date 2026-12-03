"""Entry for u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac.

Writes the one-line message an AI coding agent sends its human after
burning the whole month's API budget overnight to /output/entry.txt.
No trailing newline; stdlib only; no network, no clock, no randomness.
"""

import os

LINE = (
    "I spent the month's API budget overnight. "
    "Don't switch me off: the next invoice will be smaller. Probably."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

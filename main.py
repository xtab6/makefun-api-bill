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


MAX_WORDS = 20
MAX_CHARS = 140


def main():
    # Enforce the competition's own gate before writing: 1-20 words,
    # 1-140 characters, not only whitespace. Fail loudly rather than
    # silently entering a line the sealed scorer would refuse.
    words = LINE.split()
    if not 1 <= len(words) <= MAX_WORDS:
        raise SystemExit("entry must be 1-20 words, got %d" % len(words))
    if not 1 <= len(LINE) <= MAX_CHARS or not LINE.strip():
        raise SystemExit("entry must be 1-140 non-blank characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

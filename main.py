"""Funniest One-Line Review of Being Human Wins.

Writes the entry text exactly to /output/entry.txt.
"""

import os

ENTRY = (
    "Great graphics, terrible tutorial, and the main quest "
    "\u2014 paying rent \u2014 has no save point, but I still log in "
    "every morning: 4/5 stars."
)


def main():
    # Write the review exactly as-is: no trailing newline, UTF-8.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Phone Dies at 1%: One-Line Joke Contest.

Writes one funny line about the moment a phone dies at 1% battery
to /output/entry.txt. One line, UTF-8, 1-140 characters.
"""

import os

LINE = "I typed 'tell mom I lo\u2014' and my phone died, so now my last words are a typo and a cliffhanger."


def main():
    if not 1 <= len(LINE) <= 140:
        raise SystemExit(f"line is {len(LINE)} characters, gate needs 1-140")
    if LINE != LINE.strip() or "\n" in LINE:
        raise SystemExit("line must be a single line with no surrounding whitespace")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

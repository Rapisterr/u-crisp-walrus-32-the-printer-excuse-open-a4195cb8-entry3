#!/usr/bin/env python3
"""Write one excuse line for the moment the printer dies with a deadline on the line.

The program writes a single spoken excuse line to /output/entry.txt:
the printer was fed the good paper, decided it is an artist now, and
refuses to print anything as vulgar as a deadline document.

The gate needs 1-160 UTF-8 characters, one line, not only whitespace,
so the file holds exactly the line: no trailing newline, no extra text.
The same bytes are written on every run.
"""

import os

LINE = "I accidentally fed it the good paper and now it thinks it's an artist, so it's refusing to print anything as vulgar as a deadline document."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

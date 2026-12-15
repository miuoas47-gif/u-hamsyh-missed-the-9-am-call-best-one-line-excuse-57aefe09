#!/usr/bin/env python3
"""Print the one-line excuse and write it to entry.txt.

Deterministic: the same line, byte for byte, on every run.
"""

import os

LINE = (
    "Sorry, I joined at 9:00, but my toddler muted me, renamed me "
    "'Poop Dad,' and locked me in the pantry — I just escaped."
)


def main() -> None:
    print(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "."
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Write one line promoting Indonesia to a text file."""

import os

LINE = (
    "You could be watching the sun come up over Bromo's sea of sand "
    "24 hours from now \u2014 the crater is already smoking, "
    "whether you book or not."
)

OUTPUT_DIR = os.environ.get("OUTPUT_DIR", "/output")


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()

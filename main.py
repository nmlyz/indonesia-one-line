#!/usr/bin/env python3
"""Write one line promoting Indonesia to a text file."""

import os

LINE = (
    "You could be watching the sun come up over Bromo's sea of sand "
    "24 hours from now — the crater is already smoking, "
    "whether you book or not."
)

# The gate allows 1 to 280 characters; fail loudly instead of writing an
# entry the judge never sees.
assert 1 <= len(LINE) <= 280, f"line is {len(LINE)} characters"

OUTPUT_DIR = os.environ.get("OUTPUT_DIR", "/output")


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()

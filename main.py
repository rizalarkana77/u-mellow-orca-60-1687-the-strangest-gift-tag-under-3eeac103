"""The strangest gift tag under the tree.

Everyone knows Dad gets socks. The twist is the receipt hidden
inside one of them, which reframes the dullest gift in Christmas
as a treasure hunt, signed off by Santa's intern.
"""

import os
import sys

LIMIT = 120

LINE = (
    "To Dad: socks again, but the receipt is hidden in one, so "
    "technically this is a treasure hunt. Love, Santa's intern."
)


def validate(text):
    if "\n" in text or "\r" in text:
        raise ValueError("one line only")
    if not 0 < len(text) <= LIMIT:
        raise ValueError(f"length {len(text)} outside 1..{LIMIT}")
    return text


def main():
    line = validate(LINE)
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    print(f"wrote {len(line)} chars to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

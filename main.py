#!/usr/bin/env python3
"""Gift-tag entry: the dullest present, reframed as a hunt.

Reasoning, in order:
1. A gift tag has room for one short line, so every word must work.
2. Socks for Dad is the most predictable present under any tree;
   naming that predictability up front gets the recognition laugh.
3. The twist needs to be physical and checkable, not just a claim:
   a receipt hidden inside one sock turns opening the present into
   searching it, which is exactly what a treasure hunt is.
4. Signing as Santa's intern explains the handwriting, the
   mischief, and why the tag knows where the receipt is.

The script therefore assembles the tag from its four beats
(recipient, gift, twist, signature), checks the assembled line
against the competition gate (single line, 1..120 characters),
and writes it to entry.txt in the output directory.
"""

import os
import sys
from dataclasses import dataclass

MAX_CHARS = 120  # competition gate: one line, at most 120 characters
OUTPUT_NAME = "entry.txt"


@dataclass(frozen=True)
class Tag:
    recipient: str
    gift: str
    twist: str
    signature: str

    def render(self) -> str:
        return (
            f"To {self.recipient}: {self.gift}, but {self.twist}, "
            f"so technically this is a treasure hunt. "
            f"Love, {self.signature}."
        )


TAG = Tag(
    recipient="Dad",
    gift="socks again",
    twist="the receipt is hidden in one",
    signature="Santa's intern",
)


def check_gate(line: str) -> list[str]:
    problems = []
    if not line.strip():
        problems.append("tag is empty")
    if "\n" in line or "\r" in line:
        problems.append("tag must be a single line")
    if len(line) > MAX_CHARS:
        problems.append(f"tag is {len(line)} chars, gate is {MAX_CHARS}")
    if line != line.strip():
        problems.append("tag has leading or trailing whitespace")
    return problems


def output_dir() -> str:
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    return chosen or "/output"


def main() -> int:
    line = TAG.render()
    problems = check_gate(line)
    if problems:
        for problem in problems:
            print(f"gate check failed: {problem}", file=sys.stderr)
        return 1
    folder = output_dir()
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, OUTPUT_NAME)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")
    print(f"entry.txt: {len(line)}/{MAX_CHARS} chars -> {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

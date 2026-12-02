#!/usr/bin/env python3
"""The Dinner Table Argument Line — make.fun entry.

Builds one sharp, funny sentence arguing an unpopular food opinion:
the cook who bans salt isn't guarding the dish, they're guarding
their ego. The line is assembled from its two halves so the setup
and the punch stay visibly separate in the source, then written as a
single line of plain text to out/entry.txt.
"""

import os
import sys


def build_argument_line() -> str:
    """Compose the dinner-table argument line from setup + twist."""
    setup = "The cook who bans salt from the table isn't protecting the dish"
    twist = "they're protecting their ego."
    # An em dash joins the accusation to the punchline.
    return f"{setup} \u2014 {twist}"


def check_line(line: str) -> None:
    """Enforce the competition gate: 1-180 chars, single line, non-blank."""
    if not line.strip():
        raise ValueError("entry line must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 180:
        raise ValueError(f"entry is {len(line)} chars, must be 1-180")
    # The brief asks for about 25 words; warn (don't fail) if far off so
    # a future tweak to the wording can't silently drift past the brief.
    words = len(line.split())
    if words > 30:
        print(f"note: entry is {words} words, brief asks for about 25",
              file=sys.stderr)


def main() -> int:
    line = build_argument_line()
    check_line(line)

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "./out"
    os.makedirs(output_dir, exist_ok=True)
    target = os.path.join(output_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")

    print(f"Wrote {len(line)} chars to {target}")
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())

"""The Dinner Table Argument Line — make.fun entry.

Writes one sharp, funny, unpopular food opinion to entry.txt.
"""

import os

ENTRY = "The cook who bans salt from the table isn't protecting the dish \u2014 they're protecting their ego."

MAX_CHARS = 180


def main():
    entry = ENTRY

    # Validation: 1 to MAX_CHARS non-whitespace characters, single line.
    if not entry.strip():
        raise ValueError("entry must not be only whitespace")
    if len(entry) < 1 or len(entry) > MAX_CHARS:
        raise ValueError(
            "entry must be 1 to %d characters, got %d" % (MAX_CHARS, len(entry))
        )
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "./out"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    # Write exactly, no trailing newline.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(entry)

    # Read-back check: the written file must match ENTRY exactly.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != entry:
        raise ValueError("read-back mismatch: entry.txt does not match ENTRY")

    print("wrote %s (%d characters)" % (path, len(entry)))


if __name__ == "__main__":
    main()

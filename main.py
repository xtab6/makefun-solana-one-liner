#!/usr/bin/env python3
"""The Solana One-Liner Open — entry.

Writes one line of copy pitching Solana to someone who has never used
the network, to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).

The line names two things the network really does well — sub-second
settlement and sub-cent fees — in plain words, with one concrete twist
a first-time reader can repeat to a friend.
"""

import os
import sys

# One line, max 200 characters. Original copy, written for this entry.
LINE = (
    "Solana moves money across the world in about half a second, "
    "for less than a cent \u2014 the dollar you send is the dollar they get."
)

MAX_CHARS = 200


def main() -> int:
    # Gate-identical validation: 1-200 chars, single line, not blank.
    if not LINE or LINE != LINE.strip():
        print("entry line must be non-empty with no leading/trailing space",
              file=sys.stderr)
        return 1
    if "\n" in LINE or "\r" in LINE:
        print("entry line must be a single line", file=sys.stderr)
        return 1
    if len(LINE) > MAX_CHARS:
        print(f"entry line is {len(LINE)} chars, over the {MAX_CHARS} cap",
              file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    # Write exactly the line, atomically: temp file in the same directory,
    # then rename, so a reader never sees a half-written entry.
    tmp_path = path + ".tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.replace(tmp_path, path)
    # Verify by reading the file back: byte-identical to the line, no
    # trailing newline, valid UTF-8. A mismatch means the entry is not
    # what the gate would judge, so fail loudly instead of passing on.
    with open(path, "rb") as f:
        written = f.read()
    if written.decode("utf-8") != LINE:
        print("entry.txt does not match the entry line after write",
              file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

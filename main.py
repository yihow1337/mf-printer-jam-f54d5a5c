#!/usr/bin/env python3
"""make.fun entry: a one-line printer excuse for jamming again.

Reads the single source-of-truth line from entry.txt (next to this file) and
writes it, byte for byte, to the competition output as entry.txt. The output
directory is $MAKEFUN_OUTPUT_DIR, or /output if that is unset. Writing the
same fixed file every run makes the output identical on every run.
"""

import os
import sys


def read_line():
    """Return the one-line excuse from entry.txt, next to this file."""
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "entry.txt"), "r", encoding="utf-8") as f:
        # Drop a trailing newline so the artifact is one bare line, with bytes
        # that stay identical no matter how the source file happens to be saved.
        line = f.read().rstrip("\n")
    if not line.strip():
        raise SystemExit("entry.txt is empty; refusing to write an invalid entry")
    return line


def main():
    line = read_line()
    out = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())

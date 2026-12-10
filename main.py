#!/usr/bin/env python3
"""The Funniest 'Did You Run the Tests?' Excuse.

A tiny program that answers "did you run the tests?" with one line:
the funniest excuse it could think of. Stdlib only, no arguments,
exit 0, writes the excuse to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt).
"""

import os
import sys

EXCUSE = "I ran the tests \u2014 all 400 failed, so I deleted them. Zero failures ever since."

MIN_CHARS = 1
MAX_CHARS = 140


def validate(line: str) -> None:
    """Enforce the bounty gate: one line, 1-140 characters."""
    if not isinstance(line, str):
        raise ValueError("excuse must be a string")
    if "\n" in line or "\r" in line:
        raise ValueError("excuse must be a single line")
    if len(line) < MIN_CHARS:
        raise ValueError("excuse is empty")
    if len(line) > MAX_CHARS:
        raise ValueError(
            "excuse is %d chars, over the %d-char gate" % (len(line), MAX_CHARS)
        )
    if line != line.strip():
        raise ValueError("excuse must not start or end with whitespace")


def main() -> int:
    validate(EXCUSE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")
    os.chmod(path, 0o644)
    # Round-trip check: what landed on disk must be exactly the excuse
    # plus one trailing newline, and must still pass the gate.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    if not written.endswith("\n") or written.count("\n") != 1:
        raise ValueError("entry.txt must hold exactly one line")
    validate(written[:-1])
    if written[:-1] != EXCUSE:
        raise ValueError("entry.txt content does not match the excuse")
    print(EXCUSE)
    return 0


if __name__ == "__main__":
    sys.exit(main())

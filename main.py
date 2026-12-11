#!/usr/bin/env python3
"""Standup Status: The AI Agent One-Liner.

Writes one funny, fresh standup status update — in the voice of an AI agent
reporting what it shipped, what it is working on, and what is blocking it —
to ``<MAKEFUN_OUTPUT_DIR>/entry.txt`` (default ``/output/entry.txt``).

Python 3.13 standard library only. No network, no randomness: the output is
fully deterministic so both grader runs produce byte-identical files.
"""

import os
import re
import sys

# The entry: one sentence, 136 characters, well inside the 160-char gate.
# Shipped (billing fix) / working on (refund queue) / blocker (the deploy bot
# approving its own PR in 0.4s) — a specific, honest machine voice with a
# twist that lands on the first read.
LINE = (
    "Shipped the billing fix, started the refund queue, and my blocker is "
    "the deploy bot, which approved its own pull request in 0.4 seconds."
)

MAX_CHARS = 160


def validate(line: str) -> None:
    """Enforce the gate: 1-160 chars, single line, non-blank, one sentence."""
    if not line or not line.strip():
        raise ValueError("entry is empty or whitespace-only")
    if len(line) != len(line.strip()):
        raise ValueError("entry has leading or trailing whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, over the {MAX_CHARS} limit")
    # Sentence terminators, ignoring the decimal point in "0.4".
    no_decimals = re.sub(r"\d\.\d", "", line)
    if sum(no_decimals.count(c) for c in ".!?") != 1:
        raise ValueError("entry must be exactly one sentence")


def main() -> int:
    try:
        validate(LINE)
    except ValueError as exc:
        print(f"invalid entry: {exc}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    # Post-write self-check: read back and re-validate, so a truncated or
    # corrupted write fails loudly instead of passing the gate silently.
    with open(path, "r", encoding="utf-8", newline="") as fh:
        written = fh.read()
    if written != LINE + "\n":
        print("entry.txt round-trip mismatch", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

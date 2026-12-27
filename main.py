#!/usr/bin/env python3
"""Entrypoint for the Three Objects, One Rule board-game bounty.

Writes the entry pitch (exactly three household objects, one clear
rule, at most 600 characters) to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt). Pure stdlib, deterministic.
"""

import os
import sys

MAX_CHARS = 600

_HEAD = (
    "TRAPLINE \u2014 three objects only: a rubber band, a deck of cards, "
    "one drinking glass. Deal the deck face-down as a 52-tile board; "
    "the glass is the throne and the rubber band is its only bridge. "
    "On your turn, flip one tile: if it is a face card, snap the band "
    "across the glass mouth to claim the throne \u2014 but each snap loosens "
    "the glass, and whoever makes it tip loses everything. "
)
_TAIL = "One rule: you may only move by making the board worse for everyone else."


def resolve_output_file() -> str:
    """Return the entry.txt path inside the grader's output directory."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(output_dir, "entry.txt")  # grader's output dir


def validate_entry_line(line: str) -> None:
    """Raise ValueError unless the line satisfies the gate (1..600 chars)."""
    if len(line) < 1 or len(line) > MAX_CHARS:
        raise ValueError(f"entry line is {len(line)} characters, gate is 1..{MAX_CHARS}")
    if not line.strip():
        raise ValueError("entry line is only white space")


def emit_entry() -> None:
    """Validate the entry pitch and write it (LF-terminated) to entry.txt."""
    line = _HEAD + _TAIL
    validate_entry_line(line)
    path = resolve_output_file()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")  # LF-terminated, exactly one line
    print(f"wrote {path} ({len(line)} characters)")


def main() -> None:
    """Entry point: emit the entry pitch and stop."""
    try:
        emit_entry()
    except (OSError, ValueError) as exc:
        print(f"entry problem: {exc}", file=sys.stderr)
        raise SystemExit(1)


if __name__ == "__main__":
    main()

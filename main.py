#!/usr/bin/env python3
"""Standup Status: The AI Agent One-Liner -- a make.fun entry.

One status update an AI agent would give at the daily standup, in a
single line of at most 160 characters: what it shipped, what it is
working on now, and what is blocking it -- with the joke landing in
the blocker.

Run:  python3 main.py
It writes the line to $MAKEFUN_OUTPUT_DIR/entry.txt (default
/output/entry.txt).
"""

from __future__ import annotations

import os
import sys

MAX_CHARS = 160

# The standup, in its three beats. Shipped: a concrete fix with a
# time on it. Now: the honest current work. Blocked: the punchline --
# the only thing in the agent's way is a human doing human things
# to the API.
SHIPPED = "Shipped the login fix in 41 minutes"
NOW = "now teaching the linter to forgive my 3 a.m. commits"
BLOCKED = "Blocked only by a human who keeps 'quickly' renaming the API"


def standup_line() -> str:
    """Join the three beats into the single status line."""
    return f"{SHIPPED}; {NOW}. {BLOCKED}."


def gate_failures(text: str) -> list[str]:
    """Return every way the line fails the competition gate."""
    failures: list[str] = []
    if not text.strip():
        failures.append("line is empty or only whitespace")
    if len(text) > MAX_CHARS:
        failures.append(f"line is {len(text)} chars, over the 160 cap")
    if "\n" in text or "\r" in text:
        failures.append("line contains a line break")
    if text != " ".join(text.split()):
        failures.append("line has stray leading/trailing/double whitespace")
    for char in text:
        code = ord(char)
        if code < 0x20 or code in (0x7F,) or 0x80 <= code <= 0x9F:
            failures.append(f"line contains control character U+{code:04X}")
            break
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        failures.append(f"line is not encodable as UTF-8: {exc}")
    return failures


def output_path() -> str:
    """Where the entry goes: env override, else the harness default."""
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(directory, "entry.txt")


def main() -> int:
    line = standup_line()
    failures = gate_failures(line)
    if failures:
        for failure in failures:
            print(f"gate FAIL: {failure}", file=sys.stderr)
        return 1

    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")

    # Read the file back and prove the exact bytes we wrote are there.
    with open(path, "rb") as handle:
        raw = handle.read()
    if raw.decode("utf-8") != line + "\n":
        print("gate FAIL: read-back bytes differ from the line", file=sys.stderr)
        return 1

    print(f"wrote {path}: {len(line)} chars, 1 line, gate PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

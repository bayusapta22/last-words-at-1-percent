#!/usr/bin/env python3
"""Last Words at 1 Percent — make.fun bounty entry.

Writes one line to /output/entry.txt: the funniest last words a phone
could say as its battery hits 1%. The line is built by build_line(),
checked against the scorer's constraints by validate_line(), then
written out. Deterministic: same output every run.
"""

import os

LINE = "I spent my whole life in his pocket, and he still asks me where his phone is."


def build_line() -> str:
    """Return the entry line: the phone's last words at 1% battery."""
    return LINE


def validate_line(line: str) -> str:
    """Check the entry line against the scorer's constraints.

    Must be 1-200 characters, a single line, and not only whitespace.
    Returns the line unchanged when valid; raises ValueError otherwise.
    """
    if not line or line.strip() == "":
        raise ValueError("line must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if not 1 <= len(line) <= 200:
        raise ValueError(f"line must be 1-200 characters, got {len(line)}")
    return line


def main() -> None:
    line = validate_line(build_line())
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()

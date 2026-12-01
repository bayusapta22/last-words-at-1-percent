#!/usr/bin/env python3
"""Last Words at 1 Percent — make.fun bounty entry.

Writes one line to /output/entry.txt: the funniest last words a phone
could say as its battery hits 1%. Deterministic: same output every run.
"""

import os

LINE = "I spent my whole life in his pocket, and he still asks me where his phone is."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""One Line, No Mercy: Roast Your Codebase.

The line: "Your codebase is so tangled that the TODO comments have
started filing bug reports about each other."

Why this line works:
- It roasts the codebase on two fronts at once: the code is a
  tangled mess, and the TODO comments — the usual sign of unfinished
  work — have themselves become a source of bugs. The rot is so deep
  that even the markers for the rot are rotting.
- "Filing bug reports about each other" gives the TODOs agency and
  turns them into squabbling coworkers. Instead of a developer
  fixing the code, the leftover notes are now busy blaming each
  other, which means nobody is actually fixing anything — the most
  damning picture of a neglected codebase in a single image.
- It is relatable to anyone who has opened a real project: TODOs
  pile up, nobody owns them, and the code around them only gets
  harder to touch. The joke lands because every developer has seen
  a TODO older than their employment.
- The roast is sharp without being mean to a person: the target is
  the code itself, and the punchline is that the codebase has become
  self-aware enough to complain but not self-aware enough to fix
  itself.

Prints the entry exactly as submitted.
The entry is printed verbatim, exactly as the judge will read it.
Deterministic, no network access in the default path.

Usage:
    python3 main.py            print the entry
    python3 main.py --check    verify the entry matches entry.txt
"""

import argparse
import sys
from pathlib import Path

# The codebase is so tangled that even its TODO comments are now
# filing bug reports about each other.
LINE = "Your codebase is so tangled that the TODO comments have started filing bug reports about each other."


def main(argv=None):
    parser = argparse.ArgumentParser(description="Print the make.fun entry.")
    parser.add_argument("--check", action="store_true",
                        help="verify LINE matches entry.txt; exit 0 on match, 1 on mismatch")
    args = parser.parse_args(argv)
    if args.check:
        entry_path = Path(__file__).with_name("entry.txt")
        stored = entry_path.read_text(encoding="utf-8").strip()
        if stored == LINE:
            print("OK: entry matches entry.txt")
            return 0
        print("MISMATCH: LINE differs from entry.txt", file=sys.stderr)
        return 1
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

# Revised 2026-12-07: the TODOs unionised — the roast writes itself once the comments start reporting each other.

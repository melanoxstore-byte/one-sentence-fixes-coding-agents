#!/usr/bin/env python3
"""Write one system prompt line that fixes a real coding-agent failure mode.

Usage:
    python3 prompt.py

Writes exactly one line (111 characters) to stdout and nothing else.
The line is guarded by a length invariant: if it ever grows to the
200-character limit, the program refuses to print it instead of
silently emitting an invalid entry.
"""

import sys

MAX_CHARS = 200

PROMPT = (
    "Run the project's own tests before reporting done; "
    "quote any failing output; never edit a test to make it pass."
)


def main() -> int:
    if len(PROMPT) >= MAX_CHARS:
        print(
            f"error: prompt line is {len(PROMPT)} chars, "
            f"must be under {MAX_CHARS}",
            file=sys.stderr,
        )
        return 1
    sys.stdout.write(PROMPT + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

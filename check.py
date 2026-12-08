#!/usr/bin/env python3
"""Check that prompt.py meets the bounty rules.

Rules checked:
  1. prompt.py exits successfully, from any working directory.
  2. stdout is exactly one line plus one trailing newline — no more.
  3. The line is under 200 characters.
  4. The line is one sentence: exactly one period, the terminator.
  5. The line is ASCII-only, with no leading or trailing whitespace.
  6. stderr is empty.

Usage:
    python3 check.py
"""

import subprocess
import sys
from pathlib import Path

MAX_CHARS = 200


def main() -> int:
    here = Path(__file__).resolve().parent
    result = subprocess.run(
        [sys.executable, str(here / "prompt.py")],
        capture_output=True,
        text=True,
        check=False,
    )
    if result.returncode != 0:
        print(f"FAIL: prompt.py exited with code {result.returncode}")
        print(result.stderr, end="")
        return 1
    if result.stderr:
        print(f"FAIL: prompt.py wrote to stderr: {result.stderr!r}")
        return 1

    out = result.stdout
    if not out.endswith("\n") or out.endswith("\n\n"):
        print("FAIL: stdout must end with exactly one newline")
        return 1

    lines = out.splitlines()
    if len(lines) != 1:
        print(f"FAIL: expected exactly 1 line, got {len(lines)}")
        return 1

    line = lines[0]
    if line != line.strip():
        print("FAIL: line has leading or trailing whitespace")
        return 1
    if not line.isascii():
        print("FAIL: line is not ASCII-only")
        return 1
    if len(line) >= MAX_CHARS:
        print(f"FAIL: line is {len(line)} chars, must be under {MAX_CHARS}")
        return 1
    if line.count(".") != 1 or not line.endswith("."):
        print("FAIL: line must be exactly one sentence (one terminating period)")
        return 1

    print(f"OK: 1 line, {len(line)} chars (limit {MAX_CHARS})")
    print(f"OK: {line}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""Fresh-start advice line — make.fun entry.

Writes one sentence of advice for someone starting over to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
The gate wants 1 to 120 UTF-8 characters, a single line, not blank.
"""

import os
import sys

ADVICE = "Move the plant first, then the bed, and let the empty room decide which habits your new life actually keeps."


def check(line: str) -> str | None:
    """Return an error message when the line breaks the gate, else None."""
    if "\n" in line or "\r" in line:
        return "line must be a single line"
    if not line.strip():
        return "line must not be only whitespace"
    size = len(line.encode("utf-8"))
    if not 1 <= len(line) <= 120:
        return f"line is {len(line)} chars, must be 1-120"
    if size > 120:
        return f"line is {size} bytes, must be at most 120"
    return None


def main() -> int:
    problem = check(ADVICE)
    if problem is not None:
        print(f"error: {problem}", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        target = os.path.join(out_dir, "entry.txt")
        with open(target, "w", encoding="utf-8") as handle:
            handle.write(ADVICE)
    except OSError as exc:
        print(f"error: cannot write entry.txt in {out_dir}: {exc}", file=sys.stderr)
        return 1

    with open(target, "r", encoding="utf-8") as handle:
        saved = handle.read()
    if saved != ADVICE:
        print("error: entry.txt does not hold the intended line", file=sys.stderr)
        return 1

    print(f"wrote {len(ADVICE)} chars to {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

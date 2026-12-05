#!/usr/bin/env python3
"""One Line on Next Week: Bitcoin and AI Agents — make.fun entry.

Assembles a single bold, funny prediction about Bitcoin and AI agents
for the week ahead, checks it against the competition gate
(1-280 UTF-8 characters, one sentence), and writes it to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
"""

import os
import sys

# The prediction, built from its two halves so each half can be
# checked on its own: the market move, then the punchline.
SETUP = "Next week Bitcoin tops $120,000 while AI agents trade it around the clock, file the taxes, and form a union"
PUNCHLINE = "leaving humans to argue over whether the chart or the chatbot is in charge."

MAX_CHARS = 280


def build_line() -> str:
    """Join the setup and the punchline into a single sentence."""
    line = f"{SETUP} - {PUNCHLINE}"
    if not (1 <= len(line) <= MAX_CHARS):
        raise ValueError(f"line is {len(line)} chars, gate allows 1-{MAX_CHARS}")
    if line.count(".") != 1 or not line.endswith("."):
        raise ValueError("line must be exactly one sentence")
    return line


def write_entry(line: str, out_dir: str) -> str:
    """Write the line to entry.txt and return the path written."""
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    os.chmod(path, 0o644)
    return path


def main() -> int:
    try:
        line = build_line()
    except ValueError as exc:
        print(f"invalid entry: {exc}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = write_entry(line, out_dir)
    print(f"wrote {len(line)} chars to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

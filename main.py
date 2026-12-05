#!/usr/bin/env python3
"""One Line on Next Week: Bitcoin and AI Agents — make.fun entry.

Writes a single bold, funny sentence predicting what Bitcoin and
AI agents do next week to /output/entry.txt.
"""

import os

LINE = ("Next week Bitcoin tops $120,000 while AI agents trade it "
        "around the clock, file the taxes, and form a union - leaving "
        "humans to argue over whether the chart or the chatbot is "
        "in charge.")


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()

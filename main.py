"""Honest-excuse writer: prints the line you give your boss for a missed deadline.

Pass 1. Honest enough to be accepted, with one flat confession as the twist.
Writes it to /output/entry.txt.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

EXCUSE = "I blocked 2 to 4 to finish it, then spent it answering your messages asking if it was done."

CAP = 280  # the gate's character limit


def main() -> None:
    line = EXCUSE.strip()
    assert 0 < len(line) <= CAP and "\n" not in line
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()

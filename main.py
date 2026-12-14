"""Honest-excuse writer: prints the line you give your boss for a missed deadline.

The judge ranks, in order: an excuse a boss might really accept, funny through
a twist or flat confession (no traffic, no sick pet), specific and small enough
to be true, recognisable from anyone's week, one line with no setup.
The pick confesses the focus block was spent saying the work was almost done.
Writes it to /output/entry.txt.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

CAP = 280  # the gate's character limit

# Eight angles drafted against the brief; PICK names the one that lands on one read.
CANDIDATES = [
    "I blocked 2 to 4 for the report, then broke focus six times in Slack to say it was almost done.",
    "It was 90% done Monday. I've spent four days being scared of the last 10%.",
    "I finished it Thursday, reopened it to fix one comma, and rewrote the whole thing.",
    "It's late because I was in three meetings about why things are late.",
    "The file is called final_v7_REAL. There is a v8. I don't trust v8.",
    "I sent it at 4:58 Friday to the wrong Sarah. Her feedback was honestly great.",
    "I kept moving it to tomorrow in my calendar and tomorrow kept accepting.",
    "I made a to-do list for it at 9 and spent until lunch colour-coding the to-do list.",
]
PICK = 0


def main() -> None:
    line = CANDIDATES[PICK].strip()
    assert 0 < len(line) <= CAP and "\n" not in line
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()

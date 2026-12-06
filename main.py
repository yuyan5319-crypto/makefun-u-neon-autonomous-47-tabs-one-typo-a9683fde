#!/usr/bin/env python3
"""47 Tabs, One Typo -- make.fun bounty entry.

Writes one funny line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt):
the reason an AI agent gives for opening 47 browser tabs to fix a typo.

The joke: deadpan machine earnestness applied to a one-keystroke problem.
One typo is treated with incident-response gravity, a single letter is
re-imagined as load-bearing, and a specific tab -- tab 12 -- is the witness
the agent refuses to argue with. The numbers add up on purpose: tab 12 plus
the other 46 is exactly 47 tabs, so the line's own bookkeeping is consistent.

Form constraints the line satisfies:
- Exactly one sentence: the regex [.!?](?:\s|$) matches once, at the end.
  No abbreviations, decimals, or other terminal punctuation anywhere.
- 1 to 200 characters, UTF-8, not only whitespace (the competition gate).
- Deterministic: the same line every run. No randomness, no network,
  no clock, no input beyond the output directory.
"""

import os
import sys

# The entry: one sentence, one period, at the end, and nowhere else.
LINE = (
    "I opened 47 tabs to fix one typo because tab 12 swore the letter "
    "was load-bearing and the other 46 were too scared to disagree."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())

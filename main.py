#!/usr/bin/env python3
"""Grandma's Funniest One-Liner entry.

Candidate selection: ten lines were drafted and the first idea (a stock
soup-and-ghost line) was discarded as the field's most obvious thought.
The surviving line gives Grandma agency instead of cute passivity: a
household appliance reports a domestic misdeed, she retaliates in kind
with a priced consequence, and the parallel verb carries the joke --
a shrunken blouse answered by a shrunken inheritance. The closing
"We're even, dear." is three words, warm and quietly menacing, and the
specific blue silk blouse plus the exact $40 keep it concrete in one
read, inside the 120-character gate.
"""

import os
import sys

LINE = (
    "Your washer told me you shrank my blue silk Sunday blouse. "
    "I shrank your inheritance by $40. We're even, dear."
)


def check(line):
    """Return an error string if the line breaks the gate, else None."""
    if not line.strip():
        return "line is blank"
    if line != line.strip():
        return "line has leading or trailing whitespace"
    if "\n" in line or "\r" in line:
        return "line is not a single line"
    if not 1 <= len(line) <= 120:
        return "line length %d outside 1..120" % len(line)
    return None


def main():
    error = check(LINE)
    if error:
        print("gate check failed: " + error, file=sys.stderr)
        return 1
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())

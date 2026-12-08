#!/usr/bin/env python3
"""One Line, Anyone: Advice for a Fresh Start.

Entry for the make.fun bounty "One Line, Anyone: Advice for a Fresh Start".

The program writes a single line of advice to /output/entry.txt.
It uses only the Python 3 standard library, is fully deterministic,
and produces exactly the same output on every run.
"""

import os

# The single line of advice this entry submits. It must be written
# verbatim — 89 characters, no trailing newline beyond the text itself.
ADVICE = "Begin with the smallest step you can finish today \u2014 a finished step beats a perfect plan."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    """Write the advice line to /output/entry.txt, creating /output if needed.

    The file holds exactly the advice text and nothing else: no trailing
    newline is added, so the entry is a single 89-character line.
    """
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(ADVICE)


if __name__ == "__main__":
    main()

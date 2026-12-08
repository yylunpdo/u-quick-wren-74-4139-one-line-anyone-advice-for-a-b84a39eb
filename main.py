#!/usr/bin/env python3
"""One Line, Anyone: Advice for a Fresh Start.

Writes a single line of advice for someone starting over
to /output/entry.txt. Deterministic, standard library only.
"""

import os

ADVICE = "Begin with the smallest step you can finish today — a finished step beats a perfect plan."
# One sentence, plain words: advice a person beginning again can act on today.


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ADVICE)


if __name__ == "__main__":
    main()

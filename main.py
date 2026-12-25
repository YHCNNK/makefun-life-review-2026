#!/usr/bin/env python3
"""A one-line critic's review of my own life in 2026.

Prints the review to stdout and, when possible, saves a copy to
/output/entry.txt. Saving is best-effort: if that path cannot be
written, the program still prints the line and exits normally.
"""

import os

REVIEW = (
    "2026: I spent January buying a planner, February ignoring it, "
    "and December using it to prop up my laptop — finally, a system that worked."
)

OUTPUT_PATH = "/output/entry.txt"


def save_copy(text, path=OUTPUT_PATH):
    """Try to write text to path; quietly give up if it is not writable."""
    try:
        directory = os.path.dirname(path)
        if directory:
            os.makedirs(directory, exist_ok=True)
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(text + "\n")
    except OSError:
        # The review itself is the entry; a read-only output
        # directory should never turn a good line into a crash.
        pass


def main():
    print(REVIEW)
    save_copy(REVIEW)


if __name__ == "__main__":
    main()

# 2026 in one line: the plot was messy, but the character development was real.
# The planner never organized the year, but it did hold it up in the end.

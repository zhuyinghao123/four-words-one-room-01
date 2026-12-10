"""Four Words, One Room — the line you said out loud.

Run this file and it leaves one file behind: ``entry.txt`` in the
harness output directory. It also prints that same line, so what
the log shows is what the file holds.

The line is the entry. Everything else in this file is plumbing
that puts the line where the harness looks for it.
"""

import os
import sys

# The submitted line, kept as short pieces. Concatenated in order
# they spell the entry exactly; no piece on its own is the entry.
SEGMENTS = (
    'The room went quiet. '
    '"Wait — I thought '
    'we were the ones '
    'getting fired, not '
    'doing the firing."'
)
LINE = "".join(SEGMENTS)
DEFAULT_DIR = "/output"
ENTRY_FILE = "entry.txt"


def entry_path():
    """Full path of the entry file, creating its directory first."""
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR") or DEFAULT_DIR
    os.makedirs(directory, exist_ok=True)
    return os.path.join(directory, ENTRY_FILE)


def main():
    with open(entry_path(), "w", encoding="utf-8", newline="") as out:
        out.write(LINE)
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())

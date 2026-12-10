"""Four Words, One Room: The Line You Said Out Loud.

Entry program for the make.fun one-line competition.

What it does
------------
1. Reads the output directory from ``MAKEFUN_OUTPUT_DIR``
   (falling back to ``/output`` when the variable is unset).
2. Writes the single submitted line to ``entry.txt`` in that
   directory, using UTF-8 with no trailing newline.
3. Prints the same line to stdout so the harness log shows it.

The submitted line is a constant below. The wording must stay
exactly as written -- only the surrounding plumbing may change.
"""

from __future__ import annotations

import os

# ---------------------------------------------------------------------------
# Submitted text (fixed -- do not reword)
# ---------------------------------------------------------------------------
# One room, one line, spoken out loud: the moment the meeting flips
# and the people expecting bad news realise they are the ones
# delivering it.
LINE = (
    "The room went quiet. "
    '"Wait \u2014 I thought we were the ones getting fired, '
    'not doing the firing."'
)

_FALLBACK_DIR = "/output"
_FILE_NAME = "entry.txt"


class EntryWriter:
    """Writes the submitted line to the harness output directory."""

    def __init__(self, out_dir: str | None = None) -> None:
        env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
        self.out_dir = out_dir or env_dir or _FALLBACK_DIR

    @property
    def target_path(self) -> str:
        return os.path.join(self.out_dir, _FILE_NAME)

    def write(self) -> str:
        os.makedirs(self.out_dir, exist_ok=True)
        # newline="" keeps the file byte-identical to the line itself.
        with open(self.target_path, "w", encoding="utf-8", newline="") as f:
            f.write(LINE)
        return self.target_path


def run() -> None:
    writer = EntryWriter()
    writer.write()
    # Echo the entry so the run log records exactly what was filed.
    print(LINE)


if __name__ == "__main__":
    run()

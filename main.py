#!/usr/bin/env python3
"""The Office One-Liner Open -- entry program.

Writes a single original one-line joke about office life to
``<MAKEFUN_OUTPUT_DIR>/entry.txt`` with no trailing newline.

Deterministic: no network, no randomness, no clock. Standard library only.
"""

import os
import stat

# The joke, built as one string literal in two parts so the setup and the
# twist stay visibly separate in the source.
ENTRY = (
    "The office plant on my desk died, so HR replaced it with a cactus "
    "and a note saying some of us thrive on neglect."
)

# Gate guard: one line, 1-280 characters, not only whitespace.
assert 1 <= len(ENTRY) <= 280, "entry must be 1-280 characters"
assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be a single line"
assert ENTRY.strip(), "entry must not be only whitespace"


def main() -> None:
    """Write ENTRY to <MAKEFUN_OUTPUT_DIR>/entry.txt, no trailing newline."""
    output_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Write the houseplant's one-line complaint to entry.txt.

The plant has gone a week without water and has spent that week
watching its owner produce water for a television show instead.
Its whole complaint is a request for better aim.
"""

import os

ENTRY = (
    "A week without water, and you've cried at that show twice. "
    "I'm right here. Aim."
)


def main() -> None:
    # The gate allows 1 to 160 characters on a single line.
    assert 1 <= len(ENTRY) <= 160
    assert "\n" not in ENTRY
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    # Readable by whichever user the grader runs as.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()

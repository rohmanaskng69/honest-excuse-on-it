#!/usr/bin/env python3
"""The honest excuse, for the make.fun bounty of the same name.

Repository: ~/makefun_multi/accounts/acct_01/work/u-jackxyz72-the-honest-excuse-edcdb268/github-repo

The mechanism: status replies replace the work itself. All week the
speaker performs progress with two words, 'on it', and performs it so
well that by Friday the performance has a new audience member: the
speaker, waiting for an update from himself. The confession is the
excuse, the twist is who got fooled, and the punch word is 'update'.
"""

import os

LINE = (
    "I spent the week replying 'on it' so convincingly that by Friday "
    "even I was waiting for my update."
)


def main() -> None:
    # Sealed gate: UTF-8 text, 1-280 characters, one line.
    assert 1 <= len(LINE) <= 280
    assert "\n" not in LINE
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()

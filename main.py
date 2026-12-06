#!/usr/bin/env python3
"""One Line, No Mercy: Roast Your Codebase.

Writes a single-line roast of a messy codebase to /output/entry.txt.

The roast: a TODO comment above load_config that has outlived every
engineer who promised to fix it — a named artifact, two counted details
(6 years, 4 rewrites), and a closing turn (it outlived its would-be
fixers). One sentence, one period, inside the 1-180 character gate.
"""

import os
import stat
import sys

ENTRY = "The TODO above load_config is 6 years old, survived 4 rewrites, and outlived the three engineers who swore they would fix it next sprint."

# Sealed scorer gate for this bounty: 1 to 180 characters.
GATE_MAX = 180


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    if not ENTRY.strip():
        print("entry is empty", file=sys.stderr)
        return 1
    if len(ENTRY) > GATE_MAX:
        print("entry exceeds %d characters" % GATE_MAX, file=sys.stderr)
        return 1
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

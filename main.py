#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Cron Job Confessions: one deterministic <=140-character excuse.

Writes exactly one line to /output/entry.txt (falling back to
out/entry.txt when /output is not writable, e.g. local runs).
Zero dependencies; Python 3 stdlib only.
"""

import os
import sys

# A 30-day month has 43,200 minutes, so firing every minute instead of
# once a month is 43,199 bonus runs -- and, technically, zero late ones.
LINE = (
    "I read monthly as minutely (* * * * *): 43,199 bonus runs later, "
    "technically I never missed a deadline."
)


def main() -> int:
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} chars, cap is 140"
    assert "\n" not in LINE and LINE.strip(), "line must be one non-blank line"

    # Primary: /output/entry.txt for the grader. A local out/ copy is
    # written too so the exact bytes can be inspected after a local run.
    written = []
    for path in ("/output/entry.txt", os.path.join("out", "entry.txt")):
        try:
            os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(LINE)
            written.append(path)
        except OSError:
            continue

    if not written:
        print("could not write entry.txt anywhere", file=sys.stderr)
        return 1

    print(LINE)
    print(f"({len(LINE)} characters, written to {', '.join(written)})", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

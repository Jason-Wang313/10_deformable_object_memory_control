#!/usr/bin/env python3
"""Legacy manuscript writer for the pre-full-scale Paper 10 draft.

The final manuscript is maintained directly in paper/main.tex and is backed by
experiments/full_scale_memory_control.py plus experiments/results/full_scale/.
This wrapper is intentionally non-destructive so old reproduction commands
cannot overwrite the 25-page final manuscript or final audit docs.
"""

from __future__ import annotations

import sys


def main() -> int:
    print(
        "write_paper.py is disabled for the final full-scale pass.\n"
        "Use experiments/full_scale_memory_control.py, then build paper/main.tex.",
        file=sys.stderr,
    )
    return 2


if __name__ == "__main__":
    raise SystemExit(main())

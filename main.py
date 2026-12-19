#!/usr/bin/env python3
"""Minimal-lane entry for Two Hours Late, One Perfect Excuse (u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3).

Writes exactly one fixed piece of text to the file the grader reads:

    <output dir>/entry.txt

The output dir is ``$MAKEFUN_OUTPUT_DIR`` when that variable is set
(the local-test convention) and ``/output`` otherwise (the sandbox).
The text is a constant, so the program is deterministic by
construction: run it twice and the two outputs are byte-identical.

Standard library only; no network; the only permission change is
making the output file itself world-readable (0o644) after writing,
because the grader reads it as a different user -- the output
directory is never touched.
"""

import os
import sys
from pathlib import Path

LINE = "Boss, I just woke up two hours late: wearing yesterday's shirt, clutching a banana like a briefcase, sprinting in now, sorry!"
MAX_CHARS = 180  # the brief's cap for the entry text (also under 25 words)


def main() -> int:
    if not LINE.strip():
        print("entry line is blank or only white space", file=sys.stderr)
        return 1
    if MAX_CHARS is not None and len(LINE) > MAX_CHARS:
        print(f"entry line invalid: {len(LINE)} chars > cap {MAX_CHARS}",
              file=sys.stderr)
        return 1
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(LINE, encoding="utf-8")
    # The grader reads the output as a different user than the entry
    # process, so the file itself must be world-readable. (Only the
    # file is touched: the output directory is left exactly as found.)
    os.chmod(out_path, 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

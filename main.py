#!/usr/bin/env python3
"""Entry for "Two Hours Late, One Perfect Excuse".

Competition slug:
u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3

This small program produces the one-line excuse that the grader
expects. It stores that line in a file named ``entry.txt`` inside
the output directory. When the environment variable
``MAKEFUN_OUTPUT_DIR`` is set, that directory is used; otherwise
the program falls back to ``/output``, which is where the sandbox
collects results.

The excuse never changes between runs, so the output is fully
deterministic. Running the program twice produces two files with
exactly the same bytes. Only the Python standard library is used,
and the program never touches the network.

After writing, the file itself is made world-readable with mode
0o644, because the grader may read it as a different user. The
output directory's own permissions are left exactly as found.
"""

import os
import sys
from pathlib import Path

# The single line submitted for this competition. It must stay
# byte-for-byte identical to the chosen wording.
LINE = "Boss, I just woke up two hours late: wearing yesterday's shirt, clutching a banana like a briefcase, sprinting in now, sorry!"

# The brief caps the entry at 180 characters; the line above is
# comfortably inside that limit, and validate_line() enforces it.
MAX_CHARS = 180

# Name of the file the grader reads from the output directory.
OUTPUT_FILENAME = "entry.txt"

# Fallback output location used inside the grading sandbox.
DEFAULT_OUTPUT_DIR = "/output"


def validate_line(text: str) -> str | None:
    """Return an error message if ``text`` is unacceptable.

    A valid entry must contain visible characters and must not
    exceed the character cap stated in the brief. Returning
    ``None`` means the text passed both checks.
    """
    if not text.strip():
        return "entry line is blank or only white space"
    if len(text) > MAX_CHARS:
        return f"entry line invalid: {len(text)} chars > cap {MAX_CHARS}"
    return None


def resolve_output_dir() -> Path:
    """Work out which directory should receive ``entry.txt``.

    Local test runs point ``MAKEFUN_OUTPUT_DIR`` at a scratch
    directory, while the sandbox leaves it unset and expects the
    file under ``/output``.
    """
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured)
    return Path(DEFAULT_OUTPUT_DIR)


def write_entry(output_dir: Path, text: str) -> Path:
    """Write ``text`` into ``output_dir`` and return the file path.

    The directory is created when it does not already exist.
    The file is then chmodded to 0o644 so that a grader running
    as another user can still read it. No other permissions are
    changed anywhere.
    """
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / OUTPUT_FILENAME
    output_path.write_text(text, encoding="utf-8")
    os.chmod(output_path, 0o644)
    return output_path


def main() -> int:
    """Validate the line, write it out, and report success."""
    problem = validate_line(LINE)
    if problem is not None:
        print(problem, file=sys.stderr)
        return 1
    write_entry(resolve_output_dir(), LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

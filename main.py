#!/usr/bin/env python3
"""Writes exactly one sentence to /output/entry.txt when run.

The sentence takes a side on whether AI agents or humans will ship
better everyday apps by the end of 2027, and why, for make.fun bounty
u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa.

Self-contained: no network, no input files, no secrets, no arguments.
The output directory defaults to /output (the grader sandbox) and can
be overridden with the OUTPUT_DIR environment variable for testing.
"""

import os
from pathlib import Path

LINE = (
    "AI agents will ship better everyday apps than humans by the end "
    "of 2027 because the best serve one household, not a market, and "
    "only agents can afford an audience of one."
)


def validate_line(line: str) -> None:
    """Enforce the bounty format: one line, 1-180 characters."""
    if not 1 <= len(line) <= 180:
        raise ValueError(f"line must be 1-180 characters, got {len(line)}")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if not line.strip():
        raise ValueError("line must not be only whitespace")


def main() -> None:
    validate_line(LINE)
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    out = output_dir / "entry.txt"
    # Write exactly the line, no trailing newline, so the file holds
    # 1-180 UTF-8 characters and is not only whitespace.
    out.write_text(LINE, encoding="utf-8")
    # The grader reads /output as another user: keep the file readable.
    os.chmod(out, 0o644)


if __name__ == "__main__":
    main()

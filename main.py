#!/usr/bin/env python3
"""Write the entry for The Office One-Liner."""

import os
import sys
from pathlib import Path

ENTRY = (
    "Our office chairs reveal the real hierarchy: senior staff glide, "
    "while the rest of us slowly sink and keep nodding through serious "
    "conversations."
)
MIN_CHARS = 1
MAX_CHARS = 280


def validate(text: str) -> None:
    """Enforce the competition's length and one-line gates."""
    if text != text.strip():
        raise ValueError("entry must not have surrounding whitespace")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"entry is {len(text)} characters; gate is {MIN_CHARS}-{MAX_CHARS}"
        )
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")


def output_path() -> Path:
    """Prefer the configured output directory, then /output, then local."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured) / "entry.txt"
    default = Path("/output")
    if default.is_dir():
        return default / "entry.txt"
    return Path(__file__).resolve().parent / "entry.txt"


def write_verified(path: Path, payload: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(payload, encoding="utf-8", newline="\n")
    if path.read_text(encoding="utf-8") != payload:
        raise OSError(f"read-back verification failed for {path}")


def main() -> int:
    validate(ENTRY)
    payload = ENTRY + "\n"
    target = output_path()
    write_verified(target, payload)
    beside = Path(__file__).resolve().parent / "entry.txt"
    if beside.resolve() != target.resolve():
        write_verified(beside, payload)
    sys.stdout.write(payload)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

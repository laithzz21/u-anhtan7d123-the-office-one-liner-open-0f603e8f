#!/usr/bin/env python3
"""Write the office one-liner to the configured output folder."""
import os
import sys
from pathlib import Path

OFFICE_LINE = (
    "Our office chairs reveal the real hierarchy: senior staff glide, "
    "while the rest of us slowly sink and keep nodding through serious conversations."
)
CHAR_CAP = 280

def check_line(text):
    if not text.strip():
        raise ValueError("entry must not be blank")
    if text != text.strip():
        raise ValueError("entry must not have surrounding whitespace")
    if len(text) > CHAR_CAP:
        raise ValueError(f"entry has {len(text)} chars; cap is {CHAR_CAP}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must stay on one line")

def pick_destination():
    # A configured output folder wins, since the repo may be read-only.
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured) / "entry.txt"
    fallback_dir = Path("/output")
    if fallback_dir.is_dir():
        return fallback_dir / "entry.txt"
    return Path(__file__).resolve().parent / "entry.txt"

def main():
    check_line(OFFICE_LINE)
    payload = OFFICE_LINE + "\n"
    target = pick_destination()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(payload, encoding="utf-8")
    if target.read_text(encoding="utf-8") != payload:
        raise RuntimeError("read-back did not match payload")
    sys.stdout.write(payload)
    return 0

if __name__ == "__main__":
    raise SystemExit(main())

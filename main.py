"""Emit the laptop's last words as the competition entry."""

import os
from pathlib import Path

LAST_WORDS = (
    "1% left. Final words: the charger is under the couch, "
    "where you left it in March."
)


def entry_path() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    base = Path(configured) if configured else Path("/output")
    return base / "entry.txt"


def validate(line: str) -> None:
    """Guard the competition gate: one English line, 1-120 characters."""
    if not 1 <= len(line) <= 120:
        raise ValueError(f"entry must be 1-120 chars, got {len(line)}")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not line.isascii():
        raise ValueError("entry must be plain English (ASCII)")


def main() -> None:
    validate(LAST_WORDS)
    destination = entry_path()
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(LAST_WORDS, encoding="utf-8")
    print(f"Wrote {len(LAST_WORDS)} characters to {destination}")


if __name__ == "__main__":
    main()

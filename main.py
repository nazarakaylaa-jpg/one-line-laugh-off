"""The One-Line Laugh-Off — make.fun entry.

Writes a single original one-liner to /output/entry.txt.
Gate: UTF-8 text, 1-200 characters, not only whitespace.
"""

import os
from pathlib import Path

LINE = "I taught my parrot to say 'we need to talk' \u2014 my wife hasn't come home since."

MIN_CHARS = 1
MAX_CHARS = 200
DEFAULT_OUTPUT = "/output/entry.txt"


def validate_entry(text: str) -> str:
    """Strip and gate-check one entry; returns the cleaned single line."""
    cleaned = text.strip()
    assert 1 <= len(cleaned) <= MAX_CHARS, f"entry is {len(cleaned)} chars, gate is 1-200"
    assert cleaned.strip(), "entry must not be only whitespace"
    assert "\n" not in cleaned, "entry must be a single line"
    return cleaned


def main() -> None:
    out = Path(os.environ.get("ENTRY_OUTPUT", DEFAULT_OUTPUT))
    out.parent.mkdir(parents=True, exist_ok=True)
    text = validate_entry(LINE)
    out.write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

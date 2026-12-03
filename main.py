"""The One-Line Laugh-Off — make.fun entry.

Writes a single original one-liner to /output/entry.txt.
Gate: UTF-8 text, 1-200 characters, not only whitespace.
"""

import os
from pathlib import Path

LINE = "I taught my parrot to say 'we need to talk' \u2014 my wife hasn't come home since."


def main() -> None:
    out = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    text = LINE.strip()
    assert 1 <= len(text) <= 200, f"entry is {len(text)} chars, gate is 1-200"
    assert text.strip(), "entry must not be only whitespace"
    out.write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

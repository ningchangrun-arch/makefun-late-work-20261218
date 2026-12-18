#!/usr/bin/env python3
"""One-line excuse for being late to work.

The joke works by stacking three small, concrete domestic disasters
into a single breathless sentence: a toddler, a dog, and a soup ladle
each make the previous problem slightly worse. Nothing here is grand
or unbelievable on its own, which is exactly why the pile-up feels
like a real morning rather than a rehearsed story.
"""

import os
import sys
from pathlib import Path

# The entry itself. It must stay on one line and within the limit.
LINE = (
    "My toddler hid my car keys in the dog's water bowl, then the dog "
    "sat on my only clean shirt while I fished them out with a soup ladle."
)

MAX_CHARS = 160
DEFAULT_OUTPUT = "/output/entry.txt"


def validate(line: str) -> None:
    """Raise ValueError unless the line obeys the competition rules.

    Three checks, in order: the line must say something, it must not
    smuggle in a second line, and it must fit the character budget.
    """
    if not line.strip():
        raise ValueError("entry line is empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, limit is {MAX_CHARS}")


def output_path() -> Path:
    """Return where to write, honouring the ENTRY_OUTPUT override."""
    return Path(os.environ.get("ENTRY_OUTPUT", DEFAULT_OUTPUT))


def main() -> int:
    validate(LINE)
    destination = output_path()
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    print(f"({len(LINE)} characters, limit {MAX_CHARS})")
    return 0


if __name__ == "__main__":
    sys.exit(main())

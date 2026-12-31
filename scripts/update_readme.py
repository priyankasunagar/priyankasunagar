#!/usr/bin/env python3
"""Update the README's explicitly marked maintenance date without changing other text."""
from datetime import date
from pathlib import Path
import re
import sys

README = Path(__file__).resolve().parents[1] / "README.md"
START = "<!-- LAST_UPDATED_START -->"
END = "<!-- LAST_UPDATED_END -->"
PATTERN = re.compile(re.escape(START) + r"\s*Last updated: \d{4}-\d{2}-\d{2}\s*" + re.escape(END))


def main() -> int:
    try:
        original = README.read_text(encoding="utf-8")
        if original.count(START) != 1 or original.count(END) != 1 or not PATTERN.search(original):
            raise ValueError("README update markers are missing, duplicated, or malformed")
        replacement = f"{START}\nLast updated: {date.today().isoformat()}\n{END}"
        updated = PATTERN.sub(replacement, original, count=1)
        if updated != original:
            README.write_text(updated, encoding="utf-8", newline="\n")
            print(f"README updated: {date.today().isoformat()}")
        else:
            print("README date is already current; no changes made.")
        return 0
    except (OSError, ValueError) as exc:
        print(f"README update failed: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())

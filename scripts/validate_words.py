#!/usr/bin/env python3
"""Validate words.json — run by CI on every PR, and locally before contributing."""

import json
import string
import sys
from pathlib import Path

WORDS_FILE = Path(__file__).resolve().parent.parent / "words.json"
MAX_LENGTH = 32
ALLOWED_CHARS = set(string.ascii_letters + string.digits + " '-")


def validate() -> list[str]:
    errors = []
    try:
        words = json.loads(WORDS_FILE.read_text(encoding="utf-8"))
    except json.JSONDecodeError as err:
        return [f"words.json is not valid JSON: {err}"]

    if not isinstance(words, list) or not words:
        return ["words.json must be a non-empty JSON array of strings"]

    seen = {}
    for i, word in enumerate(words):
        where = f"entry {i + 1} ({word!r})"
        if not isinstance(word, str):
            errors.append(f"{where}: not a string")
            continue
        if word != word.strip():
            errors.append(f"{where}: has leading/trailing whitespace")
        if word.endswith(("...", "…", ".")):
            errors.append(f"{where}: drop the trailing dots — the spinner adds its own animation")
        if len(word) > MAX_LENGTH:
            errors.append(f"{where}: longer than {MAX_LENGTH} characters")
        if not word or not word[0].isupper():
            errors.append(f"{where}: must start with a capital letter")
        bad_chars = set(word) - ALLOWED_CHARS
        if bad_chars:
            errors.append(
                f"{where}: plain text only — disallowed characters: {sorted(bad_chars)}"
            )
        key = word.lower()
        if key in seen:
            errors.append(f"{where}: duplicate of entry {seen[key] + 1}")
        else:
            seen[key] = i

    return errors


def main() -> int:
    errors = validate()
    if errors:
        print(f"words.json: {len(errors)} problem(s) found:\n")
        for err in errors:
            print(f"  - {err}")
        return 1
    words = json.loads(WORDS_FILE.read_text(encoding="utf-8"))
    print(f"words.json OK — {len(words)} words, no duplicates. Don't panic!")
    return 0


if __name__ == "__main__":
    sys.exit(main())

"""Funniest One-Line Excuse: A 400-Line Config File to Print Hello World.

Writes one single line — the excuse an AI agent gives for the
overbuilt config file — to /output/entry.txt.
"""

import os

ENTRY = (
    "One line prints hello world; the other 399 are pre-emptive "
    "answers to 'can it also do dark mode, SSO, and export to PDF?'"
)


def validate(entry: str) -> None:
    # Gate: UTF-8 text of 1 to 300 characters, not only white space.
    assert 1 <= len(entry) <= 300, f"entry is {len(entry)} characters"
    assert entry.strip(), "entry must not be only white space"
    # Brief: a single line, unmistakably about the 400-line config
    # file and the one hello world it exists to print.
    assert "\n" not in entry, "entry must be a single line"
    assert "hello world" in entry.lower(), "must name hello world"
    assert "399" in entry, "must account for the other config lines"


def main() -> None:
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()

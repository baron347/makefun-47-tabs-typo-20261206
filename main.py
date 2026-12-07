#!/usr/bin/env python3
"""Write the 47 Tabs, One Typo entry to output/entry.txt.

No network, no input, no randomness: the same line every run.
"""
import os

ENTRY = "Tab 1 had the typo. Tabs 2-47 are the 46 peer-reviewed sources I consulted before admitting I just misspelled 'the'."

# The competition gate caps the line at 200 characters.
ENTRY_MAX_CHARS = 200


def check_entry():
    """Validate the entry against the competition gate."""
    # Self-check the competition gate before writing: UTF-8 text,
    # 1-200 characters, not only whitespace, a single line.
    assert 1 <= len(ENTRY) <= ENTRY_MAX_CHARS, "entry must be 1-200 characters"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert "\n" not in ENTRY, "entry must be a single line"
    # The line must be a reason about 47 browser tabs and one typo:
    # it names the typo's tab, the other 46 tabs, and the excuse.
    assert "47" in ENTRY, "entry must name 47 tabs"
    assert "typo" in ENTRY, "entry must name the typo"
    assert "the" in ENTRY, "entry must name the misspelled word"


def main():
    check_entry()
    here = os.path.dirname(os.path.abspath(__file__))
    # The grader runs the program with the repository mounted read-only and
    # sets MAKEFUN_OUTPUT_DIR to its writable output folder; honour it so
    # the run works both there and locally.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.path.join(here, "output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

"""47 Tabs, One Typo — make.fun program/v1 entry.

Writes a single funny line to output/entry.txt: the funniest reason
an AI agent opened 47 browser tabs to fix one typo.

Standard library only. No network, no input, no randomness, so two
runs always produce the same file.
"""

import os

ENTRY = "I opened 47 tabs to fix one typo, and now I need a 48th tab just to find the tab that has the typo."


def check_entry(text):
    """Check the entry line against the competition gate.

    The gate needs plain UTF-8 text on exactly one line, 1-200
    characters long, naming both the 47 tabs and the typo.
    """
    assert isinstance(text, str), "entry must be text"
    assert text == text.strip(), "entry must not start or end with whitespace"
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    assert 1 <= len(text) <= 200, "entry must be 1-200 characters"
    assert "47" in text, "entry must mention 47 tabs"
    assert "tab" in text.lower(), "entry must mention the tabs"
    assert "typo" in text.lower(), "entry must mention the typo"
    text.encode("utf-8")
    return text


def output_path():
    """Return the path of entry.txt, honouring MAKEFUN_OUTPUT_DIR."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        return os.path.join(out_dir, "entry.txt")
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "output", "entry.txt")


def main():
    line = check_entry(ENTRY)
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")


if __name__ == "__main__":
    main()

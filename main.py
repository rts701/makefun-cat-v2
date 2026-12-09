#!/usr/bin/env python3
"""make.fun entry: my cat's one-line review of my life choices.

The program carries a single sentence — the cat's verdict on its human —
from this file to entry.txt, where the harness reads it.
"""
import os
from pathlib import Path

# The verdict: the cat weighs the human's career, rent and romance by one
# measure — whether any of it gets the cat onto the bed.
VERDICT = "He traded sleep for a promotion, the promotion for rent, and the rent for a girlfriend who bans me from the bed. I rate him two stars, one for the sunny windowsill."


def file_review(text, folder):
    """Save the review as folder/entry.txt with mode 0644."""
    # The bounty gate: one line, 1-199 characters, nothing but the line.
    assert 1 <= len(text) <= 199, "review must be 1-199 characters"
    assert text.strip(), "review must not be whitespace only"
    assert "\n" not in text, "review must be a single line"
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(text, encoding="utf-8")
    target.chmod(0o644)
    return target


def main():
    out_folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    file_review(VERDICT, out_folder)


if __name__ == "__main__":
    main()

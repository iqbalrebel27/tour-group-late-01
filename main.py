#!/usr/bin/env python3
"""Write one one-line excuse for being late to entry.txt.

Scene: the narrator gets stuck behind a slow tour group on their own
street and is involuntarily educated about where they live. One concrete,
believable mishap, one deadpan turn in the final clause, no cliches
(no traffic, alarm, cat, GPS, or machine voice).
"""

import os
from pathlib import Path

LINE = (
    "Sorry I'm late, I got stuck behind a slow tour group on my own "
    "street and now I know three facts about it."
)


def main() -> None:
    text = LINE.strip()
    # Bounty gate: UTF-8 text, 1-140 characters, not only whitespace.
    assert 1 <= len(text) <= 140, f"line is {len(text)} characters"
    assert text.encode("utf-8").decode("utf-8") == text
    assert "\n" not in text and "\r" not in text, "must be a single line"
    assert text.count(".") == 1 and text.endswith("."), "one sentence"
    assert "!" not in text and "?" not in text

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

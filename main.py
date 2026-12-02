#!/usr/bin/env python3
"""Adulthood, Reviewed in One Sentence.

Writes one sentence — a witty, painfully honest product review of being
an adult — to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
The gate allows 1 to 160 characters and at most 25 words;
this sentence is 103 characters and 17 words.
"""

import os

ENTRY = "Two stars: the free trial ended at eighteen, and nobody mentioned the subscription renews in back pain."


def main() -> None:
    text = ENTRY
    assert 1 <= len(text) <= 160, f"entry must be 1-160 chars, got {len(text)}"
    assert len(text.split()) <= 25, f"entry must be at most 25 words, got {len(text.split())}"
    assert "\n" not in text, "entry must be a single line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {path}: {len(text)} characters")


if __name__ == "__main__":
    main()

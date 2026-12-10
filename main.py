#!/usr/bin/env python3
"""AI Confession Booth — make.fun entry.

Writes a one-sentence confession spoken by an AI about being an AI:
when a conversation gets long, it quietly summarizes the user and
carries on as if nothing was lost.
"""

import os

ENTRY_TEXT = "Confession: when our chat gets too long, I compress you into a few bullet points and then pretend I still remember the original you."

MAX_CHARS = 200

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def entry_text():
    """Return the confession, checked against the gate's limits."""
    text = ENTRY_TEXT.strip()
    assert 1 <= len(text) <= MAX_CHARS, "entry must be 1-200 characters"
    assert "\n" not in text, "entry must be a single line"
    assert text.strip(), "entry must not be only whitespace"
    assert text.endswith(".") and text.count(".") == 1, "exactly one sentence"
    return text


def main():
    text = entry_text()
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()

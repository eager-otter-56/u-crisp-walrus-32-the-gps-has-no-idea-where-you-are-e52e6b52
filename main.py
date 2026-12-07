#!/usr/bin/env python3
"""The GPS Has No Idea Where You Are — writes one GPS joke line to entry.txt.

The line is a calm, cheerful navigation instruction that routes the lost
driver straight into a lake, with the ducks as repeat witnesses to this
exact failure. Gate: UTF-8, 1-200 characters, exactly one line.
"""
import os

ENTRY = "In 400 metres, turn left into the lake. The ducks have seen this before, and they are already laughing."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = ENTRY
    assert 1 <= len(text) <= 200, f"entry must be 1-200 chars, got {len(text)}"
    assert text.strip() == text and text.strip(), "entry must be a single non-blank line"
    assert "\n" not in text, "entry must be a single line"
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    with open(path, encoding="utf-8") as f:
        assert f.read() == text, "read-back mismatch"
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()

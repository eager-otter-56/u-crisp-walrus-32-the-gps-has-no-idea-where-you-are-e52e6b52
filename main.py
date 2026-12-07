#!/usr/bin/env python3
"""Entry for make.fun micro: "The GPS Has No Idea Where You Are".

Writes a single GPS one-liner to $MAKEFUN_OUTPUT_DIR/entry.txt.
The entry text is fixed and approved; this program only emits it.
"""

import os
import stat

ENTRY_TEXT = (
    "In 400 metres, turn left into the lake. "
    "The ducks have seen this before, and they are already laughing."
)


def main() -> None:
    # Gate assertions: the competition gate requires UTF-8 text of
    # 1-200 characters, not only whitespace, on a single line.
    assert 1 <= len(ENTRY_TEXT) <= 200, "entry must be 1-200 characters"
    assert ENTRY_TEXT.strip(), "entry must not be only whitespace"
    assert "\n" not in ENTRY_TEXT and "\r" not in ENTRY_TEXT, (
        "entry must be a single line"
    )

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY_TEXT)
    os.chmod(out_path, 0o644)

    # Round-trip check: what landed on disk must be byte-exactly the
    # approved line, so a partial or mangled write fails loudly here
    # instead of reaching the gate as a different entry.
    with open(out_path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    assert written == ENTRY_TEXT, "entry.txt does not match the approved text"
    assert len(written) == 103, "entry must be exactly 103 characters"


if __name__ == "__main__":
    main()

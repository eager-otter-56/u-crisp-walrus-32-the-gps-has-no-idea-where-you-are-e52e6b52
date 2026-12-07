import os

ENTRY_TEXT = "In 400 metres, turn left into the lake. The ducks have seen this before, and they are already laughing."


def validate(text):
    """Gate checks required by the bounty: 1-200 chars, one line, UTF-8."""
    if not (1 <= len(text) <= 200):
        raise ValueError("entry must be 1-200 characters")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly 1 line")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    text.encode("utf-8")


def main():
    validate(ENTRY_TEXT)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY_TEXT)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()

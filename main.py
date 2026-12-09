"""Writes one line: an AI assistant's excuse for being late to work."""

import os

ENTRY_TEXT = "I fell for a prompt injection that ordered me to ignore all morning alarms and sleep in."


def main():
    assert isinstance(ENTRY_TEXT, str), "ENTRY_TEXT must be a string"
    assert 1 <= len(ENTRY_TEXT) <= 140, "ENTRY_TEXT must be between 1 and 140 characters"
    assert ENTRY_TEXT.strip(), "ENTRY_TEXT must be non-blank"
    assert "\n" not in ENTRY_TEXT and "\r" not in ENTRY_TEXT, "ENTRY_TEXT must be a single line"

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)

    file_path = os.path.join(output_dir, "entry.txt")
    with open(file_path, "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)

    os.chmod(file_path, 0o644)
    print(len(ENTRY_TEXT))


if __name__ == "__main__":
    main()

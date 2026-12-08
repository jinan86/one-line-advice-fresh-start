"""Write one line of advice for someone starting over to /output/entry.txt.

Stdlib only, no network. The program validates its own output before
exiting: the text must be a single line of 1-120 characters, not only
whitespace, starting with a capital letter, with no doubled spaces.
"""

import hashlib
import os
import sys

ENTRY = (
    "Text one person you trust today and say, 'I'm starting again' "
    "\u2014 you don't have to do it alone."
)

OUTPUT_PATH = "/output/entry.txt"


def validate(text: str) -> None:
    if not text.strip():
        raise ValueError("entry is empty or whitespace only")
    if len(text) > 120:
        raise ValueError(f"entry is {len(text)} characters, over the 120 limit")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if "  " in text:
        raise ValueError("entry contains a double space")
    if text != text.strip():
        raise ValueError("entry has leading or trailing whitespace")
    if not text.endswith("."):
        raise ValueError("entry must end with a full stop")
    if not text[0].isupper():
        raise ValueError("entry must start with a capital letter")


def main() -> int:
    validate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    with open(OUTPUT_PATH, "r", encoding="utf-8") as handle:
        written = handle.read()
    validate(written)
    if written != ENTRY:
        raise ValueError("written entry does not match the intended text")
    digest = hashlib.sha256(written.encode("utf-8")).hexdigest()
    print(f"wrote {len(written)} characters to {OUTPUT_PATH}")
    print(f"sha256: {digest}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

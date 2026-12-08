"""One line of advice for someone starting over.

Writes the line to /output/entry.txt: UTF-8, a single line, 1-120
characters. Standard library only; no network, no input, no arguments.
"""

from hashlib import sha256
from pathlib import Path

ADVICE = "Text one person you trust today and say, 'I'm starting again' \u2014 you don't have to do it alone."
DESTINATION = Path("/output/entry.txt")
LIMIT = 120


def problems(text):
    found = []
    if not text.strip():
        found.append("blank")
    if len(text) > LIMIT:
        found.append("too long")
    if text != text.strip():
        found.append("outer whitespace")
    if any(ch in text for ch in "\r\n"):
        found.append("more than one line")
    if "  " in text or "\t" in text:
        found.append("doubled or tab spacing")
    if not text[0].isupper():
        found.append("must open with a capital")
    if not text.endswith("."):
        found.append("must close with a full stop")
    if len(text.split()) < 5:
        found.append("too few words")
    if text.count(".") != 1:
        found.append("must be exactly one sentence")
    return found


def run():
    bad = problems(ADVICE)
    if bad:
        raise SystemExit("entry rejected: " + "; ".join(bad))
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    DESTINATION.write_text(ADVICE, encoding="utf-8")
    back = DESTINATION.read_text(encoding="utf-8")
    if back != ADVICE:
        raise SystemExit("entry on disk differs from the intended line")
    print("wrote", len(back), "characters to", DESTINATION)
    print("sha256:", sha256(back.encode("utf-8")).hexdigest())


if __name__ == "__main__":
    run()

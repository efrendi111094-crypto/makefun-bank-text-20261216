"""2 A.M. Bank Text: one line from the account itself.

The joke is built from the parts a real bank alert carries -- a time
stamp, an approved amount, a named merchant and a remaining balance --
so the account's deadpan verdict at the end lands against that
official frame. Deterministic, standard library only.
"""

import os
import sys

MAX_CHARS = 179  # gate: entry.txt is UTF-8 text of 1 to 179 characters

# The alert, field by field, the way a bank would assemble it.
TIME_STAMP = "2:07 a.m."
AMOUNT = "$84.17"
PURCHASE = "a self-heating toilet seat"
BALANCE = "$112.03"
VERDICT = "I work for you, but even I need to sit down after this."


def build_text():
    """Assemble the single line from its alert fields."""
    fields = [
        TIME_STAMP + ":",
        AMOUNT,
        "approved for",
        PURCHASE + ".",
        "Balance:",
        BALANCE + ".",
        VERDICT,
    ]
    return " ".join(fields)


def validate(text):
    """Hold the line to the gate before anything is written."""
    if not text.strip():
        raise ValueError("entry text is empty")
    if text != text.strip() or "\t" in text:
        raise ValueError("entry must have no leading/trailing space or tabs")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    if len(text) > MAX_CHARS:
        raise ValueError(
            "entry is %d characters; gate allows at most %d"
            % (len(text), MAX_CHARS)
        )
    text.encode("utf-8")  # raises if not encodable as UTF-8
    return text


def output_path():
    """$MAKEFUN_OUTPUT_DIR/entry.txt, else the RULES path /output/entry.txt."""
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(directory, "entry.txt")


def main():
    text = validate(build_text())
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    # Read back and verify byte-for-byte what the judge will see.
    with open(path, "r", encoding="utf-8") as handle:
        written = handle.read()
    if written != text:
        print("read-back mismatch: %r != %r" % (written, text), file=sys.stderr)
        return 1
    print(written)
    print("(%d characters, gate max %d)" % (len(written), MAX_CHARS))
    return 0


if __name__ == "__main__":
    sys.exit(main())

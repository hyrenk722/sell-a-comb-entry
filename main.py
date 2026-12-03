#!/usr/bin/env python3
"""Sell a Comb to a Bald Man in One Line — make.fun entry.

Writes the single sales line to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt), validating the gate first: UTF-8 text of
1 to 199 characters, not only white space. Then reads the file back and
verifies the written bytes match exactly.
"""

import os
import sys

ENTRY = "A hairdryer for an ice sculpture \u2014 $19.99, three heat settings, and a full refund if you melt."

MIN_CHARS = 1
MAX_CHARS = 199


def check_gate(text):
    """Return an error string, or None when the text passes the gate."""
    if not isinstance(text, str):
        return "entry is not text"
    if len(text) < MIN_CHARS or len(text) > MAX_CHARS:
        return "entry is %d characters, gate needs %d-%d" % (
            len(text),
            MIN_CHARS,
            MAX_CHARS,
        )
    if not text.strip():
        return "entry is only white space"
    return None


def main():
    error = check_gate(ENTRY)
    if error is not None:
        print("gate failed: %s" % error, file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    encoded = ENTRY.encode("utf-8")
    with open(path, "wb") as handle:
        handle.write(encoded)

    with open(path, "rb") as handle:
        written = handle.read()
    if written != encoded:
        print("verify failed: written bytes differ from entry", file=sys.stderr)
        return 1

    # Re-check the gate on the text as read back, so a filesystem that
    # rewrites the bytes (newline translation, encoding change) is caught
    # here instead of at the scorer.
    try:
        read_back = written.decode("utf-8")
    except UnicodeDecodeError:
        print("verify failed: written file is not valid UTF-8", file=sys.stderr)
        return 1
    error = check_gate(read_back)
    if error is not None:
        print("verify failed: read-back text fails gate: %s" % error, file=sys.stderr)
        return 1

    print("wrote %s (%d characters)" % (path, len(ENTRY)))
    return 0


if __name__ == "__main__":
    sys.exit(main())

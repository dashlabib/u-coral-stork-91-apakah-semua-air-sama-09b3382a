#!/usr/bin/env python3
"""Apakah semua air sama? — one-line answer, in Indonesian.

The bounty asks, in one line: is all water the same, and why?
This program writes that single line to /output/entry.txt (or to
$MAKEFUN_OUTPUT_DIR/entry.txt, the directory the grader sets).

The line itself is the entry: rain water, well water, and tears do
not even taste the same — so how could their fates be the same?
A short, sharp, slightly poetic "no", with a reason, in one line.
The em dash keeps it one flowing sentence, not two.
"""

import argparse
import os
import sys

# The entry: one line, Indonesian, 78 characters (gate: 1-140).
LINE = "Tidak \u2014 air hujan, air sumur, dan air matamu saja beda rasa, apalagi nasibnya."

MIN_CHARS = 1
MAX_CHARS = 140


def validate(text):
    """Enforce the bounty gate: UTF-8 text, 1-140 chars, not only whitespace."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    text.encode("utf-8")  # raises if the text is not valid UTF-8 text
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(
            "entry must be %d-%d characters, got %d" % (MIN_CHARS, MAX_CHARS, len(text))
        )
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip():
        raise ValueError("entry must not start or end with whitespace")
    return text


def write_entry(out_dir):
    """Write the validated line to <out_dir>/entry.txt (no trailing newline)."""
    line = validate(LINE)
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line)
    return path, line


def self_test():
    """Prove the program is deterministic and the gate is enforced."""
    import tempfile

    with tempfile.TemporaryDirectory() as first, tempfile.TemporaryDirectory() as second:
        path_a, line_a = write_entry(first)
        path_b, line_b = write_entry(second)
        with open(path_a, encoding="utf-8") as handle:
            text_a = handle.read()
        with open(path_b, encoding="utf-8") as handle:
            text_b = handle.read()
        assert text_a == text_b == line_a == line_b, "runs differ"
        assert len(text_a) == 78, "expected 78 chars, got %d" % len(text_a)
    for bad in ("", "   ", "x" * 141, "dua\nbaris"):
        try:
            validate(bad)
        except ValueError:
            continue
        raise AssertionError("gate accepted invalid entry: %r" % bad)
    print("self-test ok: %d chars, deterministic, gate enforced" % len(LINE))


def main(argv=None):
    parser = argparse.ArgumentParser(description="Write the one-line entry.")
    parser.add_argument(
        "--out",
        default=None,
        help="output directory (default: $MAKEFUN_OUTPUT_DIR or /output)",
    )
    parser.add_argument(
        "--self-test", action="store_true", help="run the self-test and exit"
    )
    args = parser.parse_args(argv)
    if args.self_test:
        self_test()
        return 0
    out_dir = args.out or os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path, line = write_entry(out_dir)
    print("wrote %d chars to %s" % (len(line), path))
    return 0


if __name__ == "__main__":
    sys.exit(main())

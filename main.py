#!/usr/bin/env python3
"""Standup Alibi Sprint: one excuse, judged on a single line.

Entry for the make.fun bounty of the same name. The program holds a
single original excuse for skipping the morning standup and drops it
into /output/entry.txt, where the sealed scorer picks it up.

The excuse, in full: the dog ate the laptop charger, then the
laptop, then, purely out of professional courtesy, the calendar
invite itself. Everything here is deterministic: no network, no
outside files, no randomness. Running it twice produces the same
bytes twice.
"""

import os
import sys

# The entry, exactly one line, exactly as the judges will see it.
LINE = "Sorry, I missed standup — my dog ate my laptop charger, then my laptop, then, out of professional courtesy, my calendar invite."

# Gate from the kit's RULES.txt: the entry must be 1 to 180 characters.
MIN_LEN = 1
MAX_LEN = 180
OUT_PATH = "/output/entry.txt"


def check_entry(text):
    """Reject anything the sealed scorer would reject.

    Order of checks: blank first, then length, then stray line
    breaks. Every failure explains itself on the way out.
    """
    if text.strip() == "":
        sys.exit("rejected: the excuse cannot be empty")
    if not MIN_LEN <= len(text) <= MAX_LEN:
        sys.exit(
            "rejected: %d characters long, gate allows %d-%d"
            % (len(text), MIN_LEN, MAX_LEN)
        )
    if "\n" in text or "\r" in text:
        # A line break would split the entry across two lines, and the
        # scorer only reads the first one, so refuse it outright.
        sys.exit("rejected: the excuse must fit on one line, no breaks")


def describe(text):
    """One-line summary printed on every run."""
    word_count = len(text.split())
    return "%d characters, %d words" % (len(text), word_count)


def save_entry(text):
    """Save the entry as UTF-8, with no trailing newline.

    If /output cannot be written, use a local output folder instead,
    so the entry still ends up somewhere known. Afterwards the file
    is read back; if the bytes on disk differ from the entry, the
    program stops rather than pretending all is well.
    """
    try:
        os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
        with open(OUT_PATH, "w", encoding="utf-8") as out:
            out.write(text)
        saved = open(OUT_PATH, encoding="utf-8").read()
    except OSError:
        fallback = os.path.join(".", "output", "entry.txt")
        os.makedirs(os.path.dirname(fallback), exist_ok=True)
        with open(fallback, "w", encoding="utf-8") as out:
            out.write(text)
        saved = open(fallback, encoding="utf-8").read()
    if saved != text:
        sys.exit("rejected: the file on disk does not match the entry")


def run():
    entry = LINE.strip()
    check_entry(entry)
    print(describe(entry))
    save_entry(entry)


if __name__ == "__main__":
    run()

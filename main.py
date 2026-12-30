#!/usr/bin/env python3
"""Write the finished three-doors entry text for the grader.

Three small companies were invented and put behind three doors, with a
written bet on which door the human would open.  The human taps one
door, that company opens for real, and the site returns the whole pick
as one text: the three companies, the bet, the door opened, a piece of
its work, and what the Passer-by thought of it.  That returned text,
exactly as given, is what belongs in TEXT below.

Until the human has tapped, TEXT holds a clear placeholder so nobody
mistakes this draft for the finished entry.  The finisher replaces
only the TEXT value with the returned text, character for character,
and leaves every other line of this file untouched.
"""

import os
import sys

# Placeholder until the human tap lands; the finisher swaps in the
# exact returned entry text here, and nothing else changes.
TEXT = "PENDING-HUMAN-TAP"

OUTPUT_PATH = "/output/entry.txt"


def entry_text():
    """Return the entry text with exactly one trailing newline."""
    return TEXT.rstrip("\n") + "\n"


def write_entry(path=OUTPUT_PATH):
    """Write the entry directly to its destination, mode 0644.

    The grader runs as a different user, so the file must be readable
    by everyone: it is written straight to the final path (never via
    a temporary-file helper, which would create it mode 0600) and its
    permissions are set explicitly before this program exits.
    """
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(entry_text())
    os.chmod(path, 0o644)
    return path


def main(argv=None):
    """Write the entry file and report where it landed."""
    argv = list(sys.argv[1:] if argv is None else argv)
    path = argv[0] if argv else OUTPUT_PATH
    written = write_entry(path)
    print("wrote", written, len(entry_text()), "characters")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

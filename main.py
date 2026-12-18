#!/usr/bin/env python3
"""Emit the cat's out-of-office auto-reply as one exact line of text.

The reply is kept verbatim below so the written entry never drifts
from the chosen wording.
"""

import os

# Only a proper summons earns even half a response.
ENTRY = """Auto-reply: my human is on vacation. This cat only responds to emails beginning "pspsps"—and even then, I'll come halfway and sit down."""


def write_entry() -> None:
    # Prefer the absolute /output directory; fall back to a local one
    # when the absolute path is not writable (e.g. a plain checkout).
    for directory in ("/output", "output"):
        try:
            os.makedirs(directory, exist_ok=True)
            target = os.path.join(directory, "entry.txt")
            with open(target, "w", encoding="utf-8") as handle:
                handle.write(ENTRY + "\n")
            return
        except OSError:
            continue
    raise OSError("entry.txt could not be written to /output or ./output")


if __name__ == "__main__":
    write_entry()

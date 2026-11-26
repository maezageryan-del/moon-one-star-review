#!/usr/bin/env python3
"""The Moon Gets One Star — entry program.

Writes the single one-star review of the Moon, byte-exact, to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt). No dependencies,
no network, no reads outside this file.
"""

import os
import sys

ENTRY = "One star. Booked the Sea of Tranquility. No sea, no tranquility, no refund."

# Sealed gate: /output/entry.txt must be UTF-8 text of 1 to 120 characters,
# not whitespace-only. Fail loudly if the gate is ever violated. The file is
# written with no trailing newline, so it is byte-exact: 75 bytes, which also
# holds the tie-break advantage (exact ties go to the smaller text).
chars = len(ENTRY)
if chars < 1 or chars > 120:
    sys.exit(f"entry is {chars} characters; gate requires 1-120")
if not ENTRY.strip():
    sys.exit("entry is whitespace-only; gate requires non-whitespace text")
if "\n" in ENTRY:
    sys.exit("entry must be a single line")

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
path = os.path.join(out_dir, "entry.txt")
with open(path, "w", encoding="utf-8", newline="") as f:
    f.write(ENTRY)

# Verify the bytes we just wrote round-trip exactly: a trailing newline or
# an encoding slip would change the text the judge sees.
with open(path, "rb") as f:
    written = f.read()
if written != ENTRY.encode("utf-8"):
    sys.exit("entry.txt bytes do not match the entry line")

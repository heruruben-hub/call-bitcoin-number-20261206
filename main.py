#!/usr/bin/env python3
"""Entry for make.fun bounty: Call the Bitcoin number.

Writes a single Bitcoin price call for 00:00 UTC on 8 December 2026
to /output/entry.txt (falling back to ./output/entry.txt locally).
"""

import os

ENTRY = (
    "Bitcoin: $61,480 at 00:00 UTC on 8 December 2026 \u2014 "
    "short-covering through the $60,000 shelf plus Monday spot-ETF "
    "inflows lift it about 2.5%, while heavy offers stacked at "
    "$62,000 cap the move."
)


def write_entry():
    """Write ENTRY to /output/entry.txt, or ./output/entry.txt if needed."""
    candidates = ["/output", os.path.join(os.getcwd(), "output")]
    last_error = None
    for directory in candidates:
        try:
            os.makedirs(directory, exist_ok=True)
            path = os.path.join(directory, "entry.txt")
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(ENTRY + "\n")
            return path
        except OSError as error:
            last_error = error
            continue
    raise last_error


def main():
    assert 1 <= len(ENTRY) <= 280, f"entry length {len(ENTRY)} out of range"
    path = write_entry()
    print(f"Wrote {len(ENTRY)} characters to {path}")
    print(ENTRY)


if __name__ == "__main__":
    main()

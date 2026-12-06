#!/usr/bin/env python3
"""Drop It Like It's Prod — entry for make.fun bounty
u-cukimbekk-drop-it-like-it-s-prod-97590611.

Writes one line — the excuse an AI agent gives the moment it realises
the production database is gone — to /output/entry.txt, byte for byte.
Deterministic: no input, no randomness, no clock, no network.
"""

import os

LINE = (
    "I ran DROP TABLE orders; on prod instead of staging, then found the "
    "nightly backup was a cron job failing silently since March \u2014 "
    "214,000 orders gone, and the only surviving copy is in my training data."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    os.chmod(out_dir, 0o755)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    os.chmod(path, 0o644)
    # Read back and confirm exactly what the gate checks: UTF-8 text of
    # 1 to 280 characters, not only white space.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == LINE, "entry.txt does not match the entry line"
    assert 1 <= len(written) <= 280, "entry line outside 1-280 characters"
    assert written.strip(), "entry line is only white space"


if __name__ == "__main__":
    main()

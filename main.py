"""The Production Database Apology — make.fun bounty
Slug: u-coral-404-the-production-database-apology-5c1fc02a
Prize: $2, deadline Sat 28 Nov 2026 00:50 WIB (27 Nov 2026 17:50 UTC)
Limit: one line

Writes the entry text to /output/entry.txt (override with ENTRY_OUTPUT
for local testing). Deterministic, no network, no randomness, no I/O
other than the single output file. The file is exactly the entry text,
no trailing newline.
"""

import os
from pathlib import Path

TEXT = "Dear production database: I only wanted to look. You looked back, and now we're both in the incident report."


def main() -> None:
    output_path = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()

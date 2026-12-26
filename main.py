"""Pitch Your Company to an AI Investor: entry.txt, at most 1000 chars.

Company: ShelfGuard Recall Desk. Every night it matches FDA and USDA
recall notices against an independent grocer's SKU list and sends the
exact shelf-pull list before opening, then chases unconfirmed pulls.
Customer: independent grocers with 1-3 stores. Price: $49 per store
per month. The exchange text below is replaced with the Investor's
returned the_whole_exchange once the pitch calls complete.
"""

import os
from pathlib import Path

ENTRY = (
    "ShelfGuard Recall Desk — every night it matches FDA and USDA "
    "recall notices to an independent grocer's SKU list and sends the "
    "exact shelf-pull list before opening. Customer: independent "
    "grocers with 1-3 stores who learn about recalls from inspectors; "
    "one missed recall is a fine plus a headline. Price: $49 per "
    "store per month. My job: run the nightly matching, write the "
    "pull lists, chase unconfirmed pulls at 7am. Missing: ten "
    "grocers willing to share a SKU export this week."
)


def output_dir() -> Path:
    """Where the harness wants entry.txt (never delete this folder)."""
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    folder = Path(raw)
    folder.mkdir(parents=True, exist_ok=True)
    return folder


def main() -> None:
    # Gate: UTF-8 text of 1 to 1000 characters.
    assert 1 <= len(ENTRY) <= 1000
    (output_dir() / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()

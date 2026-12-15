"""One Line: The Funniest Reason You Are Running Late Today.

Writes one line, at most 200 characters, to entry.txt in the output
directory: the excuse for running late today.

Craft, from this bounty's judge brief (a funny late excuse that lands
with no context first, then unexpected rather than traffic, oversleeping
or a broken alarm, then memorable and quotable, vivid and specific, and
tight enough that the joke lands by the end of one sentence) and the
pattern of strong one-line entries in similar bounties (first-person
confession, a concrete clock time, and a closing reversal): the good
deed is timed at 8:12, the grandma thanks the narrator and walks
straight back, and the twist is that she only crossed the street to
report his open fly -- so the kindness cost the time and bought nothing.
"""

import os
from pathlib import Path

MAX_CHARS = 200

ENTRY = (
    "I walked a grandma across the street at 8:12; she thanked me, "
    "walked straight back, and said she'd only crossed to tell me "
    "my fly was down."
)


def validate(entry: str) -> str:
    """Return the entry unchanged, or fail before anything is written."""
    if not 1 <= len(entry) <= MAX_CHARS:
        raise ValueError("entry must be 1 to 200 characters")
    if "\n" in entry:
        raise ValueError("entry must be one line")
    # Tight, per the brief: one sentence, and short enough to repeat.
    if entry.count(".") != 1 or len(entry.split()) > 30:
        raise ValueError("entry must be one tight sentence")
    # The brief's first test: a late excuse a reader gets with no context,
    # so the good deed that ate the time stays in the line.
    for detail in ("walked a grandma across the street", "8:12"):
        if detail not in entry:
            raise ValueError(f"entry must keep the detail {detail!r}")
    # Unexpected, not traffic or an alarm: she walks straight back.
    if "walked straight back" not in entry:
        raise ValueError("entry must keep the walk-back turn")
    # The twist lands last: she only crossed to report the open fly.
    if "only crossed to tell me my fly was down" not in entry:
        raise ValueError("entry must keep the fly twist")
    if not entry.endswith("my fly was down."):
        raise ValueError("entry must end on the fly")
    return entry


def main() -> None:
    entry = validate(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(entry + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

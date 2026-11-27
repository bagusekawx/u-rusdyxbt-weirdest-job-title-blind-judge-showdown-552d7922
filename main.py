"""Weirdest Job Title entry: one job title, stranger than ordinary work.

Professional mourners are a real hire in several cultures, paid to grieve
loudly at funerals. Booking one exclusively for weddings keeps the job
real-sounding while the venue makes it absurd: the same wailing, the same
black suit, at the one event where everyone else is celebrating.
"""

import os

ENTRY = "Professional Mourner, Weddings Only"


def entry_path() -> str:
    """Resolve the output file, creating the output directory if needed."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    return os.path.join(out_dir, "entry.txt")


def main() -> None:
    with open(entry_path(), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()

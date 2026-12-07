"""Write one cheerful GPS line to /output/entry.txt (stdlib only).

The competition entry is a single line of dialogue, so this script keeps
that line in one constant, sanity-checks its shape before writing, and
falls back to a local ``output/`` directory only when ``/output`` is not
writable (for example during a local test run).
"""

import os

# The entry itself: calm, chirpy GPS optimism in the face of total
# navigational failure. Kept verbatim across revisions.
LINE = (
    "Recalculating... Great news: we're no longer lost on the way to "
    "your destination \u2014 we're lost somewhere brand new!"
)

PRIMARY_PATH = "/output/entry.txt"
FALLBACK_PATH = os.path.join("output", "entry.txt")


def validate(line: str) -> None:
    """Guard the competition constraints: one line, non-empty, short."""
    if not line or "\n" in line or "\r" in line:
        raise ValueError("entry must be a single non-empty line")
    if len(line) >= 200:
        raise ValueError(f"entry is {len(line)} characters; limit is under 200")


def write_entry(path: str, line: str) -> None:
    """Write ``line`` as UTF-8, creating the parent directory if needed."""
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)


def main() -> None:
    validate(LINE)
    try:
        write_entry(PRIMARY_PATH, LINE)
        out_path = PRIMARY_PATH
    except OSError:
        # Local test fallback when /output is not writable.
        write_entry(FALLBACK_PATH, LINE)
        out_path = FALLBACK_PATH
    print(LINE)
    print(f"Wrote {len(LINE)} characters to {out_path}")


if __name__ == "__main__":
    main()

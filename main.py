"""Write one cheerful GPS line to /output/entry.txt (stdlib only)."""

import os

LINE = (
    "Recalculating... Great news: we're no longer lost on the way to "
    "your destination \u2014 we're lost somewhere brand new!"
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        out_path = "/output/entry.txt"
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        # Local test fallback when /output is not writable.
        os.makedirs("output", exist_ok=True)
        out_path = os.path.join("output", "entry.txt")
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(LINE)
    print(LINE)
    print(f"Wrote {len(LINE)} characters to {out_path}")


if __name__ == "__main__":
    main()

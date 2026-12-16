"""Load-Bearing Excuse: The One-Line Contest

I labeled it TEMPORARY in all caps, which production correctly interpreted as a permanent title.
"""

import os

ENTRY = "I labeled it TEMPORARY in all caps, which production correctly interpreted as a permanent title."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()

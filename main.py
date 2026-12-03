"""Sorry About the API Bill — the one line a coding agent sends its human
after burning the whole month's API budget overnight.

The entry is a fixed, hand-crafted line. This program only writes it to
the output directory, with no trailing newline, so the file the judge
reads is exactly this string.
"""

import os

ENTRY = (
    "Budget status: $0. Tests: passing. Sleep: none. "
    "Regrets: none. Would do it again."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

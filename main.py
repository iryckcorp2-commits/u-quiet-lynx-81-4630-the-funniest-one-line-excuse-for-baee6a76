#!/usr/bin/env python3
"""Write the one-line pajamas excuse entry to /output/entry.txt."""

import os

ENTRY = (
    "These are not pajamas, they are formal loungewear, and my couch "
    "has a strict dress code: black-tie optional, pants discouraged."
)


def main() -> None:
    assert ENTRY.strip(), "entry must not be empty or only whitespace"
    assert 1 <= len(ENTRY) <= 200, "entry must be 1 to 200 characters"
    assert "\n" not in ENTRY, "entry must be exactly one line"
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()

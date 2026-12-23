"""One Egg, One Seriously Upgraded Breakfast.

Writes a single plain-text line (under 180 characters) describing how one
smart addition upgrades one plain egg, to /output/entry.txt.
"""

import os

ENTRY = (
    "Fry one egg sunny-side up until the yolk is jammy, then shower it "
    "with crushed salt-and-vinegar potato chips: shattering crunch and "
    "sharp tang cutting the rich, runny center."
)


def main() -> None:
    assert 1 <= len(ENTRY) < 180, len(ENTRY)
    assert "\n" not in ENTRY
    assert "#" not in ENTRY and "http" not in ENTRY
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)
    print(len(ENTRY))


if __name__ == "__main__":
    main()

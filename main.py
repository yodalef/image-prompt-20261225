"""Write the two-line reusable image-prompt entry to OUTPUT_DIR/entry.txt."""

import os

ENTRY = (
    "[subject] at eye level, morning window light, chipped red enamel mug "
    "foreground, plain wall, candid photo\n"
    "chipped red enamel mug"
)
LIMIT = 140


def main() -> None:
    assert 1 <= len(ENTRY) <= LIMIT, f"entry is {len(ENTRY)} chars, limit {LIMIT}"
    assert ENTRY.count("\n") == 1, "entry must be exactly two lines"
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"wrote {len(ENTRY)} chars (limit {LIMIT}) to {path}")


if __name__ == "__main__":
    main()

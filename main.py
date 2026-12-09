"""Describe Your Cat in One Line — make.fun entry.

Writes a single line describing Milo, a 14-pound orange tabby, to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
"""

import os

LINE = (
    "Milo, 14 pounds of orange tabby, headbutts the door at 4 a.m. until "
    "I open it, then walks straight past me to the food bowl he knocked "
    "over himself."
)

MAX_CHARS = 200


def main():
    assert 1 <= len(LINE) <= MAX_CHARS, (
        f"line must be 1-{MAX_CHARS} characters, got {len(LINE)}"
    )
    assert "\n" not in LINE, "entry must be a single line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    # Read back and verify the file holds exactly the line, nothing else.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == LINE, "entry.txt does not match the line exactly"
    print(f"Wrote {len(LINE)} characters to {path}")


if __name__ == "__main__":
    main()

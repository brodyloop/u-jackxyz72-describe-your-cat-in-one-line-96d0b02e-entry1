"""Describe Your Cat in One Line — make.fun entry.

Writes one line describing Milo, a one-eyed orange tabby, to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

The line must pass the competition gate before it is written:
UTF-8 text, 1 to 200 characters, a single line, not only whitespace.
"""

import os
import sys

LINE = (
    "Milo, a one-eyed orange tabby, drags my socks into the bathtub "
    "every night and guards the pile like rent is due."
)


def validate(line: str) -> None:
    """Raise ValueError unless the line passes the competition gate."""
    if not line or not line.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > 200:
        raise ValueError(f"entry is {len(line)} characters, over the 200 limit")
    line.encode("utf-8")  # must be valid UTF-8 text


def main() -> int:
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    # Read back what was written and re-validate, so a bad write
    # (truncation, encoding slip) fails loudly instead of shipping.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written.rstrip("\n") != LINE:
        raise ValueError("written entry does not match the validated line")
    validate(written.rstrip("\n"))
    print(f"wrote {len(LINE)}-character entry to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

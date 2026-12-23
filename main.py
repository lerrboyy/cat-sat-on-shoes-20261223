"""Write the one-line cat excuse to /output/entry.txt.

The bounty gate wants UTF-8 text of 1 to 159 characters. The line is a
fixed string, so every run is deterministic.
"""

import os

LINE = (
    "Sorry, missing the 9:04 standup: my cat took the left shoe at 8:41, "
    "the right at 8:43, rejected two treats, and just purred "
    "— in this house, I'm adjourned."
)

MAX_CHARS = 159


def main() -> None:
    if not 1 <= len(LINE) <= MAX_CHARS:
        raise ValueError(f"line is {len(LINE)} chars, limit is {MAX_CHARS}")
    if "\n" in LINE or not LINE.strip():
        raise ValueError("line must be a single non-blank line")

    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # Clear the contents only; the output dir itself may be a mount point.
    for name in os.listdir(out_dir):
        path = os.path.join(out_dir, name)
        if os.path.isfile(path):
            os.remove(path)

    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    os.chmod(target, 0o644)

    # Read it back: what the judge sees must be exactly this one line,
    # with no trailing newline pushing it over the character gate.
    with open(target, encoding="utf-8") as fh:
        written = fh.read()
    if written != LINE:
        raise ValueError("entry.txt does not match the intended line")
    if not 1 <= len(written) <= MAX_CHARS:
        raise ValueError(f"entry.txt is {len(written)} chars, limit is {MAX_CHARS}")
    print(f"{written} ({len(written)} chars)")


if __name__ == "__main__":
    main()

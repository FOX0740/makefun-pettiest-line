"""make.fun entry: The Pettiest Line a Program Ever Delivered.

Writes one line about the pettiest thing a piece of software has ever
done to a person, to /output/entry.txt (MAKEFUN_OUTPUT_DIR).
Deterministic, stdlib only.
"""

import os

LINE = (
    "The password manager forgot my password, locked me out, then emailed "
    "the reset link to the account I couldn't open."
)


# Gate for this mini: /output/entry.txt must be 1-140 UTF-8 characters,
# not only white space.
MAX_CHARS = 140


def main():
    if not 1 <= len(LINE) <= MAX_CHARS or not LINE.strip():
        raise ValueError("entry line does not fit the 1-140 character gate")
    if "\n" in LINE:
        raise ValueError("entry must be a single line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    # make.fun collects outputs as another user: leave it world-readable.
    os.chmod(path, 0o644)
    # Verify what was written, so a silent short write cannot slip through.
    with open(path, "r", encoding="utf-8") as f:
        if f.read() != LINE:
            raise ValueError("entry file does not match the entry line")


if __name__ == "__main__":
    main()

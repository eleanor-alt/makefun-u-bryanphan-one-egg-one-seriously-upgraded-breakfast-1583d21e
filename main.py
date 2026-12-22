#!/usr/bin/env python3
"""Write the one-line entry for the one-egg breakfast competition.

Stdlib only and deterministic: the same text is written on every run.
"""
import os

ENTRY = (
    "Crack one egg into sizzling chili crisp, fry until its edges lace "
    "and crisp, spoon the garlicky, fiery oil over the jammy yolk, and "
    "eat it crackling-hot for breakfast."
)


def output_path() -> str:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        return os.path.join(out_dir, "entry.txt")
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    return os.path.join(os.getcwd(), "entry.txt")


def main() -> None:
    text = ENTRY.strip()
    # Self-validation against the competition gate and brief.
    assert text, "entry must not be empty"
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 180, f"entry length {len(text)} outside 1..180"
    assert "#" not in text, "no hashtags allowed"
    assert "http" not in text.lower() and "www." not in text.lower(), "no URLs allowed"
    assert "egg" in text.lower(), "entry must be about one egg"

    path = output_path()
    parent = os.path.dirname(os.path.abspath(path))
    os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text + "\n")
    print(f"wrote {len(text)} chars, {len(text.split())} words to {path}")


if __name__ == "__main__":
    main()

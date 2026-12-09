#!/usr/bin/env python3
"""Your Cat's One-Line Review of Your Life Choices — make.fun micro entry."""
import os

# Adopted after Groq critique + GLM-5.3-flash pairwise grid (3 wins); see README.
ENTRY = (
    "You swore you'd wake at six and write your novel, so I sit on the closed "
    "laptop every morning at five \u2014 I'm not your alarm, I'm the only reader "
    "who shows up, and the keys feel warm."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 199, f"gate: length {len(ENTRY)} out of 1-199"
    assert "\n" not in ENTRY, "gate: entry must be a single line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)
    print(f"wrote {path} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()

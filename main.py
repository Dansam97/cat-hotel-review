"""Entry for make.fun bounty u-kiencx-cat-hotel-review-one-line-no-mercy-befba0d6.

Writes one line — the funniest hotel review a cat would leave for its human —
to /output/entry.txt. Standard library only.
"""

import os

ENTRY = "Food: 2/5 — the chef opens cans like a safe-cracker and still serves the wrong flavour. Bed: warm. Staff: fired daily, rehired nightly."


def main() -> None:
    # Guard the sealed scorer's validity gate: UTF-8 text, 1-159 chars,
    # single line, not only whitespace. Fail loudly instead of
    # submitting an invalid entry.
    if not (1 <= len(ENTRY) <= 159):
        raise ValueError(f"entry is {len(ENTRY)} chars, must be 1-159")
    if "\n" in ENTRY or not ENTRY.strip():
        raise ValueError("entry must be a single non-blank line")
    # The gate reads the file as UTF-8: prove the literal round-trips
    # through UTF-8 exactly, so no stray character can fail the entry.
    if ENTRY.encode("utf-8").decode("utf-8") != ENTRY:
        raise ValueError("entry is not clean UTF-8 text")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

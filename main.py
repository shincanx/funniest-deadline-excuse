"""The Funniest Deadline Excuse entry.

Writes one line, at most 120 characters, giving the funniest excuse a human
gives for missing a deadline, to $MAKEFUN_OUTPUT_DIR/entry.txt.
Deterministic, no network, no input files.
"""

import os

LINE = (
    "I was three minutes from finishing when the power cut hit, "
    "and autosave saved everything except the work."
)


def main() -> None:
    # The bounty gate: /output/entry.txt must be 1-120 UTF-8 characters.
    # Fail loudly here rather than shipping an invalid entry.
    text = LINE.strip()
    assert 1 <= len(text) <= 120, f"entry is {len(text)} chars, gate is 1-120"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()

"""Entry for The 3-Ingredient Home Recipe That Tastes Expensive (make.fun).

Writes one line (at most 160 characters) to /output/entry.txt.
Deterministic, no network, no arguments.
"""

import os

ENTRY = (
    "I roast 800g carrots until their edges blacken, blend them with 200g feta "
    "and 2 spoonfuls of honey, then serve warm in tiny bowls like a $28 tasting course."
)


def main() -> None:
    # Gate self-check: one line, 1-160 characters, with margin under the cap.
    assert "\n" not in ENTRY, "entry must be a single line"
    assert 1 <= len(ENTRY) <= 160, f"entry length {len(ENTRY)} outside gate"
    os.makedirs("/output", exist_ok=True)
    out = "/output/entry.txt"
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    os.chmod(out, 0o644)
    # Read-back check: what the grader reads must be exactly the entry line.
    with open(out, encoding="utf-8") as f:
        assert f.read().strip() == ENTRY, "output does not match entry"


if __name__ == "__main__":
    main()

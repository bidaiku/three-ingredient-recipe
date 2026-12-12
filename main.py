#!/usr/bin/env python3
"""One-line entry for: The 3-Ingredient Home Recipe That Tastes Expensive."""

import os

ENTRY = (
    "Brown butter + gnocchi + sage: crisp gnocchi in a hot pan, "
    "toss in nutty browned butter with fried sage and flaky salt; "
    "tastes like a bistro for pennies."
)


def main() -> None:
    assert "\n" not in ENTRY, "Entry must be a single line"
    assert len(ENTRY) <= 160, f"Entry is {len(ENTRY)} characters; limit is 160"
    print(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    except OSError:
        pass  # Best-effort only; stdout is the entry.


if __name__ == "__main__":
    main()

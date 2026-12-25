#!/usr/bin/env python3
"""Write the one-line ramen recipe entry.

Gate: one text, 1-200 characters, one sentence, cookable tonight:
broth built how, noodles + cook time, tare/seasoning, toppings,
and one memorable specific trick. No title, no list, no explanation.
"""

import os
from pathlib import Path

ENTRY = (
    "Fry garlic and ginger 30 seconds, add 750ml dashi, 2 tbsp miso "
    "and 1 tsp gochujang, cook fresh noodles 90 seconds, top with corn, "
    "scallions and a 6.5-minute egg, then crack pepper 12 times—no more."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    assert "\n" not in ENTRY
    assert ENTRY.endswith(".")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

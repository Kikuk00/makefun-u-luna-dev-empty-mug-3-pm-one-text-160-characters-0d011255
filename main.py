#!/usr/bin/env python3
"""Empty Mug, 3 PM: one text from a desk mug begging for a refill.

Writes a single witty text (1-160 characters, UTF-8) to
/output/entry.txt. Deterministic, standard library only.
"""

import os

TEXT = (
    "hey, it's your mug, still empty. you've picked me up four times "
    "since lunch like coffee might've respawned. it's 3pm — refill me. "
    "hope is not a beverage."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()

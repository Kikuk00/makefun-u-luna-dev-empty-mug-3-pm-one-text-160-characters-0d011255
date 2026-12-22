#!/usr/bin/env python3
"""Empty Mug, 3 PM: one text from a desk mug begging for a refill.

The joke: the mug has been picked up four times since lunch by an owner
hoping coffee might have respawned inside it, video-game style. At 3 PM
it finally texts back — hope is not a beverage, refill me.

Writes a single witty text to /output/entry.txt. The bounty gate is one
text of 1-160 characters (UTF-8); the message below lands inside that
limit with no trailing newline. Deterministic, standard library only,
no randomness, no network, no input.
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

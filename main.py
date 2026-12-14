#!/usr/bin/env python3
"""Write the reusable product-photo prompt formula to /output/entry.txt.

Swap the bracketed slots (product, angle, background, light, lens,
style, prop) to reuse the formula for any product photo.
"""

import os

ENTRY = (
    "FORMULA: Studio photo of [product+material+color], "
    "[angle: 3/4 hero/top-down/straight-on], centered on "
    "[background: seamless matte ___/lifestyle surface ___], "
    "[light: softbox key 45° left + fill card right/window daylight], "
    "[lens: 85mm f/8/50mm f/5.6], "
    "[style: clean e-commerce/premium editorial], "
    "[prop: one scale cue ___/none], sharp label, true color, "
    "soft shadow, no hands, no clutter, square crop.\n"
    "EXAMPLE: Studio photo of a matte-black insulated bottle, "
    "3/4 hero angle, centered on seamless warm-grey, "
    "softbox key 45° left + fill card right, 85mm f/8, "
    "premium editorial, one coffee-bean scale cue, sharp logo, "
    "true color, soft shadow, no hands, square crop."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
        os.chmod(path, 0o644)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()

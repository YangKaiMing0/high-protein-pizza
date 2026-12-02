#!/usr/bin/env python3
"""Write the 1 kg high-protein pizza pitch to /output/entry.txt.

Deterministic, standard library only. No network, no secrets, no chmod
on /output itself (the grader runs as nobody and /output is a root
mount point, so chmod on the directory would fail with EPERM).
"""

import os

ENTRY = (
    "One kilo of pizza. About 135 g of protein. No compromise: "
    "this 1 kg high-protein pizza is what Friday night deserves.\n\n"
    "The base: 200 g Greek yogurt kneaded with 200 g self-raising flour, "
    "already 40 g of protein before a topping lands. "
    "Spread 120 g tomato passata, then 150 g low-fat mozzarella and "
    "40 g parmesan. "
    "Crown it with 150 g sliced chicken breast, peppers and mushrooms.\n\n"
    "Bake at 220\u00b0C for 12-14 minutes until the edges blister and the "
    "cheese browns. Slice it: crisp crust, rich tomato, stretchy "
    "cheese, real chicken. One pizza, one kilo, about 135 g of protein. "
    "Bake it tonight."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

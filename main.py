#!/usr/bin/env python3
"""Pitch the 1 kg High-Protein Pizza — writes the entry text to /output/entry.txt.

Standard library only, deterministic output, no network, no chmod.
"""

import os

ENTRY = (
    "One kilo of pizza, 120 grams of protein, and not one sad bite. "
    "The dough does the heavy lifting: 400g strong bread flour worked "
    "with 200g Greek yogurt and two eggs, so the base carries protein "
    "before toppings land. Rolled thin, blasted at 250°C, crisp at the "
    "edges and chewy in the middle — a real "
    "crust, not a flatbread apology. On top: 200g passata, 250g low-fat "
    "mozzarella that melts and pulls, 150g chicken, "
    "spinach, chilli. Four slices, about 30g of protein each, and the "
    "whole kilo tastes like Friday night. Mix, rest 30 minutes, "
    "top, bake 12. One tray, one kilo, no powder aftertaste."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

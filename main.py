#!/usr/bin/env python3
"""Midnight Jammy-Egg Toast - make.fun entry 2 (total reset of entry 1).

Writes the recipe text to /output/entry.txt and validates the gate:
UTF-8 text, 1-600 chars, not only white space.
"""

import hashlib
import os

RECIPE = (
    "Midnight Jammy-Egg Toast. Take one thick slice of white bread and toast it "
    "until golden at the edges. Boil one egg for exactly six minutes, cool it "
    "under the tap, peel, and halve it -- the yolk should run like liquid gold. "
    "Lay the halves on the toast, spoon over a teaspoon of chilli crisp so the "
    "oil pools into the yolk, then finish with a few drops of soy sauce. Salty, "
    "spicy, silky: the yolk soaks into the crunch and every bite tastes like a "
    "dare that paid off. Eat it standing up, over the sink, at 2 a.m."
)


def main() -> None:
    text = RECIPE
    assert 1 <= len(text) <= 600, f"recipe length {len(text)} out of range"
    assert text.strip(), "recipe is blank"
    assert text == text.strip(), "recipe has leading/trailing whitespace"
    digest = hashlib.sha256(text.encode("utf-8")).hexdigest()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print(f"wrote /output/entry.txt ({len(text)} chars, sha256 {digest[:16]}...)")


if __name__ == "__main__":
    main()

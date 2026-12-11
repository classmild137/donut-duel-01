#!/usr/bin/env python3
"""Write the donut recipe to /output/entry.txt.

Gate (RULES.txt): /output/entry.txt must be UTF-8 text of 1 to 1000
characters, not only white space. Deterministic: the same recipe every run.
"""
import os

ENTRY = """Brown-Butter Vanilla Bean Donuts (makes 12)

Dough: 360 g bread flour, 50 g sugar, 7 g instant yeast, 6 g fine salt, 180 ml warm whole milk (40\u00b0C), 1 egg + 1 yolk, 45 g softened butter, 5 ml vanilla extract.
Glaze: 30 g brown butter, 120 g powdered sugar, 30 ml milk, 5 ml vanilla extract, pinch of salt.

1. Whisk flour, sugar, yeast and salt. Stir in milk, egg, yolk and vanilla; knead 8 min until smooth. Knead in butter 2 min more.
2. Cover and rise 60 min in a warm spot until doubled.
3. Roll dough 1.5 cm thick. Cut 12 rings (8 cm cutter, 3 cm hole). Rest 30 min until puffy.
4. Heat 5 cm oil to 180\u00b0C. Fry 3 at a time, 60-75 sec per side, until deep golden. Drain 2 min on paper towel.
5. Brown the butter in a pan over medium heat, 3 min, until amber and nutty; cool 2 min. Whisk in sugar, milk, vanilla and salt until smooth. Dip the top of each donut; rest 10 min to set. Best eaten warm the same day."""

MAX_CHARS = 1000


def main():
    assert 1 <= len(ENTRY) <= MAX_CHARS, f"entry is {len(ENTRY)} chars, gate is 1-1000"
    assert ENTRY.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Read back and re-check the gate on the bytes actually written.
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY, "written entry differs from ENTRY"
    assert 1 <= len(written) <= MAX_CHARS


if __name__ == "__main__":
    main()

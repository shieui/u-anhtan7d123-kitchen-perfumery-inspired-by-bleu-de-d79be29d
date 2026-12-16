"""A 100 g kitchen-perfume recipe in a blue citrus-woods style.

The formula is stored as gram weights grouped by note level, so the
pyramid (bright top, spiced heart, woody base) and the total can be
checked in code before the recipe text is written out.
"""

import os

TOP = {"lemon": 3.0, "grapefruit": 2.5, "mint": 0.8}
HEART = {"ginger": 1.2}
BASE = {"cedarwood": 4.0, "sandalwood": 3.0, "incense": 1.5}
ALCOHOL_G = 84.0  # perfumer's alcohol, to make 100 g in total


def formula_line() -> str:
    parts = []
    for level in (TOP, HEART, BASE):
        for note, grams in level.items():
            parts.append(f"{note} {grams:g} g")
    return ", ".join(parts)


def recipe() -> str:
    fragrance = sum(TOP.values()) + sum(HEART.values()) + sum(BASE.values())
    if abs(fragrance + ALCOHOL_G - 100.0) > 1e-9:
        raise ValueError("the recipe must add up to 100 g")
    text = (
        "Blue Kitchen, 100 g: " + formula_line()
        + f"; perfumer's alcohol {ALCOHOL_G:g} g. "
        "Weigh the oils into a dark glass bottle, add the alcohol, cap and "
        "shake 1 minute. Macerate 14 days in a cool dark cupboard, shaking "
        "daily; rest 2 more days, then decant into a spray bottle, leaving "
        "any sediment behind. Patch test: spray once on the inner elbow, "
        "wait 24 hours, and do not use if it itches or reddens; keep off "
        "sun-exposed skin and away from flames."
    )
    if len(text) > 800:
        raise ValueError(f"recipe is {len(text)} characters, over the 800 gate")
    # Every public note must appear, and the method must keep its
    # maceration step and its patch-test safety note.
    for note in ("lemon", "grapefruit", "mint", "ginger",
                 "cedarwood", "sandalwood", "incense"):
        if note not in text:
            raise ValueError(f"recipe is missing the {note} note")
    for required in ("Macerate 14 days", "Patch test", "24 hours"):
        if required not in text:
            raise ValueError(f"recipe is missing: {required}")
    return text


def write_out(text: str) -> None:
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    folder = os.path.dirname(out_path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    staging = out_path + ".tmp"
    with open(staging, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text + "\n")
    os.chmod(staging, 0o644)
    os.replace(staging, out_path)


if __name__ == "__main__":
    write_out(recipe())

#!/usr/bin/env python3
"""Kitchen Perfumery: an inspired-by Black Opium recipe (Make.fun entry).

The recipe is built only on the publicly known notes - black coffee,
vanilla, jasmine, orange blossom, pear, pink pepper, patchouli, cedar -
with coffee and vanilla carrying the largest shares, the white flowers
as the heart, pear and pink pepper as a small bright top, and patchouli
with cedar as the base. A 30.0g batch at 20% concentrate (6.0g of
materials in 24.0g of perfumer's alcohol) makes about 35ml of parfum,
and every amount is weighable on a 0.1g kitchen scale; the potent pear
ester is used pre-diluted at 10% in DPG so its 0.3g is both weighable
and in proportion.

Second editing pass: role explanations were cut because the gram sizes
already show the balance, maceration and curing are kept as separate
steps because the brief asks for both, and the safety note keeps the
supplier IFRA limit, the 24-hour patch test and its stop rule.

The program renders the recipe from its ingredient table, checks the
gate (UTF-8, 1-1000 characters), the batch arithmetic and that all
eight public notes are named, then writes /output/entry.txt.
"""

from dataclasses import dataclass
from pathlib import Path
import sys

DESTINATION = Path("/output/entry.txt")
GATE_MAX = 1000  # competition cap, in characters
BATCH_GRAMS = 30.0
PUBLIC_NOTES = (
    "coffee",
    "vanilla",
    "jasmine",
    "orange blossom",
    "pear",
    "pink pepper",
    "patchouli",
    "cedar",
)


@dataclass(frozen=True)
class Ingredient:
    grams: float
    material: str

    @property
    def line(self) -> str:
        return f"{self.grams:.1f}g {self.material}"


# Mixing order: carrier and base first, white flowers next, top last.
INGREDIENTS = (
    Ingredient(24.0, "perfumer's alcohol (190-proof)"),
    Ingredient(1.5, "vanilla absolute"),
    Ingredient(1.2, "coffee CO2 extract"),
    Ingredient(0.6, "patchouli essential oil"),
    Ingredient(0.6, "cedarwood essential oil"),
    Ingredient(0.8, "jasmine absolute"),
    Ingredient(0.7, "orange blossom absolute"),
    Ingredient(0.3, "pink pepper essential oil"),
    Ingredient(0.3, "pear ester (ethyl decadienoate, 10% in DPG)"),
)

TITLE = "Black Opium-inspired parfum, 30g (about 35ml, 20%)"
WEIGH = "Weigh (0.1g scale) into a glass bottle: "
METHOD = (
    "Method: alcohol first, then vanilla, coffee, patchouli and cedar; "
    "swirl till dissolved. Add jasmine and orange blossom, then pink "
    "pepper and pear last so the bright top stays fresh. Cap, shake "
    "gently, label the date. Macerate 3 weeks cool and dark, shaking "
    "daily the first week; rest 1 more week to cure. If cloudy, chill "
    "overnight and pour through a coffee filter into a spray bottle."
)
SAFETY = (
    "Safety: cosmetic-grade materials only; obey any lower IFRA limit "
    "on a supplier label. Patch-test a dab inside the elbow, wait 24 "
    "hours; do not wear if red, itchy or burning. Keep from eyes, "
    "broken skin, flames and children."
)


def render() -> str:
    weighed = "; ".join(item.line for item in INGREDIENTS) + "."
    return "\n".join((TITLE, WEIGH + weighed, METHOD, SAFETY))


def check(text: str) -> None:
    """Fail loudly if the recipe would break the gate or the brief."""
    problems = []
    if not text.strip() or text != text.strip():
        problems.append("empty or padded with whitespace")
    if len(text) > GATE_MAX:
        problems.append(f"{len(text)} chars exceeds {GATE_MAX}")
    total = round(sum(item.grams for item in INGREDIENTS), 1)
    if total != BATCH_GRAMS:
        problems.append(f"ingredients sum to {total}g, not {BATCH_GRAMS}g")
    lowered = text.lower()
    for note in PUBLIC_NOTES:
        if note not in lowered:
            problems.append(f"public note missing: {note}")
    for required in ("macerate", "cure", "patch-test"):
        if required not in lowered:
            problems.append(f"required step missing: {required}")
    if problems:
        sys.exit("invalid entry: " + "; ".join(problems))
    text.encode("utf-8")  # raises if not encodable


def emit(text: str, destination: Path = DESTINATION) -> None:
    """Write the validated recipe exactly as-is, no trailing newline."""
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(text, encoding="utf-8", newline="")


def main() -> None:
    text = render()
    check(text)
    emit(text)


if __name__ == "__main__":
    main()

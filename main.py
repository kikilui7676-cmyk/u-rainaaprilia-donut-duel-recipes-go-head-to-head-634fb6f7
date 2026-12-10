"""Write the fluffy donut recipe entry to entry.txt."""

import os
from pathlib import Path

LINES = [
    "FLUFFY DONUTS — 1 KG HIGH-PROTEIN FLOUR (about 40)",
    "Dough: 1,000g high-protein flour, 11g instant yeast, 120g sugar, 40g milk powder, 2 eggs (100g), 500ml lukewarm milk (35°C), 15g salt, 120g soft butter.",
    "Mix flour, yeast, sugar, milk powder, eggs and milk; knead 5 min. Add salt and butter; knead 10–12 min until smooth, elastic, windowpane-thin. Cover, proof 60 min until doubled. Divide into 40 pieces (48g), roll balls, rest 10 min, poke and stretch a hole in each. Proof 30–40 min until puffy, slowly springing back when touched. Fry at 170–175°C, 60–90 sec per side, until golden; drain on a rack.",
    "Vanilla glaze: whisk 200g icing sugar, 3–4 tbsp milk, 1 tsp vanilla. Chocolate glaze: melt 150g dark chocolate, 80ml warm milk, 1 tbsp butter. Dip warm donuts; let set.",
    "No-fail: steady oil heat + no crowding = non-greasy; full but not over-proof = maximum rise; no extra flour + airtight storage = lasting softness. Expect a pillowy, buttery crumb and a pale ring.",
]


def entry_text() -> str:
    """Join the recipe lines in baking order."""
    return "\n".join(LINES)


def main() -> None:
    """Write entry.txt under MAKEFUN_OUTPUT_DIR, else the cwd."""
    target = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or os.getcwd())
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(entry_text() + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()

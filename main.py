"""Donut Duel entry: tangzhong donuts with two glazes.

Writes the recipe, byte-for-byte identical on every run, to
$MAKEFUN_OUTPUT_DIR/entry.txt (current directory if unset).
"""

import os

ENTRY = """PILLOW TANGZHONG DONUTS, TWO GLAZES — makes 12 rings + holes
Tangzhong: 25g bread flour + 125g whole milk.
Dough: 325g bread flour, 45g sugar, 6g fine salt, 7g instant yeast, 1 large egg (50g, room temp), 60g whole milk, 40g soft unsalted butter, 1 tsp vanilla.
Vanilla glaze (6): 90g icing sugar, 18g milk, 1/2 tsp vanilla, pinch of salt.
Chocolate glaze (6): 80g icing sugar, 15g cocoa, 22g milk, 10g melted butter, pinch of salt.
Plus 1.5L neutral oil for frying.
1) Whisk tangzhong in a small pan over medium heat 2-3 min to a thick paste that leaves trails. Cool 10 min to lukewarm (under 40C, so it won't kill the yeast).
2) Mix dough flour, sugar, salt, yeast. Add tangzhong, egg, milk, vanilla; knead 3 min, knead in butter, then 6-7 min more until smooth, elastic, slightly tacky. Cover, rise 60-75 min until doubled.
3) Roll on a floured bench to 1.2cm thick. Cut 7.5cm rings with 3cm holes, re-rolling scraps once. On floured parchment squares, cover and proof 30-40 min until puffy; a fingertip dent springs back slowly, leaving a slight mark.
4) Heat oil in a wide heavy pot to 170-175C (a dough scrap sizzles steadily, gold in ~1 min). Fry 3-4 at a time, 60-75 seconds per side, pale gold with a white ring; holes 30 seconds per side. Drain on a rack 2 min; let oil recover between batches.
5) Whisk glazes to a slow ribbon off the spoon. Dip tops of warm (not hot) donuts, twist, let excess drip. Rest 10 min until glossy and just set. Best within 4 hours; sealed leftovers stay pillowy next day."""


def output_path():
    """Entry goes to $MAKEFUN_OUTPUT_DIR, falling back to the cwd."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.getcwd()
    os.makedirs(out_dir, exist_ok=True)
    return os.path.join(out_dir, "entry.txt")


def main():
    # Bytes, not text mode: no platform newline translation, ever.
    with open(output_path(), "wb") as fh:
        fh.write((ENTRY + "\n").encode("utf-8"))


if __name__ == "__main__":
    main()

import os

HEAD = (
    "Pillow Tangzhong Donuts, Vanilla Glaze (12)\n"
    "Tangzhong: whisk 20g bread flour + 100ml milk over medium heat to 65C/149F, "
    "thick like pudding, 3-4 min; cool 5 min. This paste keeps donuts cloud-soft for days.\n"
)
DOUGH = (
    "Dough: 300g bread flour, 40g sugar, 5g instant yeast, 5g salt, "
    "120ml warm milk (38C/100F), 1 egg (50g), 40g soft butter, all the tangzhong. "
    "Knead 10-12 min until smooth, elastic, slightly tacky. Cover, proof 60 min until doubled.\n"
    "Roll on floured surface 1.5cm thick. Cut 8cm rings with 3cm holes. "
    "On floured parchment squares, cover, proof 30-40 min until puffy and light.\n"
)
FRY = (
    "Heat 1L neutral oil to 175C/350F in a heavy pot. Fry 3-4 at a time "
    "(crowding drops heat, donuts turn greasy), 60-75 seconds per side, "
    "deep golden with a pale ring in the middle. Drain on rack 5 min.\n"
)
GLAZE = (
    "Glaze: whisk 200g powdered sugar, 60ml milk, 5ml vanilla, pinch salt, "
    "pourable like honey. Dip warm, not hot, donuts; drip off excess, "
    "set 10 min till glossy. Crisp shell, pillowy crumb, vanilla shine."
)


def main():
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    text = HEAD + DOUGH + FRY + GLAZE
    assert 950 <= len(text) <= 990, len(text)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()

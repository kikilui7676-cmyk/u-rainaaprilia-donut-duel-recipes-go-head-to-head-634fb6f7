import os
from pathlib import Path

LINES = [
    "Brown-Butter Miso Caramel Donuts (10)",
    "1 Tangzhong: whisk 20g bread flour+100g milk; cook stirring to 65C/149F, paste-thick; cool 10min.",
    "2 Brown 50g butter till amber flecks smell nutty; cool.",
    "3 Dough: 300g bread flour,40g sugar,7g instant yeast,5g salt,1 egg(50g),80g milk at 35C,tangzhong. Knead 5min; add brown butter spoon by spoon; knead 7-9min to smooth windowpane. Dough starts sticky; do not add flour. Proof covered at 24-26C 60-75min, doubled.",
    "4 Roll 1.5cm thick; cut ten 8cm rings,3cm holes; re-roll scraps once. On floured parchment, proof 30-40min till puffy; dent springs back slowly.",
    "5 Heat 1L neutral oil to 175C/350F. Fry 2-3 at once 60-75sec/side, deep gold; drain 2min. Hold 170-180C: cooler=greasy, hotter=dark outside, raw centre.",
    "6 Glaze: melt 80g sugar dry ~4min to amber; off heat whisk in 40g warm cream (bubbles hard),20g butter,12g white miso,1g salt. Dip warm tops, scatter 10g toasted sesame. Salty-sweet, nutty, pillowy; best within 2h.",
]


def main() -> None:
    out = Path(os.environ["MAKEFUN_OUTPUT_DIR"])
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text("\n".join(LINES), encoding="utf-8")


if __name__ == "__main__":
    main()

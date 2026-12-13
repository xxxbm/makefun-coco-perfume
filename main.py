"""Coco Mademoiselle-inspired DIY perfume recipe. Writes entry.txt."""
from pathlib import Path

TEXT = """\
A bright-rose perfume in the spirit of Coco Mademoiselle (original blend)

You need: a 10 ml amber spray bottle, a small glass dish, perfumer's alcohol
(or 190-proof vodka), and essential/fragrance oils: bergamot, sweet orange,
rose, jasmine, lychee (fragrance oil), patchouli, vetiver, vanilla, white musk.

Blend in the dish, in this order (drops):
1. Base first: patchouli 6, vetiver 2, vanilla 4, white musk 8.
2. Heart: rose 10, jasmine 6, lychee 4.
3. Top last: bergamot 12, sweet orange 8.
Stir, rest 10 minutes, then top up with 8 ml alcohol (about 20% perfume
strength). Cap and macerate in a dark cupboard for 2 weeks, shaking gently
every other day; the citrus will soften into the rose.

Wear: one spray on each wrist and one behind each ear, never rubbed in —
rubbing crushes the citrus opening. It opens
sparkling orange-bergamot, blooms rose-jasmine, and dries to a clean
patchouli-musk. Store away from sunlight; patch-test first, and skip the
citrus if your skin is sun-sensitive.
"""


def main() -> None:
    for target in (Path("/output/entry.txt"), Path("output/entry.txt")):
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(TEXT, encoding="utf-8")
            break
        except OSError:
            continue
    print(TEXT)


if __name__ == "__main__":
    main()

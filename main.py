#!/usr/bin/env python3
"""Write the Baccarat Rouge 540 inspired-by home recipe entry."""

from pathlib import Path

ENTRY = """Original inspired-by blend (not the commercial formula), 10 ml at 20%.
From a perfumery supplier buy pre-diluted absolutes; pipette into amber glass, base first: amberwood/woody-amber accord 0.70 ml, ambroxan 10% 0.40, fir balsam absolute 10% 0.20, Atlas cedar 0.15, ambergris accord 0.08, ethyl maltol 10% (sugar-cane sweetness) 0.10, oakmoss absolute 10% 0.02; then jasmine absolute 10% 0.20 and saffron tincture 10% 0.15 last. Total concentrate 2.00 ml: the amberwood-ambroxan spine carries it, saffron kept low so it glows leathery, not medicinal.
Cap, roll gently, rest 48 h. Add 8.00 ml perfumer's alcohol (96%), shake, macerate 3-4 weeks cool/dark, shaking daily the first week. Settled when alcohol bite fades and sweet resin, jasmine and dry wood smell as one.
Too sweet? Next batch: ethyl maltol 0.07, cedar +0.03. Saffron sharp? Give it another week. Patch-test; wear 2 sprays on pulse points, don't rub. Store upright, cool and dark, away from flame.
"""


def main() -> None:
    try:
        out = Path("/output/entry.txt")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(ENTRY, encoding="utf-8")
    except OSError:
        out = Path("output/entry.txt")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Write the Baccarat Rouge 540 home-recipe entry (992 chars) deterministically.

Pure stdlib, no network, no randomness: the same text is written to
ENTRY_OUT (or /output/entry.txt) and printed to stdout on every run.
"""
import os
from pathlib import Path

TEXT = "Baccarat Rouge 540, kitchen-counter version (30 ml, inspired-by, not the commercial formula). Buy 10% stocks in perfumer's alcohol: ambroxan, ethyl maltol, jasmine absolute, fir balsam, Evernyl; plus neat Hedione, Iso E Super, Virginia cedarwood, and safranal at 1%. In a glass beaker add in order: Iso E Super 1.8 ml (amberwood body), Hedione 1.5 ml (airy jasmine), ambroxan stock 1.2 ml (ambergris glow), ethyl maltol stock 0.9 ml (sugar-cane sweetness), jasmine stock 0.3 ml, fir balsam stock 0.15 ml, cedarwood 0.09 ml, Evernyl stock 0.03 ml (oakmoss shade), safranal 1% 0.03 ml last (saffron spark; more turns medicinal). That is 6.0 ml; top with 24.0 ml perfumer's alcohol for 30.0 ml at 20% blend. Swirl, funnel into a dark spray bottle, rest 14 days, shaking on days 1, 7 and 14; it is settled when the alcohol bite is gone and sweetness sits behind the amber. Patch-test inside the elbow; 2 sprays (neck, wrist) last 8-10 hours. About $9 vs $325; store cool, dark, use within a year."


def main() -> None:
    out = Path(os.environ.get("ENTRY_OUT") or "/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(TEXT, encoding="utf-8")
    print(TEXT)


if __name__ == "__main__":
    main()

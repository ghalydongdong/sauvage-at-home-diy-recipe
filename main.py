#!/usr/bin/env python3
"""Entry for make.fun's "Sauvage at Home: One DIY Recipe".

Writes one short DIY recipe that rebuilds the Dior Sauvage scent at home
from its public notes to /output/entry.txt. Total length is inside the
brief's 1-1000 character limit.
"""

import os

ENTRY = (
    "Sauvage at Home — 10 mL EDT (~10%): bergamot 0.4 mL, lavender 0.3 mL, "
    "Sichuan pepper CO2 0.15 mL, star anise 0.1 mL, ambroxan 0.05 g, vanilla "
    "absolute 0.1 mL, perfumer's alcohol to 10 mL. Measure with a 1 mL syringe. "
    "Dissolve ambroxan and "
    "vanilla in the alcohol first, then add lavender, star anise and pepper, "
    "bergamot last. Shake, macerate 14 days in dark glass in a cool place, "
    "shaking daily, then filter. Patch-test on skin for 24 hours before use. "
    "Alcohol is flammable — no flames, ventilate well, store dark and cool "
    "away from children and pets, and avoid sun for 12 hours after wearing "
    "because bergamot is phototoxic."
)


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()

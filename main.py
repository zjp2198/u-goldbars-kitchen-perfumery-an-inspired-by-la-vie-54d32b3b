#!/usr/bin/env python3
"""Write the Kitchen Perfumery entry text.

Deterministic, standard library only. Writes to /output/entry.txt by
default, or to the path given as the first argument.
"""

ENTRY = """Sweet Iris, Kitchen-Batch — inspired by La Vie Est Belle (30.0g)
Bright pear-blackcurrant over powdery iris, settling into warm praline-vanilla.
Oils — Top: blackcurrant 0.3g, pear 0.6g. Heart: iris 0.6g, jasmine 0.9g, orange blossom 0.6g. Base: praline 1.2g, vanilla 0.9g, patchouli 0.3g, tonka bean 0.6g. Carrier: perfumer's alcohol 24.0g. Total 30.0g.
"""
ENTRY += """Method: 1) Tare a clean glass bottle on a 0.1g kitchen scale. 2) Weigh in base oils first, then heart, then top, taring between each. 3) Add alcohol, cap tightly, shake 1 minute until clear. 4) Macerate 14 days in a dark, cool cupboard, shaking every few days, then decant into a spray bottle.
Patch test: dab a drop on your inner wrist, wait 24 hours, and wear it only if no redness or itching appears.
"""


def main():
    import os
    import sys

    path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(os.path.abspath(path))
    os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()

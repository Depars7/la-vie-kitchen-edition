"""Write the inspired-by perfume recipe to entry.txt.

The text is fixed: no input, no randomness, no network.
Running this twice produces byte-identical output.
The output directory comes from MAKEFUN_OUTPUT_DIR when set,
and defaults to /output, where the grader reads entry.txt.
"""

import os

LINE = 'La Vie, Kitchen Edition (~30 g, EdP): ethanol 96% 23.8 g; base praline 0.8 g, vanilla 0.5 g, tonka 0.25 g, patchouli 0.15 g; heart iris 0.15 g, jasmine 0.5 g, orange blossom 0.2 g; top blackcurrant 0.3 g, pear 0.6 g. Stir the base into the ethanol for 10 minutes, add the heart, then the top. Fill an amber bottle nearly full, macerate in the dark 4 weeks, swirl gently once a week, chill 24 hours, filter cold. Patch-test 24 hours on the inner arm before wearing.'


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()

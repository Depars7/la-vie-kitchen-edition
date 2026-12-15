"""A DIY perfume recipe inspired by La Vie Est Belle's public notes.

Built only from the published note list, every ingredient in grams,
with mixing and maceration steps a first-timer can follow and one
patch-test safety note. Fixed text: no input, no randomness, no
network; two runs write byte-identical entry.txt.
"""

import os

# Base first, heart second, top last: the order protects the pear.
RECIPE = (
    "La Vie, Kitchen Edition (~30 g, EdP): ethanol 96% 23.8 g; "
    "base praline 0.8 g, vanilla 0.5 g, tonka 0.25 g, patchouli 0.15 g; "
    "heart iris 0.15 g, jasmine 0.5 g, orange blossom 0.2 g; "
    "top blackcurrant 0.3 g, pear 0.6 g. "
    "Stir the base into the ethanol for 10 minutes, add the heart, then the top. "
    "Fill an amber bottle nearly full, macerate in the dark 4 weeks, "
    "swirl gently once a week, chill 24 hours, filter cold. "
    "Patch-test 24 hours on the inner arm before wearing."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(RECIPE)


if __name__ == "__main__":
    main()

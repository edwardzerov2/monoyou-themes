"""Validate the MonoYou btop palette files and monochromatic gradients."""
import argparse
from pathlib import Path
import re

from generate import ROOT, MODES, FAMILIES, GRADIENTS, load_palette



def read(path):
    pairs = re.findall(r'^theme\[(\w+)\]="(#[0-9A-Fa-f]{6})"$', path.read_text(), re.M)
    assert len(pairs) == len(dict(pairs)) == 48, path
    return dict(pairs)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("palettes", type=Path)
    args = parser.parse_args()
    for mode, folder in MODES.items():
        for family in FAMILIES:
            prefix = f"monoyou-{mode}-{family}"
            mono = read(ROOT/"monochromatic"/(prefix+".theme"))
            palette = load_palette(args.palettes, folder, family)
            assert mono["main_bg"] == palette["colors"]["base"]
            for graph in GRADIENTS:
                for suffix, step in (("start", 1), ("mid", 4), ("end", 6)):
                    assert mono[f"{graph}_{suffix}"] == palette["grayscale"][f"step{step}"]
    print("18 btop themes validated, 48 color keys each.")


if __name__ == "__main__":
    main()

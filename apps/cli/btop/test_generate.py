"""Validate the MonoYou btop palette files and semantic anchors."""
import argparse
from pathlib import Path
import re

from generate import ROOT, MODES, FAMILIES, GRADIENTS, METRIC_FAMILIES, load_palette, load_semantic

ANSI_BY_FAMILY = {"crimson": 1, "pine": 2, "amber": 3, "cobalt": 4, "amethyst": 5, "lagoon": 6}


def read(path):
    pairs = re.findall(r'^theme\[(\w+)\]="(#[0-9A-Fa-f]{6})"$', path.read_text(), re.M)
    assert len(pairs) == len(dict(pairs)) == 48, path
    return dict(pairs)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("palettes", type=Path)
    args = parser.parse_args()
    graphs = {f"{graph}_{suffix}" for graph in GRADIENTS for suffix in ("start", "mid", "end")}
    for mode, folder in MODES.items():
        sem = load_semantic(args.palettes, mode, folder)
        for family in FAMILIES:
            prefix = f"monoyou-{mode}-{family}"
            mono = read(ROOT/"monochromatic"/(prefix+".theme"))
            semantic = read(ROOT/"semantic"/(prefix+"-semantic.theme"))
            palette = load_palette(args.palettes, folder, family)
            assert mono.keys() == semantic.keys()
            assert all(mono[key] == semantic[key] for key in mono.keys()-graphs)
            assert semantic["main_bg"] == palette["colors"]["base"]
            for graph in GRADIENTS:
                for suffix, step in (("start", 1), ("mid", 4), ("end", 6)):
                    assert mono[f"{graph}_{suffix}"] == palette["grayscale"][f"step{step}"]
            for graph in ("temp", "cpu", "process"):
                assert semantic[f"{graph}_start"] == sem[4 if graph == "temp" else 2][0]
                assert semantic[f"{graph}_mid"] == sem[3][0]
                assert semantic[f"{graph}_end"] == sem[1][0]
            for graph, family in METRIC_FAMILIES.items():
                assert semantic[f"{graph}_mid"] == sem[ANSI_BY_FAMILY[family]][0]
                steps = (3, 5, 6) if mode == "helius" else (2, 4, 6)
                ramp = load_palette(args.palettes, folder, family)["grayscale"]
                assert [semantic[f"{graph}_{suffix}"] for suffix in ("start", "mid", "end")] == [ramp[f"step{step}"] for step in steps]
    print("36 btop themes validated, 48 color keys each.")


if __name__ == "__main__":
    main()

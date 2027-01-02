#!/usr/bin/env python3
"""Generate monochromatic and semantic btop themes from MonoYou 2.x palettes."""

import argparse
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parents[1] / "terminals"))
from konsole.generate import FAMILIES, MODES, load_palette, load_semantic

VARIANTS = ("monochromatic", "semantic")
# Retain btop's usual semantic associations for memory and network meters.
METRIC_FAMILIES = {"free": "pine", "cached": "lagoon", "available": "amber",
                   "used": "crimson", "download": "cobalt", "upload": "amethyst"}
GRADIENTS = ("temp", "cpu", "free", "cached", "available", "used", "download", "upload", "process")


def roles(palette, mode, semantic=None, ramps=None):
    c, g = palette["colors"], palette["grayscale"]
    selection_fg = c["island1"] if mode == "helius" else c["text"]
    result = {
        "main_bg": c["base"],
        "main_fg": c["text"],
        "title": c["text"],
        "hi_fg": c["subtext"],
        "selected_bg": c["accent"],
        "selected_fg": selection_fg,
        "inactive_fg": c["accent"],
        "graph_text": c["subtext"],
        "meter_bg": c["accent"],
        "proc_misc": c["subtext"],
        "cpu_box": c["accent"],
        "mem_box": c["accent"],
        "net_box": c["accent"],
        "proc_box": c["accent"],
        "div_line": c["overlay2"],
    }
    for graph in GRADIENTS:
        for suffix, step in (("start", 1), ("mid", 4), ("end", 6)):
            result[f"{graph}_{suffix}"] = g[f"step{step}"]
    if semantic is not None:
        # A temperature starts cool (blue); CPU and process load start green.
        # Amber indicates medium load and Crimson indicates high load.
        for graph in ("temp", "cpu", "process"):
            first = 4 if graph == "temp" else 2
            for suffix, ansi in (("start", first), ("mid", 3), ("end", 1)):
                result[f"{graph}_{suffix}"] = semantic[ansi][0]
        for graph, family in METRIC_FAMILIES.items():
            for suffix, color in zip(("start", "mid", "end"), ramps[family]):
                result[f"{graph}_{suffix}"] = color
    follow_bg = g["step5"] if mode == "helius" else c["overlay2"]
    result.update({
        "proc_pause_bg": g["step6"] if mode == "helius" else c["accent"],
        "proc_follow_bg": follow_bg,
        "proc_banner_bg": c["accent"] if mode == "helius" else c["overlay1"],
        "proc_banner_fg": selection_fg,
        "followed_bg": follow_bg,
        "followed_fg": selection_fg,
    })
    for key, value in result.items():
        if not isinstance(value, str) or not re.fullmatch(r"#[0-9a-fA-F]{6}", value):
            raise ValueError(f"Invalid palette color: {key}={value!r}")
    return result


def render(palette, mode, family, semantic=None, ramps=None):
    colors = roles(palette, mode, semantic, ramps)
    sections = [
        ("Interface", list(colors)[:15]),
        ("Graphs and meters (semantic gradients)" if semantic is not None else "Graphs and meters (steps 1, 4, 6)", [f"{graph}_{suffix}" for graph in GRADIENTS for suffix in ("start", "mid", "end")]),
        ("Process pause and follow states", list(colors)[-6:]),
    ]
    label = " Semantic" if semantic is not None else ""
    blocks = [f"# MonoYou {mode.title()} {family.title()}{label} for btop"]
    for title, keys in sections:
        blocks.append(f"# {title}\n" + "\n".join(f'theme[{key}]="{colors[key]}"' for key in keys))
    return "\n\n".join(blocks) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("palettes", type=Path, help="Path to monoyou/palettes")
    parser.add_argument("--variant", choices=("all", *VARIANTS), default="all")
    parser.add_argument("--output", type=Path, default=ROOT)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    generated = {}
    variants = VARIANTS if args.variant == "all" else (args.variant,)
    for mode, folder in MODES.items():
        for variant in variants:
            semantic = load_semantic(args.palettes, mode, folder) if variant == "semantic" else None
            ramps = {}
            if semantic is not None:
                steps = (3, 5, 6) if mode == "helius" else (2, 4, 6)
                for family in METRIC_FAMILIES.values():
                    grayscale = load_palette(args.palettes, folder, family)["grayscale"]
                    ramps[family] = tuple(grayscale[f"step{step}"] for step in steps)
            for family in FAMILIES:
                palette = load_palette(args.palettes, folder, family)
                suffix = "-semantic" if semantic is not None else ""
                generated[Path(variant)/f"monoyou-{mode}-{family}{suffix}.theme"] = render(
                    palette, mode, family, semantic, ramps)
    if args.check:
        for name, content in generated.items():
            if (args.output / name).read_text() != content:
                parser.error(f"Theme out of date: {name}")
    else:
        for name, content in generated.items():
            target = args.output / name
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(content)
    print(f"{len(generated)} btop themes {'verified' if args.check else 'generated'}.")


if __name__ == "__main__":
    main()

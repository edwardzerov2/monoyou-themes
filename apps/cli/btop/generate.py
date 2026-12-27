#!/usr/bin/env python3
"""Generate monochromatic btop themes from MonoYou 2.x palettes."""

import argparse
from pathlib import Path
import re

import yaml

ROOT = Path(__file__).resolve().parent
MODES = {"helius": "helius", "luna": "Luna"}
FAMILIES = ("amber", "amethyst", "cobalt", "copper", "crimson", "lagoon", "pine", "rose", "slate")
GRADIENTS = ("temp", "cpu", "free", "cached", "available", "used", "download", "upload", "process")


def roles(palette, mode):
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


def render(palette, mode, family):
    colors = roles(palette, mode)
    sections = [
        ("Interface", list(colors)[:15]),
        ("Graphs and meters (steps 1, 4, 6)", [f"{graph}_{suffix}" for graph in GRADIENTS for suffix in ("start", "mid", "end")]),
        ("Process pause and follow states", list(colors)[-6:]),
    ]
    blocks = [f"# MonoYou {mode.title()} {family.title()} for btop"]
    for title, keys in sections:
        blocks.append(f"# {title}\n" + "\n".join(f'theme[{key}]="{colors[key]}"' for key in keys))
    return "\n\n".join(blocks) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("palettes", type=Path, help="Path to monoyou-colors/palettes")
    parser.add_argument("--output", type=Path, default=ROOT)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    generated = {}
    for mode, folder in MODES.items():
        for family in FAMILIES:
            palette = yaml.safe_load((args.palettes / folder / f"{family}.yaml").read_text())
            if palette["variant"] != family:
                raise ValueError(f"Unexpected palette family: {palette['variant']}")
            generated[f"monoyou-{mode}-{family}.theme"] = render(palette, mode, family)
    if args.check:
        for name, content in generated.items():
            if (args.output / name).read_text() != content:
                parser.error(f"Theme out of date: {name}")
    else:
        args.output.mkdir(parents=True, exist_ok=True)
        for name, content in generated.items():
            (args.output / name).write_text(content)
    print(f"{len(generated)} btop themes {'verified' if args.check else 'generated'}.")


if __name__ == "__main__":
    main()

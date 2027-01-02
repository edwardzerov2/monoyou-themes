#!/usr/bin/env python3
"""Generate monochromatic and semantic Konsole schemes from the MonoYou 2.x YAML palettes."""

import argparse
from pathlib import Path
import re

import yaml

ROOT = Path(__file__).resolve().parent
MODES = {"helius": "helius", "luna": "Luna"}
FAMILIES = ("amber", "amethyst", "cobalt", "copper", "crimson", "lagoon", "pine", "rose", "slate")



def rgb(hex_color):
    if not isinstance(hex_color, str) or not re.fullmatch(r"#[0-9a-fA-F]{6}", hex_color):
        raise ValueError(f"Invalid palette color: {hex_color!r}")
    return ",".join(str(int(hex_color[i:i+2], 16)) for i in (1, 3, 5))


def hex_roles(palette, mode, semantic=None):
    c = palette["colors"]
    g = palette["grayscale"]
    result = {
        "Background": c["base"],
        "BackgroundFaint": c["base"],
        "BackgroundIntense": c["base"],
        "Foreground": c["text"],
        "ForegroundFaint": c["subtext"],
        "ForegroundIntense": c["text"],
        "Color0": c["accent"],
        "Color0Faint": c["overlay2"],
        "Color0Intense": c["subtext"],
        "Color7": c["subtext"],
        "Color7Faint": g["step2"],
        "Color7Intense": c["text"],
        "SelectionBackground": c["accent"],
        "SelectionForeground": c["island1"] if mode == "helius" else c["text"],
    }
    for number in range(1, 7):
        if semantic is not None:
            normal, faint = semantic[number]
            result[f"Color{number}"] = normal
            result[f"Color{number}Faint"] = faint
            result[f"Color{number}Intense"] = normal
            continue
        result[f"Color{number}"] = g[f"step{number}"]
        result[f"Color{number}Faint"] = g[f"step{max(1, number-1)}"]
        result[f"Color{number}Intense"] = g[f"step{min(6, number+1)}"]
    return result


def roles(palette, mode, semantic=None):
    return {section: rgb(color) for section, color in hex_roles(palette, mode, semantic).items()}


def render(palette, mode, family, semantic=None):
    colors = roles(palette, mode, semantic)
    label = " [Semantic]" if semantic is not None else ""
    order = ["Background", "BackgroundFaint", "BackgroundIntense"]
    for number in range(8):
        order.extend(f"Color{number}{suffix}" for suffix in ("", "Faint", "Intense"))
    order.extend(("Foreground", "ForegroundFaint", "ForegroundIntense"))
    blocks = [f"[{section}]\nColor={colors[section]}" for section in order]
    blocks.append(f"""[General]
Anchor=0.5,0.5
Blur=false
ColorRandomization=false
Description=MonoYou {mode.title()} {family.title()}{label}
FillStyle=Tile
Opacity=1
Wallpaper=
WallpaperFlipType=NoFlip
WallpaperOpacity=1""")
    blocks.extend(f"[{section}]\nColor={colors[section]}" for section in ("SelectionBackground", "SelectionForeground"))
    return "\n\n".join(blocks) + "\n"


def load_palette(root, folder, family):
    palette = yaml.safe_load((root / folder / f"{family}.yaml").read_text())
    if palette["variant"] != family:
        raise ValueError(f"Unexpected palette family: {palette['variant']}")
    return palette


def load_semantic(root, mode, folder):
    reference = yaml.safe_load((root / "semantic.yaml").read_text())
    step = reference["step"][mode]
    if not isinstance(step, str) or not re.fullmatch(r"step[1-6]", step):
        raise ValueError(f"Invalid semantic step for {mode}: {step}")
    faint_step = f"step{max(1, int(step[-1]) - 1)}"
    colors = {}
    for entry in reference["colors"].values():
        number = entry["ansi"]
        family = entry["family"]
        if number in colors or family not in FAMILIES:
            raise ValueError(f"Invalid semantic ANSI entry: {entry}")
        shades = load_palette(root, folder, family)["grayscale"]
        if entry[mode].upper() != shades[step].upper():
            raise ValueError(f"Outdated semantic reference: {mode}/{family}")
        colors[number] = (shades[step], shades[faint_step])
    if set(colors) != set(range(1, 7)):
        raise ValueError("Semantic palette must define ANSI colors 1–6")
    return colors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("palettes", type=Path, help="Path to monoyou/palettes")
    parser.add_argument("--variant", choices=("monochromatic", "semantic"), default="monochromatic")
    parser.add_argument("--output", type=Path, help="Override the selected variant directory")
    parser.add_argument("--check", action="store_true", help="Check existing schemes against the palettes.")
    args = parser.parse_args()
    output = args.output or ROOT / args.variant
    generated = {}
    for mode, folder in MODES.items():
        semantic = load_semantic(args.palettes, mode, folder) if args.variant == "semantic" else None
        suffix = "-semantic" if semantic is not None else ""
        for family in FAMILIES:
            palette = load_palette(args.palettes, folder, family)
            name = f"monoyou-{mode}-{family}{suffix}.colorscheme"
            generated[name] = render(palette, mode, family, semantic)
    if args.check:
        for name, content in generated.items():
            if (output / name).read_text() != content:
                parser.error(f"Scheme out of date: {name}")
    else:
        output.mkdir(parents=True, exist_ok=True)
        for name, content in generated.items():
            (output / name).write_text(content)
    print(f"{len(generated)} Konsole schemes {'verified' if args.check else 'generated'}.")


if __name__ == "__main__":
    main()

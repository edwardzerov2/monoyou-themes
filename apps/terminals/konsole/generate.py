#!/usr/bin/env python3
"""Generate monochromatic Konsole schemes from the MonoYou 2.x YAML palettes."""

import argparse
from pathlib import Path
import re

import yaml

ROOT = Path(__file__).resolve().parent
MODES = {"helius": "helius", "luna": "Luna"}
FAMILIES = ("amber", "amethyst", "cobalt", "copper", "crimson", "lagoon", "pine", "rose", "slate")
TEMPLATE = ROOT / "monoyou-neutral.colorscheme"


def rgb(hex_color):
    if not isinstance(hex_color, str) or not re.fullmatch(r"#[0-9a-fA-F]{6}", hex_color):
        raise ValueError(f"Invalid palette color: {hex_color!r}")
    return ",".join(str(int(hex_color[i:i+2], 16)) for i in (1, 3, 5))


def roles(palette, mode):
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
        result[f"Color{number}"] = g[f"step{number}"]
        result[f"Color{number}Faint"] = g[f"step{max(1, number-1)}"]
        result[f"Color{number}Intense"] = g[f"step{min(6, number+1)}"]
    return {section: rgb(color) for section, color in result.items()}


def render(template, palette, mode, family):
    colors = roles(palette, mode)
    seen = set()
    section = None
    output = []
    for line in template.splitlines():
        if line.startswith("[") and line.endswith("]"):
            section = line[1:-1]
        elif line.startswith("Color="):
            if section in seen:
                raise ValueError(f"Duplicate color section: {section}")
            seen.add(section)
            line = f"Color={colors[section]}"
        elif section == "General" and line.startswith("Description="):
            line = f"Description=MonoYou {mode.title()} {family.title()}"
        output.append(line)
    if seen != set(colors):
        raise ValueError(f"Template is missing sections: {set(colors) - seen}")
    return "\n".join(output) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("palettes", type=Path, help="Path to monoyou-colors/palettes")
    parser.add_argument("--output", type=Path, default=ROOT)
    parser.add_argument("--check", action="store_true", help="Check existing schemes against the palettes.")
    args = parser.parse_args()
    template = TEMPLATE.read_text()
    generated = {}
    for mode, folder in MODES.items():
        for family in FAMILIES:
            palette = yaml.safe_load((args.palettes / folder / f"{family}.yaml").read_text())
            if palette["variant"] != family:
                raise ValueError(f"Unexpected palette family: {palette['variant']}")
            name = f"monoyou-{mode}-{family}.colorscheme"
            generated[name] = render(template, palette, mode, family)
    if args.check:
        for name, content in generated.items():
            if (args.output / name).read_text() != content:
                parser.error(f"Scheme out of date: {name}")
    else:
        args.output.mkdir(parents=True, exist_ok=True)
        for name, content in generated.items():
            (args.output / name).write_text(content)
    print(f"{len(generated)} Konsole schemes {'verified' if args.check else 'generated'}.")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Generate native terminal themes from MonoYou's canonical palette reference."""

import argparse
from pathlib import Path

from konsole.generate import FAMILIES, MODES, hex_roles, load_palette, load_semantic, rgb

ROOT = Path(__file__).resolve().parent
TERMINALS = {"alacritty": ".toml", "foot": ".ini", "ghostty": "", "kitty": ".conf"}
ANSI = ("black", "red", "green", "yellow", "blue", "magenta", "cyan", "white")
VARIANTS = ("monochromatic", "semantic")


def color_values(palette, mode, semantic):
    roles = hex_roles(palette, mode, semantic)
    values = {
        "background": roles["Background"],
        "foreground": roles["Foreground"],
        "dim_foreground": roles["ForegroundFaint"],
        "cursor": roles["Foreground"],
        "cursor_text": palette["colors"]["island1"],
        "selection_bg": roles["SelectionBackground"],
        "selection_fg": roles["SelectionForeground"],
        "normal": tuple(roles[f"Color{i}"] for i in range(8)),
        "bright": tuple(roles[f"Color{i}Intense"] for i in range(8)),
        "dim": tuple(roles[f"Color{i}Faint"] for i in range(8)),
    }
    for value in values.values():
        for hex_color in value if isinstance(value, tuple) else (value,):
            rgb(hex_color)
    return values


def render_alacritty(v, name, mode):
    lines = [
        f"# {name}", "", "[colors.primary]",
        f'background = "{v["background"]}"', f'foreground = "{v["foreground"]}"',
        f'dim_foreground = "{v["dim_foreground"]}"', "",
        "[colors.cursor]", f'text = "{v["cursor_text"]}"', f'cursor = "{v["cursor"]}"', "",
        "[colors.selection]", f'text = "{v["selection_fg"]}"',
        f'background = "{v["selection_bg"]}"',
    ]
    for key in ("normal", "bright", "dim"):
        lines += ["", f"[colors.{key}]"]
        lines += [f'{ansi} = "{color}"' for ansi, color in zip(ANSI, v[key])]
    return "\n".join(lines) + "\n"


def render_foot(v, name, mode):
    theme = "light" if mode == "helius" else "dark"
    strip = lambda color: color.removeprefix("#")
    lines = [
        f"# {name}", "", "[main]", f"initial-color-theme={theme}", "",
        f"[colors-{theme}]", f'background={strip(v["background"])}',
        f'foreground={strip(v["foreground"])}', f'selection-background={strip(v["selection_bg"])}',
        f'selection-foreground={strip(v["selection_fg"])}',
        f'cursor={strip(v["cursor_text"])} {strip(v["cursor"])}',
    ]
    for source, target in (("normal", "regular"), ("bright", "bright"), ("dim", "dim")):
        lines.extend(f"{target}{i}={strip(color)}" for i, color in enumerate(v[source]))
    return "\n".join(lines) + "\n"


def render_ghostty(v, name, mode):
    lines = [f"# {name}", ""]
    for key, val in (
        ("background", "background"), ("foreground", "foreground"),
        ("cursor-color", "cursor"), ("cursor-text", "cursor_text"),
        ("selection-background", "selection_bg"), ("selection-foreground", "selection_fg"),
    ):
        lines.append(f"{key} = {v[val]}")
    lines.append("")
    lines.extend(f"palette = {i}={color}" for i, color in enumerate(v["normal"] + v["bright"]))
    return "\n".join(lines) + "\n"


def render_kitty(v, name, mode):
    lines = [f"# name: {name}", ""]
    for key, val in (
        ("background", "background"), ("foreground", "foreground"),
        ("cursor", "cursor"), ("cursor_text_color", "cursor_text"),
        ("selection_background", "selection_bg"), ("selection_foreground", "selection_fg"),
    ):
        lines.append(f"{key} {v[val]}")
    lines.extend(f"color{i} {color}" for i, color in enumerate(v["normal"] + v["bright"]))
    return "\n".join(lines) + "\n"


RENDERERS = {"alacritty": render_alacritty, "foot": render_foot, "ghostty": render_ghostty, "kitty": render_kitty}


def generate(palettes, terminals, variants):
    for mode, folder in MODES.items():
        for variant in variants:
            semantic = load_semantic(palettes, mode, folder) if variant == "semantic" else None
            suffix = "-semantic" if semantic is not None else ""
            for family in FAMILIES:
                palette = load_palette(palettes, folder, family)
                values = color_values(palette, mode, semantic)
                name = f"MonoYou {mode.title()} {family.title()}" + (" Semantic" if semantic is not None else "")
                for terminal in terminals:
                    filename = f"monoyou-{mode}-{family}{suffix}{TERMINALS[terminal]}"
                    yield Path(terminal) / variant / filename, RENDERERS[terminal](values, name, mode)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("palettes", type=Path, help="Path to monoyou/palettes")
    parser.add_argument("--terminal", choices=("all", *TERMINALS), default="all")
    parser.add_argument("--variant", choices=("all", *VARIANTS), default="all")
    parser.add_argument("--output", type=Path, default=ROOT, help="Override terminal output root")
    parser.add_argument("--check", action="store_true", help="Verify generated themes")
    args = parser.parse_args()
    terminals = TERMINALS if args.terminal == "all" else (args.terminal,)
    variants = VARIANTS if args.variant == "all" else (args.variant,)
    generated = dict(generate(args.palettes, terminals, variants))
    for filename, content in generated.items():
        path = args.output / filename
        if args.check:
            if not path.is_file() or path.read_text() != content:
                parser.error(f"Theme out of date: {filename}")
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(content)
    print(f"{len(generated)} terminal themes {'verified' if args.check else 'generated'}.")


if __name__ == "__main__":
    main()

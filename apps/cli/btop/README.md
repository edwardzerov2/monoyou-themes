# btop

18 monochromatic themes covering the nine Helius and Luna color families.

## Installation

From this directory, copy the themes:

```bash
mkdir -p "${XDG_CONFIG_HOME:-$HOME/.config}/btop/themes"
cp monochromatic/*.theme "${XDG_CONFIG_HOME:-$HOME/.config}/btop/themes/"
```

Choose your preferred MonoYou theme in btop's Options menu. Enable the theme background to use the palette's base color.

## Color mapping

The themes use the original Neutral interface mapping:

- Background: `base`; text and titles: `text`; shortcuts and graph labels: `subtext`.
- Box outlines, inactive text and empty meters: `accent`; dividers: `overlay2`.
- Selection: `accent` with `text` in Luna or `island1` in Helius.
- Process pause/follow states retain the selected family's shades.

**Monochromatic:** graph and meter gradients use steps 1, 4 and 6 of the selected family.

## Regenerate

With Python 3 and PyYAML installed:

```bash
python3 generate.py /path/to/monoyou/palettes
python3 generate.py /path/to/monoyou/palettes --check
python3 test_generate.py /path/to/monoyou/palettes
```

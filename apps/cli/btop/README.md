# btop

18 monochromatic themes: nine color families in Helius and Luna.

## Installation

From this directory:

```bash
mkdir -p "${XDG_CONFIG_HOME:-$HOME/.config}/btop/themes"
cp monoyou-{helius,luna}-*.theme "${XDG_CONFIG_HOME:-$HOME/.config}/btop/themes/"
```

Choose your preferred MonoYou theme in btop's Options menu. Enable the theme background to use the palette's base color.

## Color mapping

Based on the original Neutral (non-semantic) theme:

- Background: `base`; text and titles: `text`; shortcuts and graph labels: `subtext`.
- Box outlines, inactive text and empty meters: `accent`; dividers: `overlay2`.
- Selection: `accent` with `text` in Luna or `island1` in Helius.
- All graph and meter gradients use `step1`, `step4` and `step6`.
- Process pause and follow states use shades from the same family, without default semantic colors.

## Regenerate

With Python 3 and PyYAML installed:

```bash
python3 generate.py /path/to/monoyou-colors/palettes
python3 generate.py /path/to/monoyou-colors/palettes --check
```

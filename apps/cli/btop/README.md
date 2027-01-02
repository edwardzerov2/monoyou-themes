# btop

36 themes: 18 monochromatic and 18 semantic, covering the nine Helius and Luna color families.

## Installation

From this directory, copy either or both variants:

```bash
mkdir -p "${XDG_CONFIG_HOME:-$HOME/.config}/btop/themes"
cp monochromatic/*.theme semantic/*.theme "${XDG_CONFIG_HOME:-$HOME/.config}/btop/themes/"
```

Choose your preferred MonoYou theme in btop's Options menu. Names ending in `-semantic` have colored graph and meter gradients. Enable the theme background to use the palette's base color.

## Color mapping

Both variants use the original Neutral interface mapping:

- Background: `base`; text and titles: `text`; shortcuts and graph labels: `subtext`.
- Box outlines, inactive text and empty meters: `accent`; dividers: `overlay2`.
- Selection: `accent` with `text` in Luna or `island1` in Helius.
- Process pause/follow states retain the selected family's shades.

**Monochromatic:** graph and meter gradients use steps 1, 4 and 6 of the selected family.

**Semantic:** the [canonical semantic palette](https://github.com/edwardzerov2/monoyou/blob/main/palettes/semantic.yaml) provides reference colors (Helius step5, Luna step4). Temperature progresses from Cobalt to Amber to Crimson. CPU/process load progresses from Pine to Amber to Crimson. Free, cached, available, used, download and upload meters use Pine, Lagoon, Amber, Crimson, Cobalt and Amethyst respectively, with gradients centered on the reference shade.

## Regenerate

With Python 3 and PyYAML installed:

```bash
python3 generate.py /path/to/monoyou/palettes
python3 generate.py /path/to/monoyou/palettes --check
python3 test_generate.py /path/to/monoyou/palettes
```

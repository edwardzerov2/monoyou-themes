# Konsole

36 color schemes: 18 monochromatic and 18 semantic, each available in Helius and Luna across nine color families.

- **Monochromatic:** All ANSI hues follow the chosen palette.
- **Semantic:** ANSI colors 1–6 use distinct color families, while the background and interface colors follow the chosen palette.

## Installation

From this directory:

```bash
mkdir -p "${XDG_DATA_HOME:-$HOME/.local/share}/konsole"
cp monochromatic/*.colorscheme "${XDG_DATA_HOME:-$HOME/.local/share}/konsole/"
# For semantic schemes (or to install both variants):
cp semantic/*.colorscheme "${XDG_DATA_HOME:-$HOME/.local/share}/konsole/"
```

Choose a MonoYou scheme in the Konsole profile's Appearance settings.

## Color mapping

The two variants share the same background, foreground and selection colors.

- Background: `base`; foreground: `text`; faint foreground: `subtext`.
- ANSI 0: `accent`, faint `overlay2`, intense `subtext`.
- ANSI 1–6 (monochromatic): `step1`–`step6` of the selected family, with faint and intense shades shifted one step (clamped at the ends).
- ANSI 1–6 (semantic): Crimson, Pine, Amber, Cobalt, Amethyst and Lagoon from [semantic.yaml](https://github.com/edwardzerov2/monoyou/blob/main/palettes/semantic.yaml). Normal and intense use `step5` in Helius and `step4` in Luna; faint uses the preceding step to reduce contrast.
- ANSI 7: `subtext`, faint `step2`, intense `text`.
- Selection: `accent` with `text` in Luna or `island1` in Helius for readable contrast.

Opacity, wallpaper and other General settings retain the original theme settings.

## Regenerate

With Python 3 and PyYAML installed, pass the local MonoYou Colors palette directory:

```bash
python3 generate.py /path/to/monoyou/palettes
python3 generate.py /path/to/monoyou/palettes --check
python3 generate.py /path/to/monoyou/palettes --variant semantic
python3 generate.py /path/to/monoyou/palettes --variant semantic --check
```

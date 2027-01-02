# Konsole

18 monochromatic color schemes available in Helius and Luna across nine color families.

- **Monochromatic:** All ANSI hues follow the chosen palette.

## Installation

From this directory:

```bash
mkdir -p "${XDG_DATA_HOME:-$HOME/.local/share}/konsole"
cp monochromatic/*.colorscheme "${XDG_DATA_HOME:-$HOME/.local/share}/konsole/"
```

Choose a MonoYou scheme in the Konsole profile's Appearance settings.

## Color mapping

All schemes use the selected family for background, foreground and selection colors.

- Background: `base`; foreground: `text`; faint foreground: `subtext`.
- ANSI 0: `accent`, faint `overlay2`, intense `subtext`.
- ANSI 1–6 (monochromatic): `step1`–`step6` of the selected family, with faint and intense shades shifted one step (clamped at the ends).
- ANSI 7: `subtext`, faint `step2`, intense `text`.
- Selection: `accent` with `text` in Luna or `island1` in Helius for readable contrast.

Opacity, wallpaper and other General settings retain the original theme settings.

## Regenerate

With Python 3 and PyYAML installed, pass the local MonoYou Colors palette directory:

```bash
python3 generate.py /path/to/monoyou/palettes
python3 generate.py /path/to/monoyou/palettes --check
```

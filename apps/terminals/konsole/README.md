# Konsole

18 color schemes in `monochromatic/`: Helius and Luna, each with nine color families.

The `semantic/` directory is reserved for semantic schemes.

## Installation

From this directory:

```bash
mkdir -p "${XDG_DATA_HOME:-$HOME/.local/share}/konsole"
cp monochromatic/monoyou-{helius,luna}-*.colorscheme "${XDG_DATA_HOME:-$HOME/.local/share}/konsole/"
```

Choose a MonoYou scheme in the Konsole profile's Appearance settings.

## Color mapping

The mapping is based on the original Neutral (non-semantic) scheme. All ANSI colors remain monochromatic.

- Background: `base`; foreground: `text`; faint foreground: `subtext`.
- ANSI 0: `accent`, faint `overlay2`, intense `subtext`.
- ANSI 1–6: `step1`–`step6`, with faint and intense shades shifted one step (clamped at the ends).
- ANSI 7: `subtext`, faint `step2`, intense `text`.
- Selection: `accent` with `text` in Luna or `island1` in Helius for readable contrast.

Opacity, wallpaper and other General settings retain the original theme settings.

## Regenerate

With Python 3 and PyYAML installed, pass the local MonoYou Colors palette directory:

```bash
python3 generate.py /path/to/monoyou-colors/palettes
python3 generate.py /path/to/monoyou-colors/palettes --check
```

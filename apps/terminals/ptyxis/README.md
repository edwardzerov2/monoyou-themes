# Ptyxis

36 themes: 18 monochromatic and 18 semantic color schemes for Helius and Luna across nine color families.

- **Monochromatic:** ANSI colors follow the selected family.
- **Semantic:** ANSI colors 1–6 use [MonoYou Semantic](https://github.com/edwardzerov2/monoyou/blob/main/palettes/semantic.yaml), with Helius step5 and Luna step4. The background and foreground follow the selected family.

## Installation

Copy the selected palette to the user palette directory:

```bash
mkdir -p "${XDG_DATA_HOME:-$HOME/.local/share}/org.gnome.Ptyxis/palettes"
cp semantic/monoyou-luna-cobalt-semantic.palette "${XDG_DATA_HOME:-$HOME/.local/share}/org.gnome.Ptyxis/palettes/"
```

For the Flatpak, use `~/.var/app/org.gnome.Ptyxis/data/org.gnome.Ptyxis/palettes/` instead. Open Preferences and select the MonoYou palette for your profile (enable Show All Palettes if necessary). Each file explicitly defines one mode; use Helius for light and Luna for dark. Ptyxis does not expose terminal selection colors or a separate dim palette in this file format.

Choose the file without the `-semantic` suffix for a monochromatic theme.

## Regenerate

From `apps/terminals/`, with Python 3 and PyYAML:

```bash
python3 generate.py /path/to/monoyou/palettes --terminal ptyxis
python3 generate.py /path/to/monoyou/palettes --terminal ptyxis --check
```

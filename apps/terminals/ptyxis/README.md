# Ptyxis

18 monochromatic color schemes for Helius and Luna across nine color families.

- **Monochromatic:** ANSI colors follow the selected family.

## Installation

Copy the selected palette to the user palette directory:

```bash
mkdir -p "${XDG_DATA_HOME:-$HOME/.local/share}/org.gnome.Ptyxis/palettes"
cp monochromatic/monoyou-luna-cobalt.palette "${XDG_DATA_HOME:-$HOME/.local/share}/org.gnome.Ptyxis/palettes/"
```

For the Flatpak, use `~/.var/app/org.gnome.Ptyxis/data/org.gnome.Ptyxis/palettes/` instead. Open Preferences and select the MonoYou palette for your profile (enable Show All Palettes if necessary). Each file explicitly defines one mode; use Helius for light and Luna for dark. Ptyxis does not expose terminal selection colors or a separate dim palette in this file format.

## Regenerate

From `apps/terminals/`, with Python 3 and PyYAML:

```bash
python3 generate.py /path/to/monoyou/palettes --terminal ptyxis
python3 generate.py /path/to/monoyou/palettes --terminal ptyxis --check
```

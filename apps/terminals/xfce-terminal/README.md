# Xfce Terminal

18 monochromatic color schemes for Helius and Luna across nine color families.

- **Monochromatic:** ANSI colors follow the selected family.

## Installation

Copy the chosen theme into Xfce Terminal's user color scheme directory:

```bash
mkdir -p "${XDG_CONFIG_HOME:-$HOME/.config}/xfce4/terminal/colorschemes"
cp monochromatic/monoyou-luna-cobalt.theme "${XDG_CONFIG_HOME:-$HOME/.config}/xfce4/terminal/colorschemes/"
```

Open Xfce Terminal's Preferences, go to Colors and choose the MonoYou preset. The theme defines the 16 ANSI colors, selection and cursor; other terminal preferences remain unchanged.

## Regenerate

From `apps/terminals/`, with Python 3 and PyYAML:

```bash
python3 generate.py /path/to/monoyou/palettes --terminal xfce-terminal
python3 generate.py /path/to/monoyou/palettes --terminal xfce-terminal --check
```

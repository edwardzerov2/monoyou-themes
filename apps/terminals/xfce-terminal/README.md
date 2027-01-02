# Xfce Terminal

36 themes: 18 monochromatic and 18 semantic color schemes for Helius and Luna across nine color families.

- **Monochromatic:** ANSI colors follow the selected family.
- **Semantic:** ANSI colors 1–6 use [MonoYou Semantic](https://github.com/edwardzerov2/monoyou/blob/main/palettes/semantic.yaml), with Helius step5 and Luna step4. The background and foreground follow the selected family.

## Installation

Copy the chosen theme into Xfce Terminal's user color scheme directory:

```bash
mkdir -p "${XDG_CONFIG_HOME:-$HOME/.config}/xfce4/terminal/colorschemes"
cp semantic/monoyou-luna-cobalt-semantic.theme "${XDG_CONFIG_HOME:-$HOME/.config}/xfce4/terminal/colorschemes/"
```

Open Xfce Terminal's Preferences, go to Colors and choose the MonoYou preset. The theme defines the 16 ANSI colors, selection and cursor; other terminal preferences remain unchanged.

Choose the file without the `-semantic` suffix for a monochromatic theme.

## Regenerate

From `apps/terminals/`, with Python 3 and PyYAML:

```bash
python3 generate.py /path/to/monoyou/palettes --terminal xfce-terminal
python3 generate.py /path/to/monoyou/palettes --terminal xfce-terminal --check
```

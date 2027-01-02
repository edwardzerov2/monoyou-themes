# Termux

36 themes: 18 monochromatic and 18 semantic color schemes for Helius and Luna across nine color families.

- **Monochromatic:** ANSI colors follow the selected family.
- **Semantic:** ANSI colors 1–6 use [MonoYou Semantic](https://github.com/edwardzerov2/monoyou/blob/main/palettes/semantic.yaml), with Helius step5 and Luna step4. The background and foreground follow the selected family.

## Installation

From Termux, copy your chosen theme to its native color configuration. Back up any existing colors first:

```bash
mkdir -p ~/.termux
[ ! -f ~/.termux/colors.properties ] || cp -n ~/.termux/colors.properties ~/.termux/colors.properties.bak
cp semantic/monoyou-luna-cobalt-semantic.properties ~/.termux/colors.properties
termux-reload-settings
```

Only the active color file changes. Termux does not expose selection colors or a separate dim palette in this file format.

Choose the file without the `-semantic` suffix for a monochromatic theme.

## Regenerate

From `apps/terminals/`, with Python 3 and PyYAML:

```bash
python3 generate.py /path/to/monoyou/palettes --terminal termux
python3 generate.py /path/to/monoyou/palettes --terminal termux --check
```

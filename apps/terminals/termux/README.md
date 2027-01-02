# Termux

18 monochromatic color schemes for Helius and Luna across nine color families.

- **Monochromatic:** ANSI colors follow the selected family.

## Installation

From Termux, copy your chosen theme to its native color configuration. Back up any existing colors first:

```bash
mkdir -p ~/.termux
[ ! -f ~/.termux/colors.properties ] || cp -n ~/.termux/colors.properties ~/.termux/colors.properties.bak
cp monochromatic/monoyou-luna-cobalt.properties ~/.termux/colors.properties
termux-reload-settings
```

Only the active color file changes. Termux does not expose selection colors or a separate dim palette in this file format.

## Regenerate

From `apps/terminals/`, with Python 3 and PyYAML:

```bash
python3 generate.py /path/to/monoyou/palettes --terminal termux
python3 generate.py /path/to/monoyou/palettes --terminal termux --check
```

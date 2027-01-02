# Kitty

18 monochromatic color schemes for Helius and Luna across nine color families.

- **Monochromatic:** ANSI colors follow the selected family.

## Installation

Copy the selected theme to `~/.config/kitty/themes/` and include it in your existing `kitty.conf`:

```conf
include themes/monoyou-luna-cobalt.conf
```

Keep the rest of your configuration unchanged.

## Regenerate

From `apps/terminals/`, with Python 3 and PyYAML:

```bash
python3 generate.py /path/to/monoyou/palettes --terminal kitty
python3 generate.py /path/to/monoyou/palettes --terminal kitty --check
```

Existing legacy Cold, Neutral and Warm files are retained for reference.

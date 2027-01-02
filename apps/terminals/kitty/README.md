# Kitty

36 current themes: 18 monochromatic and 18 semantic color schemes for Helius and Luna across nine color families.

- **Monochromatic:** ANSI colors follow the selected family.
- **Semantic:** ANSI colors 1–6 use [MonoYou Semantic](https://github.com/edwardzerov2/monoyou/blob/main/palettes/semantic.yaml), with Helius step5 and Luna step4. The background and foreground follow the selected family.

## Installation

Copy the selected theme to `~/.config/kitty/themes/` and include it in your existing `kitty.conf`:

```conf
include themes/monoyou-luna-cobalt-semantic.conf
```

Choose the file without the `-semantic` suffix for a monochromatic theme. Keep the rest of your configuration unchanged.

## Regenerate

From `apps/terminals/`, with Python 3 and PyYAML:

```bash
python3 generate.py /path/to/monoyou/palettes --terminal kitty
python3 generate.py /path/to/monoyou/palettes --terminal kitty --check
```

Existing legacy Cold, Neutral and Warm files are retained for reference.

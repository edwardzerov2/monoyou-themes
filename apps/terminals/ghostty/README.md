# Ghostty

18 monochromatic color schemes for Helius and Luna across nine color families.

- **Monochromatic:** ANSI colors follow the selected family.

## Installation

Copy the selected theme to `~/.config/ghostty/themes/` and add the filename (without a path) to your Ghostty configuration:

```ini
theme = monoyou-luna-cobalt
```

For automatic light/dark selection, use a pair of installed themes:

```ini
theme = light:monoyou-helius-cobalt,dark:monoyou-luna-cobalt
```

## Regenerate

From `apps/terminals/`, with Python 3 and PyYAML:

```bash
python3 generate.py /path/to/monoyou/palettes --terminal ghostty
python3 generate.py /path/to/monoyou/palettes --terminal ghostty --check
```

Existing legacy Cold, Neutral and Warm files are retained for reference.

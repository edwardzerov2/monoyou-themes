# Ghostty

36 current themes: 18 monochromatic and 18 semantic color schemes for Helius and Luna across nine color families.

- **Monochromatic:** ANSI colors follow the selected family.
- **Semantic:** ANSI colors 1–6 use [MonoYou Semantic](https://github.com/edwardzerov2/monoyou/blob/main/palettes/semantic.yaml), with Helius step5 and Luna step4. The background and foreground follow the selected family.

## Installation

Copy the selected theme to `~/.config/ghostty/themes/` and add the filename (without a path) to your Ghostty configuration:

```ini
theme = monoyou-luna-cobalt-semantic
```

For automatic light/dark selection, use a pair of installed themes:

```ini
theme = light:monoyou-helius-cobalt-semantic,dark:monoyou-luna-cobalt-semantic
```

## Regenerate

From `apps/terminals/`, with Python 3 and PyYAML:

```bash
python3 generate.py /path/to/monoyou/palettes --terminal ghostty
python3 generate.py /path/to/monoyou/palettes --terminal ghostty --check
```

Existing legacy Cold, Neutral and Warm files are retained for reference.

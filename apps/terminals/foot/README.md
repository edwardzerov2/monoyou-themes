# Foot

36 current themes: 18 monochromatic and 18 semantic color schemes for Helius and Luna across nine color families.

- **Monochromatic:** ANSI colors follow the selected family.
- **Semantic:** ANSI colors 1–6 use [MonoYou Semantic](https://github.com/edwardzerov2/monoyou/blob/main/palettes/semantic.yaml), with Helius step5 and Luna step4. The background and foreground follow the selected family.

## Installation

Copy the selected theme to `~/.config/foot/themes/` and include it in your existing `foot.ini` (in the main section):

```ini
[main]
include=~/.config/foot/themes/monoyou-luna-cobalt-semantic.ini
```

The Helius files select the light color theme, while Luna files select the dark theme. Use a current Foot release with support for `colors-light`, `colors-dark` and `dim0`–`dim7`.

## Regenerate

From `apps/terminals/`, with Python 3 and PyYAML:

```bash
python3 generate.py /path/to/monoyou/palettes --terminal foot
python3 generate.py /path/to/monoyou/palettes --terminal foot --check
```

Existing legacy Cold, Neutral and Warm files are retained for reference.

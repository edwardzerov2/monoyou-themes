# Foot

18 monochromatic color schemes for Helius and Luna across nine color families.

- **Monochromatic:** ANSI colors follow the selected family.

## Installation

Copy the selected theme to `~/.config/foot/themes/` and include it in your existing `foot.ini` (in the main section):

```ini
[main]
include=~/.config/foot/themes/monoyou-luna-cobalt.ini
```

The Helius files select the light color theme, while Luna files select the dark theme. Use a current Foot release with support for `colors-light`, `colors-dark` and `dim0`–`dim7`.

## Regenerate

From `apps/terminals/`, with Python 3 and PyYAML:

```bash
python3 generate.py /path/to/monoyou/palettes --terminal foot
python3 generate.py /path/to/monoyou/palettes --terminal foot --check
```

Existing legacy Cold, Neutral and Warm files are retained for reference.

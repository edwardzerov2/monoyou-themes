# Alacritty

18 monochromatic color schemes for Helius and Luna across nine color families.

- **Monochromatic:** ANSI colors follow the selected family.

## Installation

Copy the selected theme to `~/.config/alacritty/themes/` and add its path to your Alacritty configuration's existing `[general]` import list:

```toml
[general]
import = ["~/.config/alacritty/themes/monoyou-luna-cobalt.toml"]
```

Keep your existing imports and settings.

## Regenerate

From `apps/terminals/`, with Python 3 and PyYAML:

```bash
python3 generate.py /path/to/monoyou/palettes --terminal alacritty
python3 generate.py /path/to/monoyou/palettes --terminal alacritty --check
```

Existing legacy Cold, Neutral and Warm files are retained for reference.

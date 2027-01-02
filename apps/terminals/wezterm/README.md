# WezTerm

18 monochromatic color schemes for Helius and Luna across nine color families.

- **Monochromatic:** ANSI colors follow the selected family.

## Installation

Copy the chosen TOML scheme into `~/.config/wezterm/colors/` (create the directory if needed):

```bash
mkdir -p ~/.config/wezterm/colors
cp monochromatic/monoyou-luna-cobalt.toml ~/.config/wezterm/colors/
```

Set the named color scheme in your existing `wezterm.lua` configuration, before returning the config:

```lua
config.color_scheme = "MonoYou Luna Cobalt"
```

The scheme names follow the format MonoYou Helius/Luna Family, without a variant suffix. Keep the rest of your configuration unchanged. See [WezTerm color schemes](https://wezterm.org/config/appearance.html).

## Regenerate

From `apps/terminals/`, with Python 3 and PyYAML:

```bash
python3 generate.py /path/to/monoyou/palettes --terminal wezterm
python3 generate.py /path/to/monoyou/palettes --terminal wezterm --check
```

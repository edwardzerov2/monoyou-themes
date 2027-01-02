# WezTerm

36 themes: 18 monochromatic and 18 semantic color schemes for Helius and Luna across nine color families.

- **Monochromatic:** ANSI colors follow the selected family.
- **Semantic:** ANSI colors 1–6 use [MonoYou Semantic](https://github.com/edwardzerov2/monoyou/blob/main/palettes/semantic.yaml), with Helius step5 and Luna step4. The background and foreground follow the selected family.

## Installation

Copy the chosen TOML scheme into `~/.config/wezterm/colors/` (create the directory if needed):

```bash
mkdir -p ~/.config/wezterm/colors
cp semantic/monoyou-luna-cobalt-semantic.toml ~/.config/wezterm/colors/
```

Set the named color scheme in your existing `wezterm.lua` configuration, before returning the config:

```lua
config.color_scheme = "MonoYou Luna Cobalt Semantic"
```

The scheme names follow the format MonoYou Helius/Luna Family, with the Semantic suffix only for semantic themes. Keep the rest of your configuration unchanged. See [WezTerm color schemes](https://wezterm.org/config/appearance.html).

Choose the file without the `-semantic` suffix for a monochromatic theme.

## Regenerate

From `apps/terminals/`, with Python 3 and PyYAML:

```bash
python3 generate.py /path/to/monoyou/palettes --terminal wezterm
python3 generate.py /path/to/monoyou/palettes --terminal wezterm --check
```

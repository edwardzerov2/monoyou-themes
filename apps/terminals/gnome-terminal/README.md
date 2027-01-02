# GNOME Terminal

36 themes: 18 monochromatic and 18 semantic color schemes for Helius and Luna across nine color families.

- **Monochromatic:** ANSI colors follow the selected family.
- **Semantic:** ANSI colors 1–6 use [MonoYou Semantic](https://github.com/edwardzerov2/monoyou/blob/main/palettes/semantic.yaml), with Helius step5 and Luna step4. The background and foreground follow the selected family.

## Installation

GNOME Terminal stores themes in profiles rather than in a theme directory. From this directory, use your system Python with PyGObject (for example, the `python3-gi` package on Debian/Ubuntu):

```bash
python3 install.py semantic/monoyou-luna-cobalt-semantic.dconf
```

Select the new MonoYou profile in GNOME Terminal. The installer creates a separate profile without changing your existing profiles or default. Reinstalling an existing name leaves it unchanged. The `.dconf` files are native color-only profile fragments.

Choose the file without the `-semantic` suffix for a monochromatic theme.

## Regenerate

From `apps/terminals/`, with Python 3 and PyYAML:

```bash
python3 generate.py /path/to/monoyou/palettes --terminal gnome-terminal
python3 generate.py /path/to/monoyou/palettes --terminal gnome-terminal --check
```

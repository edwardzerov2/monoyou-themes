# GNOME Terminal

18 monochromatic color schemes for Helius and Luna across nine color families.

- **Monochromatic:** ANSI colors follow the selected family.

## Installation

GNOME Terminal stores themes in profiles rather than in a theme directory. From this directory, use your system Python with PyGObject (for example, the `python3-gi` package on Debian/Ubuntu):

```bash
python3 install.py monochromatic/monoyou-luna-cobalt.dconf
```

Select the new MonoYou profile in GNOME Terminal. The installer creates a separate profile without changing your existing profiles or default. Reinstalling an existing name leaves it unchanged. The `.dconf` files are native color-only profile fragments.

## Regenerate

From `apps/terminals/`, with Python 3 and PyYAML:

```bash
python3 generate.py /path/to/monoyou/palettes --terminal gnome-terminal
python3 generate.py /path/to/monoyou/palettes --terminal gnome-terminal --check
```

# Kate / KWrite

18 syntax themes: Helius and Luna, each with nine color families.

- **Monochromatic:** syntax colors use the selected family's readable shades.

Themes use the selected palette's base, text and interface roles. Themes apply to the editor buffer and highlighting; the surrounding KDE application interface follows the system theme.

## Installation

Open Kate or KWrite's color theme preferences and import the selected `.theme` file, or copy it into the user KSyntaxHighlighting theme directory:

```bash
mkdir -p "${XDG_DATA_HOME:-$HOME/.local/share}/org.kde.syntax-highlighting/themes"
cp monochromatic/monoyou-luna-cobalt.theme "${XDG_DATA_HOME:-$HOME/.local/share}/org.kde.syntax-highlighting/themes/"
```

Select **MonoYou Luna Cobalt** in Fonts & Colors / Color Themes.

## Regenerate

From `apps/editors/`, with Python 3 and PyYAML:

```bash
python3 generate.py /path/to/monoyou/palettes --editor kate-kwrite
python3 generate.py /path/to/monoyou/palettes --editor kate-kwrite --check
```

The previous Cold, Neutral and Warm files remain available for reference.

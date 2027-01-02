# Kate / KWrite

36 current syntax themes: Helius and Luna, each with nine color families and two variants.

- **Monochromatic:** syntax colors use the selected family's readable shades.
- **Semantic:** syntax categories use [MonoYou Semantic](https://github.com/edwardzerov2/monoyou/blob/main/palettes/semantic.yaml): Helius step5 and Luna step4.

Both use the selected palette's base, text and interface roles. Themes apply to the editor buffer and highlighting; the surrounding KDE application interface follows the system theme.

## Installation

Open Kate or KWrite's color theme preferences and import the selected `.theme` file, or copy it into the user KSyntaxHighlighting theme directory:

```bash
mkdir -p "${XDG_DATA_HOME:-$HOME/.local/share}/org.kde.syntax-highlighting/themes"
cp semantic/monoyou-luna-cobalt-semantic.theme "${XDG_DATA_HOME:-$HOME/.local/share}/org.kde.syntax-highlighting/themes/"
```

Select **MonoYou Luna Cobalt Semantic** in Fonts & Colors / Color Themes. Choose the file without the `-semantic` suffix for the monochromatic variant.

## Regenerate

From `apps/editors/`, with Python 3 and PyYAML:

```bash
python3 generate.py /path/to/monoyou/palettes --editor kate-kwrite
python3 generate.py /path/to/monoyou/palettes --editor kate-kwrite --check
```

The previous Cold, Neutral and Warm files remain available for reference.

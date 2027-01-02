# Zed

18 generated themes for Helius and Luna across the nine color families. These are generated from the current palettes, independently of any earlier locally developed Zed theme.

- **Monochromatic:** syntax and terminal colors follow the selected family.

The interface keeps the palette's background, island and border colors.

## Installation

Copy the selected JSON theme to Zed's user themes directory:

```bash
mkdir -p ~/.config/zed/themes
cp monochromatic/monoyou-luna-cobalt.json ~/.config/zed/themes/
```

Open the theme selector (command palette: `theme selector: toggle`) and choose **MonoYou Luna Cobalt**, or set the theme in your existing settings:

```json
{
  "theme": "MonoYou Luna Cobalt"
}
```

Choose the file without the `` suffix for the monochromatic theme. Keep your other settings unchanged.

## Regenerate

From `apps/editors/`, with Python 3 and PyYAML:

```bash
python3 generate.py /path/to/monoyou/palettes --editor zed
python3 generate.py /path/to/monoyou/palettes --editor zed --check
```

The generated themes are validated against the Zed theme schema. Visual testing in Zed is pending.

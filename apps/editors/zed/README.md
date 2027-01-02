# Zed

36 generated themes for Helius and Luna across the nine color families. These are generated from the current palettes, independently of any earlier locally developed Zed theme.

- **Monochromatic:** syntax and terminal colors follow the selected family.
- **Semantic:** syntax and terminal colors use [MonoYou Semantic](https://github.com/edwardzerov2/monoyou/blob/main/palettes/semantic.yaml), with Helius step5 and Luna step4.

The interface keeps the palette's background, island and border colors in both variants.

## Installation

Copy the selected JSON theme to Zed's user themes directory:

```bash
mkdir -p ~/.config/zed/themes
cp semantic/monoyou-luna-cobalt-semantic.json ~/.config/zed/themes/
```

Open the theme selector (command palette: `theme selector: toggle`) and choose **MonoYou Luna Cobalt Semantic**, or set the theme in your existing settings:

```json
{
  "theme": "MonoYou Luna Cobalt Semantic"
}
```

Choose the file without the `-semantic` suffix for the monochromatic theme. Keep your other settings unchanged.

## Regenerate

From `apps/editors/`, with Python 3 and PyYAML:

```bash
python3 generate.py /path/to/monoyou/palettes --editor zed
python3 generate.py /path/to/monoyou/palettes --editor zed --check
```

The generated themes are validated against the Zed theme schema. Visual testing in Zed is pending.

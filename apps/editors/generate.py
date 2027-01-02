#!/usr/bin/env python3
"""Generate Kate/KWrite and Zed themes from the canonical MonoYou palettes."""
import argparse
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parent / "terminals"))
from konsole.generate import FAMILIES, MODES, hex_roles, load_palette, load_semantic

VARIANTS = ("monochromatic", "semantic")
EDITORS = ("kate-kwrite", "zed")
ANSI = ("black", "red", "green", "yellow", "blue", "magenta", "cyan", "white")
# Preserve the syntax relationships of the old Kate theme in both editors.
KATE_GROUPS = {
    "normal": "Normal",
    "blue": "Keyword Function Extension Import Information",
    "cyan": "Variable Operator BuiltIn Attribute DataType",
    "yellow": "ControlFlow Preprocessor Annotation Warning",
    "green": "Char SpecialChar String VerbatimString SpecialString Documentation",
    "magenta": "DecVal BaseN Float Constant CommentVar RegionMarker Others",
    "muted": "Comment",
    "red": "Alert Error",
}
ZED_GROUPS = {
    "normal": "embedded namespace primary punctuation punctuation.bracket punctuation.delimiter",
    "blue": "attribute constructor function keyword label link_text tag",
    "cyan": "enum link_uri operator property type variable variable.parameter selector.pseudo",
    "yellow": "preproc selector emphasis.strong",
    "green": "string string.escape string.regex string.special string.special.symbol text.literal diff.plus comment.doc",
    "magenta": "boolean constant number variant variable.special",
    "muted": "comment hint predictive",
    "red": "diff.minus punctuation.list_marker punctuation.markup punctuation.special title",
}


def roles(palette, mode, semantic):
    c, g = palette["colors"], palette["grayscale"]
    mid = g["step5" if mode == "helius" else "step4"]
    strong = g["step6" if mode == "helius" else "step5"]
    # Readable shades only; lower ramp steps are reserved for dim ANSI colors.
    result = {"normal": c["text"], "muted": c["subtext"],
              "red": strong, "green": mid, "yellow": strong, "blue": strong,
              "magenta": mid, "cyan": c["subtext"]}
    if semantic is not None:
        result.update({key: semantic[i][0] for i, key in enumerate(ANSI[1:7], 1)})
    return result


def mix(a, b, weight=.18):
    return "#" + "".join(f"{round(int(a[i:i+2], 16)*(1-weight)+int(b[i:i+2],16)*weight):02X}"
                         for i in (1, 3, 5))


def kate(palette, mode, sem, name):
    c = palette["colors"]
    r = roles(palette, mode, sem)
    t = hex_roles(palette, mode, sem)
    selected = t["SelectionForeground"]
    text_styles = {}
    for group, keys in KATE_GROUPS.items():
        for key in keys.split():
            value = {"text-color": r[group], "selected-text-color": selected}
            if key in ("Keyword", "ControlFlow", "Extension", "Constant", "Alert"):
                value["bold"] = True
            if key == "Error":
                value["underline"] = True
            if key == "Comment":
                value["italic"] = True
            if key in ("RegionMarker", "Alert"):
                value["background-color"] = mix(c["base"], r[group], .08)
            text_styles[key] = value
    csv = {}
    for i, group in enumerate(("blue", "yellow", "cyan", "magenta", "normal", "green", "red", "cyan", "magenta"), 1):
        for suffix in ("", " Separator"):
            csv[f"Column {i}{suffix}"] = {"text-color": r[group], "selected-text-color": selected}
    editor = {
        "BackgroundColor": c["base"], "CodeFolding": c["surface0"],
        "BracketMatching": c["overlay1"], "CurrentLine": c["surface0"],
        "IconBorder": c["base"], "IndentationLine": c["overlay2"],
        "LineNumbers": c["subtext"], "CurrentLineNumber": c["text"],
        "MarkBookmark": r["blue"], "MarkBreakpointActive": r["red"],
        "MarkBreakpointReached": r["yellow"], "MarkBreakpointDisabled": r["muted"],
        "MarkExecution": r["blue"], "MarkWarning": r["yellow"], "MarkError": r["red"],
        "ModifiedLines": r["yellow"], "ReplaceHighlight": mix(c["base"], r["green"]),
        "SavedLines": r["green"], "SearchHighlight": mix(c["base"], r["blue"]),
        "TextSelection": c["accent"], "Separator": c["overlay2"],
        "SpellChecking": r["red"], "TabMarker": c["overlay2"],
        "TemplateBackground": c["island1"],
        "TemplatePlaceholder": mix(c["base"], r["green"]),
        "TemplateFocusedPlaceholder": mix(c["base"], r["blue"]),
        "TemplateReadOnlyPlaceholder": mix(c["base"], r["red"]),
        "WordWrapMarker": c["overlay2"],
    }
    return {
        "metadata": {"copyright": [
            "SPDX-FileCopyrightText: 2016 Volker Krause <vkrause@kde.org>",
            "SPDX-FileCopyrightText: 2016 Dominik Haumann <dhaumann@kde.org>",
            "SPDX-FileCopyrightText: 2026 Eduardo Rod",
        ], "license": "SPDX-License-Identifier: MIT", "revision": 3, "name": name},
        "text-styles": text_styles, "custom-styles": {"CSV": csv}, "editor-colors": editor,
    }


def zed(palette, mode, sem, name):
    c = palette["colors"]
    r = roles(palette, mode, sem)
    t = hex_roles(palette, mode, sem)
    # Structural colors are independent of the syntax/ANSI variant.
    base, island, island2 = (c[k] for k in ("base", "island1", "island2"))
    border, text, muted = (c[k] for k in ("overlay2", "text", "subtext"))
    focus = palette["grayscale"]["step5" if mode == "helius" else "step4"]
    s = {
        "background.appearance": "opaque",
        "background": base, "surface.background": island,
        "elevated_surface.background": c["surface0"],
        "border": border, "border.variant": c["overlay1"],
        "border.focused": border, "border.selected": border,
        "border.disabled": c["overlay0"], "border.transparent": "#00000000",
        "element.background": island, "element.hover": c["surface0"],
        "element.active": c["surface1"], "element.selected": c["surface1"],
        "element.disabled": island2,
        "ghost_element.background": "#00000000",
        "ghost_element.hover": island, "ghost_element.active": c["surface1"],
        "ghost_element.selected": c["surface1"], "ghost_element.disabled": island2,
        "drop_target.background": c["accent"]+"40",
        "text": text, "text.muted": muted, "text.placeholder": muted,
        "text.disabled": muted, "text.accent": focus,
        "icon": text, "icon.muted": muted, "icon.disabled": muted,
        "icon.placeholder": muted, "icon.accent": focus,
        "status_bar.background": base, "title_bar.background": base,
        "title_bar.inactive_background": base, "toolbar.background": base,
        "tab_bar.background": base, "tab.inactive_background": base,
        "tab.active_background": island, "panel.background": base,
        "pane.focused_border": border, "panel.focused_border": border,
        "pane_group.border": border,
        "panel.indent_guide": c["overlay1"], "panel.indent_guide_active": border,
        "panel.indent_guide_hover": border,
        "search.match_background": mix(base, r["blue"], .20),
        "search.active_match_background": mix(base, r["yellow"], .23),
        "scrollbar.thumb.background": border, "scrollbar.thumb.hover_background": muted,
        "scrollbar.thumb.border": "#00000000", "scrollbar.track.background": base,
        "scrollbar.track.border": c["overlay0"],
        "editor.foreground": text, "editor.background": base, "editor.gutter.background": base,
        "editor.subheader.background": island, "editor.active_line.background": c["surface0"],
        "editor.highlighted_line.background": c["surface0"],
        "editor.line_number": muted, "editor.active_line_number": text,
        "editor.hover_line_number": text, "editor.invisible": border,
        "editor.wrap_guide": c["overlay1"], "editor.active_wrap_guide": border,
        "editor.indent_guide": c["overlay1"], "editor.indent_guide_active": border,
        "editor.document_highlight.bracket_background": c["overlay1"],
        "editor.document_highlight.read_background": mix(base, r["blue"], .10),
        "editor.document_highlight.write_background": mix(base, r["yellow"], .12),
        "terminal.background": base, "terminal.ansi.background": base,
        "terminal.foreground": t["Foreground"], "terminal.bright_foreground": t["ForegroundIntense"],
        "terminal.dim_foreground": t["ForegroundFaint"], "link_text.hover": focus,
    }
    for index, key in enumerate(ANSI):
        for prefix, suffix in (("", ""), ("bright_", "Intense"), ("dim_", "Faint")):
            s[f"terminal.ansi.{prefix}{key}"] = t[f"Color{index}{suffix}"]
    status = {
        "conflict": "yellow", "created": "green", "deleted": "red", "error": "red",
        "hidden": "muted", "hint": "blue", "ignored": "muted", "info": "blue",
        "modified": "yellow", "predictive": "muted", "renamed": "blue",
        "success": "green", "unreachable": "muted", "warning": "yellow",
    }
    for key, group in status.items():
        s[key] = r[group]
        s[key+".background"] = mix(base, r[group], .12)
        s[key+".border"] = mix(base, r[group], .38)
    for key, group in {"added":"green", "modified":"yellow", "deleted":"red"}.items():
        s["version_control."+key] = r[group]
    for key, group in {"word_added":"green", "word_deleted":"red",
                       "conflict_marker.ours":"green", "conflict_marker.theirs":"blue"}.items():
        s["version_control."+key] = r[group]+"30"
    s["players"] = [{"cursor": text, "background": focus, "selection": c["accent"]+"38"}]
    s["players"] += [{"cursor":r[key], "background":r[key], "selection":r[key]+"22"}
                     for key in ANSI[1:7]]
    s["accents"] = [r[key] for key in ANSI[1:7]]
    syntax = {}
    for group, keys in ZED_GROUPS.items():
        for key in keys.split():
            style = {"color": r[group]}
            if key in ("keyword", "emphasis.strong", "variant"):
                style["font_weight"] = 700
            if key in ("comment", "link_text", "predictive"):
                style["font_style"] = "italic"
            syntax[key] = style
    syntax["emphasis"] = {"color": r["blue"], "font_style": "italic"}
    syntax["comment.todo"] = {"color": r["yellow"], "font_weight": 700}
    s["syntax"] = syntax
    return {"$schema": "https://zed.dev/schema/themes/v0.2.0.json", "name": name,
            "author": "Eduardo Rod", "themes": [{"name": name,
            "appearance": "light" if mode == "helius" else "dark", "style": s}]}


def generate(palettes, editors=EDITORS, variants=VARIANTS):
    for mode, folder in MODES.items():
        for variant in variants:
            semantic = load_semantic(palettes, mode, folder) if variant == "semantic" else None
            for family in FAMILIES:
                p = load_palette(palettes, folder, family)
                suffix = "-semantic" if semantic else ""
                stem = f"monoyou-{mode}-{family}{suffix}"
                name = f"MonoYou {mode.title()} {family.title()}" + (" Semantic" if semantic else "")
                for editor in editors:
                    ext = ".theme" if editor == "kate-kwrite" else ".json"
                    renderer = kate if editor == "kate-kwrite" else zed
                    yield Path(editor)/variant/(stem+ext), json.dumps(renderer(p, mode, semantic, name), indent=2) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("palettes", type=Path)
    parser.add_argument("--editor", choices=("all", *EDITORS), default="all")
    parser.add_argument("--variant", choices=("all", *VARIANTS), default="all")
    parser.add_argument("--output", type=Path, default=ROOT)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    outputs = dict(generate(args.palettes, EDITORS if args.editor == "all" else (args.editor,),
                           VARIANTS if args.variant == "all" else (args.variant,)))
    for path, content in outputs.items():
        target = args.output/path
        if args.check:
            if target.read_text() != content:
                parser.error(f"Theme out of date: {path}")
        else:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(content)
    print(f"{len(outputs)} editor themes {'verified' if args.check else 'generated'}.")


if __name__ == "__main__":
    main()

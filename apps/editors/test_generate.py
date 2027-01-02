"""Validate editor output, palette parity and readable syntax."""
import argparse
import json
from pathlib import Path

from generate import generate, ROOT, FAMILIES, MODES, VARIANTS, EDITORS


def luminance(h):
    channels = [int(h[i:i+2], 16)/255 for i in (1, 3, 5)]
    linear = [x/12.92 if x <= .04045 else ((x+.055)/1.055)**2.4 for x in channels]
    return sum(x*y for x, y in zip(linear, (.2126, .7152, .0722)))


def ratio(a, b):
    lo, hi = sorted((luminance(a), luminance(b)))
    return (hi+.05)/(lo+.05)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("palettes", type=Path)
    parser.add_argument("--zed-schema", type=Path, help="Optional local official Zed theme schema")
    args = parser.parse_args()
    if args.zed_schema:
        import jsonschema
        schema = json.loads(args.zed_schema.read_text())

    outputs = dict(generate(args.palettes))
    assert len(outputs) == len(FAMILIES)*len(MODES)*len(VARIANTS)*len(EDITORS)
    for relative, generated in outputs.items():
        actual = (ROOT/relative).read_text()
        assert actual == generated, relative
        data = json.loads(actual)
        if relative.parts[0] == "kate-kwrite":
            e = data["editor-colors"]
            for key, style in data["text-styles"].items():
                background = style.get("background-color", e["BackgroundColor"])
                assert ratio(style["text-color"], background) >= 4.5, (relative, key)
                assert ratio(style["selected-text-color"], e["TextSelection"]) >= 4.5, (relative, key)
        else:
            if args.zed_schema:
                jsonschema.validate(data, schema)
            assert len(data["themes"]) == 1 and data["name"] == data["themes"][0]["name"]
            s = data["themes"][0]["style"]
            assert s["editor.background"] == s["terminal.background"] == s["background"]
            for key, style in s["syntax"].items():
                assert ratio(style["color"], s["editor.background"]) >= 4.5, (relative, key)
            stem = relative.stem
            kate = json.loads((ROOT/"kate-kwrite"/relative.parts[1]/(stem+".theme")).read_text())
            assert s["editor.background"] == kate["editor-colors"]["BackgroundColor"]
            for z, k in (("keyword", "Keyword"), ("comment", "Comment"), ("number", "DecVal"),
                         ("string", "String"), ("type", "DataType"), ("function", "Function")):
                assert s["syntax"][z]["color"] == kate["text-styles"][k]["text-color"]
    print(f"{len(outputs)} editor themes validated.")


if __name__ == "__main__":
    main()

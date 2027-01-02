"""Check terminal scheme structure and parity with the published Konsole colors."""
import ast
import configparser
from pathlib import Path
import unittest
import tomllib
from generate import ANSI, ROOT, TERMINALS, FAMILIES, MODES, VARIANTS


def as_hex(rgb):
    return "#" + "".join(f"{int(channel):02X}" for channel in rgb.split(","))


def reference(path):
    config = configparser.ConfigParser()
    config.read(path)
    color = lambda section: as_hex(config[section]["Color"])
    return {
        "background": color("Background"),
        "foreground": color("Foreground"),
        "dim_foreground": color("ForegroundFaint"),
        "selection_bg": color("SelectionBackground"),
        "selection_fg": color("SelectionForeground"),
        "normal": tuple(color(f"Color{i}") for i in range(8)),
        "bright": tuple(color(f"Color{i}Intense") for i in range(8)),
        "dim": tuple(color(f"Color{i}Faint") for i in range(8)),
    }


class TerminalThemes(unittest.TestCase):
    def test_all_native_schemes_match_konsole(self):
        count = 0
        for terminal, ext in TERMINALS.items():
            for variant in VARIANTS:
                suffix = "-semantic" if variant == "semantic" else ""
                for mode in MODES:
                    for family in FAMILIES:
                        name = f"monoyou-{mode}-{family}{suffix}"
                        with self.subTest(terminal=terminal, name=name):
                            v = reference(ROOT / "konsole" / variant / (name + ".colorscheme"))
                            path = ROOT / terminal / variant / (name + ext)
                            source = path.read_text()
                            if terminal == "alacritty":
                                c = tomllib.loads(source)["colors"]
                                for key in ("background", "foreground", "dim_foreground"):
                                    self.assertEqual(c["primary"][key], v[key])
                                self.assertEqual(c["selection"]["background"], v["selection_bg"])
                                self.assertEqual(c["selection"]["text"], v["selection_fg"])
                                self.assertEqual(c["cursor"]["cursor"], v["foreground"])
                                for key in ("normal", "bright", "dim"):
                                    self.assertEqual(tuple(c[key][k] for k in ANSI), v[key])
                            elif terminal == "foot":
                                c = configparser.ConfigParser()
                                c.read_string(source)
                                mode_name = "light" if mode == "helius" else "dark"
                                self.assertEqual(c["main"]["initial-color-theme"], mode_name)
                                section = c["colors-" + mode_name]
                                for key in ("background", "foreground"):
                                    self.assertEqual("#"+section[key], v[key])
                                self.assertEqual("#"+section["selection-background"], v["selection_bg"])
                                self.assertEqual("#"+section["selection-foreground"], v["selection_fg"])
                                self.assertEqual("#"+section["cursor"].split()[1], v["foreground"])
                                for key, target in (("normal", "regular"), ("bright", "bright"), ("dim", "dim")):
                                    self.assertEqual(tuple("#"+section[f"{target}{i}"] for i in range(8)), v[key])
                            elif terminal == "ghostty":
                                entries = [line.split(" = ", 1) for line in source.splitlines()
                                           if line and not line.startswith("#")]
                                c = {key: value for key, value in entries if key != "palette"}
                                colors = dict(value.split("=", 1) for key, value in entries if key=="palette")
                                self.assertEqual(len(colors), 16)
                                self.assertEqual(c["background"], v["background"])
                                self.assertEqual(c["foreground"], v["foreground"])
                                self.assertEqual(c["selection-background"], v["selection_bg"])
                                self.assertEqual(c["selection-foreground"], v["selection_fg"])
                                self.assertEqual(c["cursor-color"], v["foreground"])
                                self.assertEqual(tuple(colors[str(i)] for i in range(16)), v["normal"]+v["bright"])
                            elif terminal == "kitty":
                                c=dict(line.split(maxsplit=1) for line in source.splitlines()
                                       if line and not line.startswith("#"))
                                self.assertEqual(c["background"], v["background"])
                                self.assertEqual(c["foreground"], v["foreground"])
                                self.assertEqual(c["selection_background"], v["selection_bg"])
                                self.assertEqual(c["selection_foreground"], v["selection_fg"])
                                self.assertEqual(c["cursor"], v["foreground"])
                                self.assertEqual(tuple(c[f"color{i}"] for i in range(16)), v["normal"]+v["bright"])
                            elif terminal == "wezterm":
                                c = tomllib.loads(source)["colors"]
                                for key in ("background", "foreground", "selection_bg", "selection_fg"):
                                    self.assertEqual(c[key], v[key])
                                self.assertEqual(c["cursor_bg"], v["foreground"])
                                self.assertEqual(tuple(c["ansi"]), v["normal"])
                                self.assertEqual(tuple(c["brights"]), v["bright"])
                            elif terminal == "ptyxis":
                                c = configparser.ConfigParser()
                                c.read_string(source)
                                p = c["Palette"]
                                self.assertEqual(p["Background"], v["background"])
                                self.assertEqual(p["Foreground"], v["foreground"])
                                self.assertEqual(p["CursorBackground"], v["foreground"])
                                self.assertFalse(p.getboolean("UseSystemAccent"))
                                self.assertEqual(tuple(p[f"Color{i}"] for i in range(16)), v["normal"]+v["bright"])
                            elif terminal == "gnome-terminal":
                                c = configparser.ConfigParser()
                                c.read_string(source)
                                p = c["/"]
                                for key, role in (("background-color", "background"), ("foreground-color", "foreground"),
                                                  ("highlight-background-color", "selection_bg"), ("highlight-foreground-color", "selection_fg")):
                                    self.assertEqual(ast.literal_eval(p[key]), v[role])
                                self.assertEqual(ast.literal_eval(p["cursor-background-color"]), v["foreground"])
                                self.assertEqual(tuple(ast.literal_eval(p["palette"])), v["normal"]+v["bright"])
                                self.assertFalse(p.getboolean("use-theme-colors"))
                                self.assertTrue(p.getboolean("cursor-colors-set"))
                                self.assertTrue(p.getboolean("highlight-colors-set"))
                            elif terminal == "xfce-terminal":
                                c = configparser.ConfigParser()
                                c.read_string(source)
                                p = c["Scheme"]
                                for key, role in (("ColorBackground", "background"), ("ColorForeground", "foreground"),
                                                  ("ColorSelection", "selection_fg"), ("ColorSelectionBackground", "selection_bg")):
                                    self.assertEqual(p[key], v[role])
                                self.assertEqual(p["ColorCursor"], v["foreground"])
                                self.assertEqual(tuple(p["ColorPalette"].split(";")), v["normal"]+v["bright"])
                                for flag in ("ColorUseTheme", "ColorCursorUseDefault", "ColorSelectionUseDefault"):
                                    self.assertFalse(p.getboolean(flag))
                            elif terminal == "termux":
                                c = dict(line.split("=", 1) for line in source.splitlines() if line and not line.startswith("#"))
                                self.assertEqual(c["background"], v["background"])
                                self.assertEqual(c["foreground"], v["foreground"])
                                self.assertEqual(c["cursor"], v["foreground"])
                                self.assertEqual(tuple(c[f"color{i}"] for i in range(16)), v["normal"]+v["bright"])
                            else:
                                self.fail(f"Missing parser for {terminal}")
                            count += 1
        self.assertEqual(count, 324)


if __name__ == "__main__":
    unittest.main()

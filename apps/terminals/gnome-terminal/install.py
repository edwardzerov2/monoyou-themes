#!/usr/bin/env python3
"""Install a MonoYou GNOME Terminal theme as a new profile."""
import argparse
import configparser
from pathlib import Path
import uuid

from gi.repository import Gio, GLib

PROFILE = "org.gnome.Terminal.Legacy.Profile"
LIST = "org.gnome.Terminal.ProfilesList"
ROOT = "/org/gnome/terminal/legacy/profiles:/"
KEYS = {
    "visible-name", "use-theme-colors", "cursor-colors-set", "highlight-colors-set",
    "foreground-color", "background-color", "cursor-background-color",
    "cursor-foreground-color", "highlight-background-color",
    "highlight-foreground-color", "palette",
}


def install(path):
    schema_source = Gio.SettingsSchemaSource.get_default()
    schema = schema_source.lookup(PROFILE, True)
    list_schema = schema_source.lookup(LIST, True)
    if not schema or not list_schema:
        raise ValueError("GNOME Terminal's settings schemas are not installed.")

    config = configparser.ConfigParser(interpolation=None)
    config.read_string(path.read_text())
    if config.sections() != ["/"] or set(config["/"]) != KEYS:
        raise ValueError("Expected a MonoYou color-only profile fragment.")
    values = {
        key: GLib.Variant.parse(schema.get_key(key).get_value_type(), value, None, None)
        for key, value in config["/"].items()
    }
    name = values["visible-name"].unpack()
    if not name.startswith("MonoYou ") or len(values["palette"].unpack()) != 16:
        raise ValueError("Invalid MonoYou theme.")
    profiles = Gio.Settings.new(LIST)
    existing = profiles.get_strv("list")
    for profile_id in existing:
        profile = Gio.Settings.new_with_path(PROFILE, ROOT + ":" + profile_id + "/")
        if profile.get_string("visible-name") == name:
            return profile_id, False

    if not profiles.is_writable("list"):
        raise ValueError("GNOME Terminal's profile list is not writable.")
    profile_id = str(uuid.uuid4())
    profile = Gio.Settings.new_with_path(PROFILE, ROOT + ":" + profile_id + "/")
    profile.delay()
    for key, value in values.items():
        if not profile.set_value(key, value):
            profile.revert()
            raise ValueError(f"Could not set profile key: {key}")
    profile.apply()
    Gio.Settings.sync()
    # Keep the default profile and every existing profile unchanged.
    if not profiles.set_strv("list", profiles.get_strv("list") + [profile_id]):
        raise ValueError("Could not register the new theme profile.")
    Gio.Settings.sync()
    if profile_id not in profiles.get_strv("list"):
        raise ValueError("The new profile was not saved.")
    return profile_id, True


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("theme", type=Path, help="A MonoYou .dconf profile")
    args = parser.parse_args()
    try:
        profile_id, created = install(args.theme)
    except (ValueError, OSError, GLib.Error, configparser.Error) as error:
        parser.error(str(error))
    print(f"{'Installed' if created else 'Already installed'}: {profile_id}")


if __name__ == "__main__":
    main()

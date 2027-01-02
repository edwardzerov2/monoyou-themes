# MonoYou Themes

![Status](https://img.shields.io/badge/status-work_in_progress-9298A3?labelColor=454A53)

A collection of minimal monochromatic themes for applications and websites. The new color system has two modes, **Helius** (light) and **Luna** (dark), each with nine color families. Existing theme files from the previous version are preserved while the new palettes are being implemented.

Part of the MonoYou ecosystem.

## Applications

Themes are grouped by category in `apps/`. See the searchable [ecosystem catalog](https://edwardzerov2.github.io/monoyou/#apps) for all projects.

The checklist tracks the new Helius and Luna monochromatic themes and semantic themes available in both modes. ✓ = ready; — = not available yet.

| Category | Application | Helius | Luna | Semantic |
| :--- | :--- | :---: | :---: | :---: |
| **Terminals** | [Alacritty](apps/terminals/alacritty/) | ✓ | ✓ | ✓ |
|  | [Foot](apps/terminals/foot/) | ✓ | ✓ | ✓ |
|  | [Ghostty](apps/terminals/ghostty/) | ✓ | ✓ | ✓ |
|  | [GNOME Terminal](apps/terminals/gnome-terminal/) | ✓ | ✓ | ✓ |
|  | [Kitty](apps/terminals/kitty/) | ✓ | ✓ | ✓ |
|  | [Konsole](apps/terminals/konsole/) | ✓ | ✓ | ✓ |
|  | [Ptyxis](apps/terminals/ptyxis/) | ✓ | ✓ | ✓ |
|  | [Termux](apps/terminals/termux/) | ✓ | ✓ | ✓ |
|  | [WezTerm](apps/terminals/wezterm/) | ✓ | ✓ | ✓ |
|  | [Xfce Terminal](apps/terminals/xfce-terminal/) | ✓ | ✓ | ✓ |
| **Browsers** | [Firefox](apps/browsers/firefox/) | — | — | — |
| **CLI** | [btop](apps/cli/btop/) | ✓ | ✓ | ✓ |
| **Multimedia** | [OBS Studio](apps/media/obs-studio/) | — | — | — |
| **Editors** | [Kate / KWrite](apps/editors/kate-kwrite/) | ✓ | ✓ | ✓ |
|  | [Zed](apps/editors/zed/) | ✓ | ✓ | ✓ |
| **Game launchers** | [Heroic Games Launcher](apps/games/heroic/) | — | — | — |

Website themes will be listed as they are added.

## Variants

- **Helius:** Light mode, inspired by the sun.
- **Luna:** Dark mode, inspired by the moon.

Both modes share the nine color families defined in [MonoYou Colors](https://github.com/edwardzerov2/monoyou).

Terminal, editor and btop themes are organized into two directories: `monochromatic/` for monochromatic schemes and `semantic/` for schemes with distinct semantic colors. Legacy schemes are retained in the corresponding directories until migrated to Helius and Luna. All ten listed terminals support both variants for all 18 Helius and Luna palettes (360 current themes). Kate/KWrite and Zed also support both variants (72 editor themes). btop supports both variants (36 themes). Each uses its native theme format.

## Installation

Themes are currently installed manually using each application's native theme format.

The automated installers are being revised for the categorized paths and the new palette system.

## Related Projects

- [MonoYou Colors](https://github.com/edwardzerov2/monoyou)
- [MonoYou Cursors](https://github.com/edwardzerov2/monoyou-cursors)
- [MonoYou Folders](https://github.com/edwardzerov2/monoyou-folders)
- [MonoYou Plasma](https://github.com/edwardzerov2/monoyou-plasma)

## License

See [LICENSE](LICENSE) for licensing information.

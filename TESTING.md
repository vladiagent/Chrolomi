# Verification and limits

## Palette checks

Run `python3 scripts/validate.py` from the project root with Python 3.11+ and
ImageMagick. It checks each palette contract, compares generated files byte
for byte, parses the structured outputs, verifies image sizes and original
hashes, and checks local documentation links. The generator validates every
palette before writing any file.

The [tests](tests/test_chrolomi.py) cover invalid inputs, duplicate keys,
contrast failures, ANSI slot order, shell syntax and propagation from a palette
to the generated output. Install `jsonschema` and Zsh for the optional external
schema and shell checks. The [CI workflow](.github/workflows/validate.yml)
installs both, regenerates the outputs and rasterizes every SVG with librsvg.
[Contributor setup](CONTRIBUTING.md) lists the commands.

Contrast uses [WCAG relative luminance](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html)
on opaque sRGB colors. The 60 checks per flavor use unrounded ratios.

| Foreground | Background | Minimum |
| --- | --- | ---: |
| Primary, secondary and muted text | Background, surface, elevated, overlay | 4.5∶1 |
| Eight syntax colors, accent and hover | Background, surface, elevated | 4.5∶1 |
| Accent as a control | Overlay | 3∶1 |
| Main text | Selection | 4.5∶1 |
| Button label | Accent and hover | 4.5∶1 |
| Background as cursor text | Cursor | 4.5∶1 |
| Thirteen ANSI foregrounds | Background | 4.5∶1 |

Terminal applications can freely combine colors. ANSI black, white and bright
white are endpoint colors and are excluded from the foreground guarantee.
Borders are decorative. Keep visible focus indicators and labels alongside color.
Transparency, inactive windows, application overrides, display profiles and
custom highlighting can change the result. These tests do not certify an entire UI.

## Application checks

All 14 listed ports are implemented. The table records the checks completed on
Linux for the four flavors. Untested behavior is in the last column. There are
no planned-only ports in the install list.

| Port | Local check | Still to verify |
| --- | --- | --- |
| Kitty | 0.51.1 config parser, background and parse errors | Rendering and tab colors |
| Alacritty | 0.17.0 migration dry run, TOML and individual color assignments | Live configuration import and rendering |
| Ghostty | 1.4.0 `+validate-config`, named theme loading and 16 ANSI readbacks | Window rendering |
| Windows Terminal | Scheme keys, cursor and 16 ANSI mappings | Windows import and rendering |
| VS Code | Code - OSS 1.138.0 extension discovery, manifest, workbench, syntax and ANSI mappings | Microsoft VS Code and rendered editor |
| Neovim | 0.13.0 headless colorscheme load, name and ANSI readback | Plugin overrides |
| Hyprland | 0.57.2 Lua module import and config verification | Live compositor, legacy Hyprlang .conf |
| Waybar | GTK 3 CSS parsing | Waybar modules and stylesheet precedence |
| Quickshell | QML lint and offscreen shell load with color reads | Panel layout and live session |
| KDE | KConfig 6.32 readback and RGB checks | Plasma rendering |
| GTK | GTK 3.24 CSS parser | Widget coverage across themes |
| Fish | 4.9.3 theme selection and variable readback | Terminal-specific rendering |
| Bash | 5.3.20 syntax and truecolor prompt expansion | Prompt frameworks and line wrapping |
| Zsh | 5.9.2 syntax and truecolor prompt expansion | Prompt frameworks and line wrapping |

Run `python3 scripts/native.py` with the Linux programs listed above on PATH.
It uses temporary profiles and needs the system Python GObject bindings,
GTK 3, Qt 6 tools (`qmllint`), `qs`, `kreadconfig6` and the `code` CLI.
Waybar and Windows Terminal are covered by stylesheet or data checks and
are not launched. This extra suite is separate from the portable CI checks.

For a visual review, open the target app with the matching flavor and an
opaque background. Compare selections, comments, warnings, cursor text and
inactive controls against the [reference colors](README.md#color-reference).
In a terminal run `bash scripts/ansi.sh` to compare both rows of ANSI swatches.
The generated SVGs are illustrations, so record actual behavior separately
when reporting issues.

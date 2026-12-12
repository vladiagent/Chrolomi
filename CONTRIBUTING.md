# Contributing to Chrolomi

For a bug report, include the flavor, app and version, operating system and
a short reproduction. Mention transparency, custom highlights and other
overrides. Remove private paths and personal data from screenshots.
Follow the [code of conduct](CODE_OF_CONDUCT.md).

## Work on a local copy

Generation uses the Python 3.11+ standard library. The full test suite also
uses Bash, Zsh, ImageMagick with WebP support and the Python package
`jsonschema`. Run these commands from the repository root in a development
environment.

```sh
python3 -m pip install 'jsonschema>=4.18,<5'
python3 scripts/generate.py
python3 scripts/generate.py --check
python3 -m unittest discover -s tests -v
python3 scripts/validate.py
```

See [testing notes](TESTING.md) for native application checks. Review the
generated diff alongside the source change. Include both in your contribution.

## Change a palette

The four files in [palettes](palettes/) are the only color definitions.
`colors.text` supplies the main foreground. Keep distinct syntax hues and the
standard ANSI slot order. Discuss color changes with the maintainer and get
approval before changing the established swatches. Include the affected contrast
ratios and a before/after comparison. Run `python3 scripts/palette.py` for a
quick check.

The [palette contract](scripts/palette.py) generates the
[JSON Schema](scripts/palette.schema.json). Change the contract first if a new
token is needed. Use uppercase `#RRGGBB` strings. A component should refer to a
token by name instead of embedding its current value.

## Add a port

1. Map tokens to the app’s settings in [ports.py](scripts/ports.py). Register the
   renderer in `render()` so all four flavors are produced.
2. Add install commands, config and the verified scope in [ports.json](scripts/ports.json).
   Use `{id}` for lowercase filenames and `{name}` for the display name. Document
   which app settings take precedence and whether a restart is needed.
3. Add portable checks in [validate.py](scripts/validate.py) and regression tests
   under [tests](tests/). Where possible, exercise the app in a temporary profile
   in [native.py](scripts/native.py). Record the version and limits in [TESTING.md](TESTING.md).
4. Regenerate and inspect every flavor. Submit a port as implemented once it
   produces usable files. Label untested behavior explicitly. Keep proposals out
   of the installation table until files are available.

## Artwork and documentation

The spiral mark follows an unfurling fern. The banner uses Google Sans outlines
at weights 640 and 430 for its wordmark and tagline. The font license and
editable SVG paths are in [branding](scripts/branding/). Edit these paths or
[art.py](scripts/art.py) for branding. [workspace.py](scripts/workspace.py)
renders the terminal and editor examples. Check all SVGs at README width,
including Dew on a light background.

The generator owns `assets/`, `ports/`, the schema and the marked block in
README.md. Wallpaper exports are rebuilt separately. Document the source,
dimensions and redistribution terms for any new image in the
[wallpaper notes](wallpapers/README.md).

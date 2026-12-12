# Chrolomi for Fish

Shell load tested. See [testing notes](../../TESTING.md) for scope and limitations.

Run from the root of a [Chrolomi checkout](../../README.md#install). Back up existing files before copying.
These examples use Fern. Replace `fern` or `Fern` with the matching flavor name, preserving case.

Copy the theme, then run the line below in Fish to try it. Add that line to config.fish to load it at startup. The terminal controls the background.

```sh
mkdir -p ~/.config/fish/themes
cp ports/fish/chrolomi-fern.theme ~/.config/fish/themes/
```

```
fish_config theme choose chrolomi-fern
```

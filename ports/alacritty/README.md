# Chrolomi for Alacritty

TOML parsed · migration dry run tested. See [testing notes](../../TESTING.md) for scope and limitations.

Run from the root of a [Chrolomi checkout](../../README.md#install). Back up existing files before copying.
These examples use Fern. Replace `fern` or `Fern` with the matching flavor name, preserving case.

Copy the theme and add the import to [Alacritty’s TOML configuration](https://alacritty.org/config-alacritty.html). Merge it into the existing general.import array if present. Local color settings override imports.

```sh
mkdir -p ~/.config/alacritty
cp ports/alacritty/fern.toml ~/.config/alacritty/chrolomi.toml
```

```
[general]
import = ["~/.config/alacritty/chrolomi.toml"]
```

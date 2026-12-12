# Chrolomi for Kitty

Config parser tested. See [testing notes](../../TESTING.md) for scope and limitations.

Run from the root of a [Chrolomi checkout](../../README.md#install). Back up existing files before copying.
These examples use Fern. Replace `fern` or `Fern` with the matching flavor name, preserving case.

Copy the theme, then add the include line below to kitty.conf after other color settings. Reload Kitty.

```sh
mkdir -p ~/.config/kitty
cp ports/kitty/fern.conf ~/.config/kitty/chrolomi.conf
```

```
include chrolomi.conf
```

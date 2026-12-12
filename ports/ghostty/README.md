# Chrolomi for Ghostty

Named theme and ANSI colors verified. See [testing notes](../../TESTING.md) for scope and limitations.

Run from the root of a [Chrolomi checkout](../../README.md#install). Back up existing files before copying.
These examples use Fern. Replace `fern` or `Fern` with the matching flavor name, preserving case.

Copy the file to the [user theme directory](https://ghostty.org/docs/features/theme), then set the theme in your Ghostty config and reload. If XDG_CONFIG_HOME is set, use it in place of ~/.config.

```sh
mkdir -p ~/.config/ghostty/themes
cp ports/ghostty/fern.conf ~/.config/ghostty/themes/chrolomi-fern
```

```
theme = chrolomi-fern
```

# Chrolomi for Waybar

GTK CSS parsed · Waybar untested. See [testing notes](../../TESTING.md) for scope and limitations.

Run from the root of a [Chrolomi checkout](../../README.md#install). Back up existing files before copying.
These examples use Fern. Replace `fern` or `Fern` with the matching flavor name, preserving case.

Import the stylesheet at the top of style.css and restart Waybar. Later rules can override the bar, workspace, battery and tooltip colors.

```sh
mkdir -p ~/.config/waybar
cp ports/waybar/fern.css ~/.config/waybar/chrolomi.css
```

```
@import url("chrolomi.css");
```

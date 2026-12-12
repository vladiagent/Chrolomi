# Chrolomi for Hyprland

Lua config verified · legacy format untested. See [testing notes](../../TESTING.md) for scope and limitations.

Run from the root of a [Chrolomi checkout](../../README.md#install). Back up existing files before copying.
These examples use Fern. Replace `fern` or `Fern` with the matching flavor name, preserving case.

Use the Lua config format. Load the module from hyprland.lua after the general settings to apply the window borders and shadow. For older Hyprlang configurations, see the legacy file in this port.

```sh
mkdir -p ~/.config/hypr
cp ports/hyprland/fern.lua ~/.config/hypr/chrolomi.lua
```

```
require("chrolomi")
```

## Legacy Hyprlang

For Hyprland installations using Hyprlang with nested shadow settings, copy
`ports/hyprland/fern.conf` into `~/.config/hypr/` and append
`source = ~/.config/hypr/fern.conf` to `hyprland.conf`. This variant is untested.
Use only the file matching your configuration language.

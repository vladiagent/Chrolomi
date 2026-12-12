*WARNING - CHROLOMI IS STILL IN PUBLIC BETA!*


<p align="center">
  <img src="assets/banner.svg" width="100%" alt="chrolomi — Naturally digital.">
</p>

<p align="center">
  <a href="#flavors">Flavors</a> ·
  <a href="#install">Install</a> ·
  <a href="#color-reference">Colors</a> ·
  <a href="#wallpapers">Wallpapers</a> ·
  <a href="CONTRIBUTING.md">Contribute</a>
</p>

Chrolomi is an independent color scheme for terminals, editors and desktops.
It began with [a photograph of ferns](wallpapers/fern/3840x2160.jpg). The pale tips
of the fronds inspired the signature sage, `#91A88E`. In the editor, blue marks
functions, violet picks out keywords and warm apricot carries numbers.

[![Fern in Bash and a Python editor, showing the ANSI test and Chrolomi’s contrast calculation](assets/previews/fern-workspace.svg)](assets/previews/fern-workspace.svg)

*Fern · Bash and Python.* These SVG illustrations use the actual theme colors,
the [ANSI test](scripts/ansi.sh) and the [palette checker](scripts/palette.py).

## Flavors

<p align="center">
  <a href="assets/previews/dew-workspace.svg"><img src="assets/previews/dew.svg" width="49%" alt="Dew syntax and ANSI swatches"></a>
  <a href="assets/previews/fern-workspace.svg"><img src="assets/previews/fern.svg" width="49%" alt="Fern syntax and ANSI swatches"></a>
  <a href="assets/previews/canopy-workspace.svg"><img src="assets/previews/canopy.svg" width="49%" alt="Canopy syntax and ANSI swatches"></a>
  <a href="assets/previews/midnight-workspace.svg"><img src="assets/previews/midnight.svg" width="49%" alt="Midnight syntax and ANSI swatches"></a>
</p>

| Palette | Character | See it in use |
| --- | --- | --- |
| [**Dew**](palettes/dew.json) | Pale morning light with dark ink and cool greens | [Terminal](assets/previews/dew-terminal.svg) · [Editor](assets/previews/dew-editor.svg) |
| [**Fern**](palettes/fern.json) | The flagship pairing of sage and charcoal | [Terminal](assets/previews/fern-terminal.svg) · [Editor](assets/previews/fern-editor.svg) |
| [**Canopy**](palettes/canopy.json) | Deep woodland shadows with a blue-green edge | [Terminal](assets/previews/canopy-terminal.svg) · [Editor](assets/previews/canopy-editor.svg) |
| [**Midnight**](palettes/midnight.json) | Near-black surfaces for AMOLED displays | [Terminal](assets/previews/midnight-terminal.svg) · [Editor](assets/previews/midnight-editor.svg) |

<!-- generated -->
## Install

Start in the root of your local copy. All 14 ports include ready-to-use files for all four flavors.
Pick a guide below. Each one uses Fern and shows how to switch flavors.

To try Fern in a new Kitty window without changing your settings, run

```sh
kitty --config ports/kitty/fern.conf
```

| Installation guide | Verification |
| --- | --- |
| [Kitty](ports/kitty/README.md) | Config parser tested |
| [Alacritty](ports/alacritty/README.md) | TOML parsed · migration dry run tested |
| [Ghostty](ports/ghostty/README.md) | Named theme and ANSI colors verified |
| [Windows Terminal](ports/windows-terminal/README.md) | JSON checked · Windows untested |
| [VS Code](ports/vscode/README.md) | Code - OSS detected extension · UI untested |
| [Neovim](ports/neovim/README.md) | Headless load tested |
| [Hyprland](ports/hyprland/README.md) | Lua config verified · legacy format untested |
| [Waybar](ports/waybar/README.md) | GTK CSS parsed · Waybar untested |
| [Quickshell](ports/quickshell/README.md) | QML lint and offscreen load tested |
| [KDE Plasma](ports/kde/README.md) | KConfig parsed · UI untested |
| [GTK 3](ports/gtk/README.md) | GTK CSS parsed · UI untested |
| [Fish](ports/fish/README.md) | Shell load tested |
| [Bash](ports/bash/README.md) | Prompt expansion tested |
| [Zsh](ports/zsh/README.md) | Prompt expansion tested |

See [testing notes](TESTING.md) for coverage, versions and limitations.

## Color reference

Each flavor has one source file. `text` is the primary foreground. The syntax swatches above run from red through pink in the order shown below.

<details><summary>Interface and syntax</summary>

| Token | [Dew](palettes/dew.json) | [Fern](palettes/fern.json) | [Canopy](palettes/canopy.json) | [Midnight](palettes/midnight.json) |
| --- | --- | --- | --- | --- |
| `background` | `#F3F6F0` | `#141815` | `#0D1716` | `#030405` |
| `surface` | `#FAFCF8` | `#1F2521` | `#142421` | `#0E1012` |
| `elevated` | `#E8EEE5` | `#282F2A` | `#1C302B` | `#181B1E` |
| `overlay` | `#DDE6DB` | `#343D36` | `#283F38` | `#24282C` |
| `border` | `#B5C5B6` | `#424D44` | `#39544A` | `#353B3E` |
| `text` | `#233329` | `#EAF0E8` | `#E1F0E9` | `#DDE3E4` |
| `secondary` | `#3F5047` | `#C2CCC2` | `#B1CAC1` | `#B5BEC4` |
| `muted` | `#56665A` | `#A0ADA2` | `#92B0A4` | `#939EA4` |
| `accent` | `#46694D` | `#91A88E` | `#82B59E` | `#93AFA3` |
| `accentHover` | `#35583D` | `#ACC3A8` | `#9DCCB7` | `#ABC6BA` |
| `onAccent` | `#F9FCF6` | `#101810` | `#081A14` | `#060E0B` |
| `selection` | `#C4DCC7` | `#3D5545` | `#2A5148` | `#314744` |
| `cursor` | `#365E43` | `#BED7B5` | `#9DDEC1` | `#ABCFBD` |
| `red` | `#A03F48` | `#E89996` | `#E79389` | `#D88E94` |
| `orange` | `#964B25` | `#E9B18A` | `#DDA379` | `#DCAC8F` |
| `yellow` | `#805E15` | `#E1C88D` | `#E1C782` | `#D1BC8B` |
| `green` | `#346B48` | `#9FC59B` | `#8FC595` | `#97B69A` |
| `cyan` | `#206C72` | `#8EC9C2` | `#7AC7C7` | `#89BCBC` |
| `blue` | `#395E94` | `#98B8DB` | `#8FB6D8` | `#91AED6` |
| `purple` | `#74518C` | `#BBA9D9` | `#B4A6D7` | `#B6A5D3` |
| `pink` | `#944369` | `#D9A3BD` | `#D698B3` | `#D29EBC` |

</details>

<details><summary>ANSI terminal</summary>

| Token | [Dew](palettes/dew.json) | [Fern](palettes/fern.json) | [Canopy](palettes/canopy.json) | [Midnight](palettes/midnight.json) |
| --- | --- | --- | --- | --- |
| 0 · `black` | `#25342F` | `#262D29` | `#1A2E29` | `#191C20` |
| 1 · `red` | `#A03F48` | `#E89996` | `#E79389` | `#D88E94` |
| 2 · `green` | `#346B48` | `#9FC59B` | `#8FC595` | `#97B69A` |
| 3 · `yellow` | `#805E15` | `#E1C88D` | `#E1C782` | `#D1BC8B` |
| 4 · `blue` | `#395E94` | `#98B8DB` | `#8FB6D8` | `#91AED6` |
| 5 · `purple` | `#74518C` | `#BBA9D9` | `#B4A6D7` | `#B6A5D3` |
| 6 · `cyan` | `#206C72` | `#8EC9C2` | `#7AC7C7` | `#89BCBC` |
| 7 · `white` | `#D1DCD1` | `#D4DCD1` | `#C4DAD1` | `#C9D0D6` |
| 8 · `brightBlack` | `#56665A` | `#94A298` | `#89A89F` | `#88959C` |
| 9 · `brightRed` | `#B43649` | `#F5AFAC` | `#F4A69E` | `#EAADB1` |
| 10 · `brightGreen` | `#227040` | `#B9DCAC` | `#A7DEAE` | `#AFCFAF` |
| 11 · `brightYellow` | `#90540A` | `#F0D99F` | `#F1D794` | `#E2D19E` |
| 12 · `brightBlue` | `#265EAB` | `#B1CEEE` | `#A6CEF2` | `#ACC7E7` |
| 13 · `brightPurple` | `#80429C` | `#D3BDED` | `#CBBCEB` | `#C9B9EE` |
| 14 · `brightCyan` | `#006E77` | `#A5DFD5` | `#94E0DE` | `#A3D4D4` |
| 15 · `brightWhite` | `#FDFEFC` | `#F5F8F3` | `#ECADC4` | `#E9EEEF` |

</details>

### Contrast against the background

| Flavor | Text | Secondary | Muted | Accent |
| --- | ---: | ---: | ---: | ---: |
| Dew | 12.21∶1 | 7.86∶1 | 5.59∶1 | 5.68∶1 |
| Fern | 15.48∶1 | 10.85∶1 | 7.68∶1 | 7.00∶1 |
| Canopy | 15.50∶1 | 10.50∶1 | 7.79∶1 | 7.86∶1 |
| Midnight | 15.81∶1 | 10.87∶1 | 7.49∶1 | 8.70∶1 |
<!-- /generated -->

The [test notes](TESTING.md) cover the other color pairs, thresholds and exceptions.

## Wallpapers

<p align="center">
  <a href="wallpapers/dew/3840x2160.jpg"><img src="wallpapers/dew/preview.jpg" width="49%" alt="Dew · droplets on a backlit frond"></a>
  <a href="wallpapers/fern/3840x2160.jpg"><img src="wallpapers/fern/preview.jpg" width="49%" alt="Fern · the original photograph"></a>
  <a href="wallpapers/canopy/3840x2160.jpg"><img src="wallpapers/canopy/preview.jpg" width="49%" alt="Canopy · layered foliage"></a>
  <a href="wallpapers/midnight/3840x2160.jpg"><img src="wallpapers/midnight/preview.jpg" width="49%" alt="Midnight · a curled fiddlehead"></a>
</p>

| Wallpaper | Desktop | Mobile |
| --- | --- | --- |
| Dew | [1920 × 1080](wallpapers/dew/1920x1080.jpg) · [3840 × 2160](wallpapers/dew/3840x2160.jpg) | [1080 × 2340](wallpapers/dew/1080x2340.jpg) |
| Fern | [1920 × 1080](wallpapers/fern/1920x1080.jpg) · [3840 × 2160 original](wallpapers/fern/3840x2160.jpg) | [1080 × 2340](wallpapers/fern/1080x2340.jpg) |
| Canopy | [1920 × 1080](wallpapers/canopy/1920x1080.jpg) · [3840 × 2160](wallpapers/canopy/3840x2160.jpg) | [1080 × 2340](wallpapers/canopy/1080x2340.jpg) |
| Midnight | [1920 × 1080](wallpapers/midnight/1920x1080.jpg) · [3840 × 2160](wallpapers/midnight/3840x2160.jpg) | [1080 × 2340](wallpapers/midnight/1080x2340.jpg) |

Fern preserves the supplied 4K photograph byte for byte. The other three designs
are upscaled from 1672 × 941 originals. Portrait versions use individual crops.
See [sources and usage notes](wallpapers/README.md).

## Contribute

A new port starts with a mapping from the [palette tokens](#color-reference)
to application settings. For a rendering issue, include the app version, flavor
and the smallest configuration that reproduces it. The [contribution guide](CONTRIBUTING.md)
explains how to generate files, run the checks and document results.

## License

The palettes, software, documentation and original project graphics use the
[MIT license](LICENSE). The banner uses outlined Google Sans lettering
([SIL Open Font License](scripts/branding/OFL.txt)). The Fern photograph and
its crops have **no confirmed redistribution license**. Check
[wallpaper provenance](wallpapers/README.md) before sharing them.

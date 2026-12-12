# Chrolomi for Neovim

Headless load tested. See [testing notes](../../TESTING.md) for scope and limitations.

Run from the root of a [Chrolomi checkout](../../README.md#install). Back up existing files before copying.
These examples use Fern. Replace `fern` or `Fern` with the matching flavor name, preserving case.

Copy the colorscheme and add the two lines below to init.lua. Use a truecolor terminal.

```sh
mkdir -p ~/.config/nvim/colors
cp ports/neovim/colors/chrolomi-fern.lua ~/.config/nvim/colors/
```

```
vim.opt.termguicolors = true
vim.cmd.colorscheme('chrolomi-fern')
```

# Chrolomi for Zsh

Prompt expansion tested. See [testing notes](../../TESTING.md) for scope and limitations.

Run from the root of a [Chrolomi checkout](../../README.md#install). Back up existing files before copying.
These examples use Fern. Replace `fern` or `Fern` with the matching flavor name, preserving case.

Copy the prompt, then source it at the end of ~/.zshrc after any theme plugins. Start an interactive Zsh session with [prompt expansion](https://zsh.sourceforge.io/Doc/Release/Prompt-Expansion.html) enabled (PROMPT_PERCENT). It sets only PROMPT. Use a matching truecolor terminal theme for the background.

```sh
mkdir -p ~/.config/chrolomi
cp ports/zsh/fern.zsh ~/.config/chrolomi/
```

```
source "$HOME/.config/chrolomi/fern.zsh"
```

# Chrolomi for Bash

Prompt expansion tested. See [testing notes](../../TESTING.md) for scope and limitations.

Run from the root of a [Chrolomi checkout](../../README.md#install). Back up existing files before copying.
These examples use Fern. Replace `fern` or `Fern` with the matching flavor name, preserving case.

Copy the prompt, then source it at the end of ~/.bashrc. Start an interactive Bash session. The prompt shows user, host, working directory and shell privilege. It sets only PS1. Use a matching truecolor terminal theme for the background.

```sh
mkdir -p ~/.config/chrolomi
cp ports/bash/fern.bash ~/.config/chrolomi/
```

```
source "$HOME/.config/chrolomi/fern.bash"
```

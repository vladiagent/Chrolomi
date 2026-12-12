# Chrolomi for VS Code

Code - OSS detected extension · UI untested. See [testing notes](../../TESTING.md) for scope and limitations.

Run from the root of a [Chrolomi checkout](../../README.md#install). Back up existing files before copying.
These examples use Fern. Replace `fern` or `Fern` with the matching flavor name, preserving case.

Install this local color theme extension for desktop VS Code on Linux or macOS. Restart VS Code and select Chrolomi Fern under Preferences → Color Theme. The extension includes all four flavors.

```sh
mkdir -p ~/.vscode/extensions/vladiagent.chrolomi-0.1.0
cp -R ports/vscode/package.json ports/vscode/themes ~/.vscode/extensions/vladiagent.chrolomi-0.1.0/
```

For Code - OSS, use its extensions directory instead (usually `~/.vscode-oss/extensions`).
On Windows, copy `package.json` and the `themes` folder into
`%USERPROFILE%\.vscode\extensions\vladiagent.chrolomi-0.1.0`.

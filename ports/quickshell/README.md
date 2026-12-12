# Chrolomi for Quickshell

QML lint and offscreen load tested. See [testing notes](../../TESTING.md) for scope and limitations.

Run from the root of a [Chrolomi checkout](../../README.md#install). Back up existing files before copying.
These examples use Fern. Replace `fern` or `Fern` with the matching flavor name, preserving case.

Place Chrolomi.qml beside shell.qml. Instantiate the palette inside your root component. Bind existing components to its properties, such as scheme.accent.

```sh
mkdir -p ~/.config/quickshell
cp ports/quickshell/Fern.qml ~/.config/quickshell/Chrolomi.qml
```

```
Chrolomi { id: scheme }
// Inside a panel
// color: scheme.background
```

For a named shell, use its own config directory. QML reserves `on...` for signals,
so `onAccent` is exposed as `accentText`. ANSI properties use names such as
`ansiBrightRed`. This module supplies colors to your own components.

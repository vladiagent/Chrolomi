# Chrolomi for GTK 3

GTK CSS parsed · UI untested. See [testing notes](../../TESTING.md) for scope and limitations.

Run from the root of a [Chrolomi checkout](../../README.md#install). Back up existing files before copying.
These examples use Fern. Replace `fern` or `Fern` with the matching flavor name, preserving case.

Add the import at the top of gtk.css and reopen GTK 3 applications. This is a color override for common widgets. GTK 4 and libadwaita are outside its scope.

```sh
mkdir -p ~/.config/gtk-3.0
cp ports/gtk/fern.css ~/.config/gtk-3.0/chrolomi.css
```

```
@import url("chrolomi.css");
```

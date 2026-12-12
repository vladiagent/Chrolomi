# Chrolomi for Windows Terminal

JSON checked · Windows untested. See [testing notes](../../TESTING.md) for scope and limitations.

Run from the root of a [Chrolomi checkout](../../README.md#install). Back up existing files before copying.
These examples use Fern. Replace `fern` or `Fern` with the matching flavor name, preserving case.

From PowerShell, copy the scheme object with this command. Paste it into the schemes array in settings.json, preserving existing objects. Add the property below to your chosen profile.

```powershell
Get-Content -Raw ports/windows-terminal/fern.json | Set-Clipboard
```

```
"colorScheme": "Chrolomi Fern"
```

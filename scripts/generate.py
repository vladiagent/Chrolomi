"""Run without flags to regenerate, or use --check to verify a checkout."""
import argparse
import json
from palette import ROOT, UI, SYNTAX, ANSI, read_all, require, contrast, schema
from ports import render, manifest, encoded
from workspace import views
from art import logo, banner, preview


def install(port, info):
    sample = {k: v.replace("{id}", "fern").replace("{name}", "Fern") for k, v in info.items()}
    shell = "powershell" if port == "windows-terminal" else "sh"
    doc = f"""# Chrolomi for {info['name']}

{info['status']}. See [testing notes](../../TESTING.md) for scope and limitations.

Run from the root of a [Chrolomi checkout](../../README.md#install). Back up existing files before copying.
These examples use Fern. Replace `fern` or `Fern` with the matching flavor name, preserving case.

{sample['setup']}

```{shell}
{sample['command']}
```
"""
    if "config" in info:
        doc += f"\n```\n{sample['config']}\n```\n"
    if port == "hyprland":
        doc += """
## Legacy Hyprlang

For Hyprland installations using Hyprlang with nested shadow settings, copy
`ports/hyprland/fern.conf` into `~/.config/hypr/` and append
`source = ~/.config/hypr/fern.conf` to `hyprland.conf`. This variant is untested.
Use only the file matching your configuration language.
"""
    if port == "quickshell":
        doc += """
For a named shell, use its own config directory. QML reserves `on...` for signals,
so `onAccent` is exposed as `accentText`. ANSI properties use names such as
`ansiBrightRed`. This module supplies colors to your own components.
"""
    if port == "vscode":
        doc += """
For Code - OSS, use its extensions directory instead (usually `~/.vscode-oss/extensions`).
On Windows, copy `package.json` and the `themes` folder into
`%USERPROFILE%\\.vscode\\extensions\\vladiagent.chrolomi-0.1.0`.
"""
    return doc


def table(palettes, ports):
    content = [
        "## Install", "",
        f"Start in the root of your local copy. All {len(ports)} ports include ready-to-use files for all four flavors.",
        "Pick a guide below. Each one uses Fern and shows how to switch flavors.", "",
        "To try Fern in a new Kitty window without changing your settings, run", "",
        "```sh", "kitty --config ports/kitty/fern.conf", "```", "",
        "| Installation guide | Verification |", "| --- | --- |",
    ]
    for slug, info in ports.items():
        content.append(f"| [{info['name']}](ports/{slug}/README.md) | {info['status']} |")
    content.extend(["", "See [testing notes](TESTING.md) for coverage, versions and limitations.", "",
                    "## Color reference", "",
                    "Each flavor has one source file. `text` is the primary foreground. "
                    "The syntax swatches above run from red through pink in the order shown below.", ""])
    header = "| Token | " + " | ".join(f"[{p['name']}](palettes/{s}.json)" for s, p in palettes.items()) + " |"
    for label, group, keys in [("Interface and syntax", "colors", UI + SYNTAX), ("ANSI terminal", "ansi", ANSI)]:
        content += [f"<details><summary>{label}</summary>", "", header, "| --- | --- | --- | --- | --- |"]
        for i, token in enumerate(keys):
            values = " | ".join(f"`{p[group][token]}`" for p in palettes.values())
            idx = f"{i} · " if group == "ansi" else ""
            content.append(f"| {idx}`{token}` | {values} |")
        content += ["", "</details>", ""]
    content += ["### Contrast against the background", "",
                "| Flavor | Text | Secondary | Muted | Accent |", "| --- | ---: | ---: | ---: | ---: |"]
    for p in palettes.values():
        c = p["colors"]
        values = " | ".join(f"{contrast(c[k], c['background']):.2f}∶1"
                            for k in ("text", "secondary", "muted", "accent"))
        content.append(f"| {p['name']} | {values} |")
    return "\n".join(content)


def outputs(palettes):
    ports = json.loads((ROOT / "scripts/ports.json").read_text())
    c = palettes["fern"]["colors"]
    files = {
        "scripts/palette.schema.json": encoded(schema()),
        "assets/logo.svg": logo(c["accent"]),
        "assets/logo-light.svg": logo(c["text"]),
        "assets/logo-dark.svg": logo(palettes["dew"]["colors"]["accent"]),
        "assets/banner.svg": banner(c),
        "ports/vscode/package.json": manifest(palettes),
    }
    for slug, p in palettes.items():
        files[f"assets/previews/{slug}.svg"] = preview(p)
        for kind, data in views(p).items():
            files[f"assets/previews/{slug}-{kind}.svg"] = data
        for path, data in render(slug, p).items():
            files["ports/" + path] = data
    for port, info in ports.items():
        files[f"ports/{port}/README.md"] = install(port, info)
    start, end = "<!-- generated -->", "<!-- /generated -->"
    readme = (ROOT / "README.md").read_text()
    require(readme.count(start) == readme.count(end) == 1 and readme.index(start) < readme.index(end),
            "expected one generated section in README.md")
    files["README.md"] = (readme.split(start)[0] + start + "\n" + table(palettes, ports) +
                          "\n" + end + readme.split(end)[1])
    return files


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    files = outputs(read_all())
    stale = []
    for path, data in files.items():
        target = ROOT / path
        if not target.is_file() or target.read_bytes() != data.encode():
            if args.check:
                stale.append(path)
            else:
                target.parent.mkdir(exist_ok=True, parents=True)
                target.write_bytes(data.encode())
    require(not stale, "run python3 scripts/generate.py to refresh: " + ", ".join(stale))
    print(f"{len(files)} outputs {'verified' if args.check else 'generated'}")

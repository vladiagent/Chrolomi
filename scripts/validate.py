"""Portable checks for a clean checkout. Use native.py for application tests."""
import configparser
import hashlib
import json
import re
import shutil
import subprocess
import tomllib
from xml.etree import ElementTree

from generate import outputs
from palette import ROOT, UI, SYNTAX, ANSI, read_all, require, rgb, unique


def read(path):
    return (ROOT / path).read_text(encoding="utf-8")


def obj(path):
    return json.loads(read(path), object_pairs_hook=unique)


def check_port(slug, p):
    def port(path):
        return read("ports/" + path)

    c, a = p["colors"], p["ansi"]
    allowed = set(c.values()) | set(a.values())
    kitty = dict(line.split() for line in port(f"kitty/{slug}.conf").splitlines())
    require(all(v in allowed for v in kitty.values()), "unknown Kitty color")
    require([kitty[f"color{i}"] for i in range(16)] == [a[k] for k in ANSI], "Kitty ANSI")
    require(kitty["foreground"] == c["text"] and kitty["background"] == c["background"], "Kitty colors")
    alacritty = tomllib.loads(port(f"alacritty/{slug}.toml"))["colors"]
    require(alacritty["primary"] == {"background": c["background"], "foreground": c["text"]} and
            alacritty["cursor"] == {"cursor": c["cursor"], "text": c["background"]} and
            alacritty["selection"] == {"background": c["selection"], "text": c["text"]}, "Alacritty UI")
    names = "black red green yellow blue magenta cyan white".split()
    for offset, group in [(0, "normal"), (8, "bright")]:
        require(alacritty[group] == {key: a[ANSI[offset+i]] for i, key in enumerate(names)},
                f"Alacritty {group}")
    ghost = port(f"ghostty/{slug}.conf").splitlines()
    colors = {"background": c["background"], "foreground": c["text"],
              "cursor-color": c["cursor"], "cursor-text": c["background"],
              "selection-background": c["selection"], "selection-foreground": c["text"]}
    require(unique(row.split(" = ") for row in ghost[:6]) == colors, "Ghostty UI")
    require(ghost[6:] == [f"palette = {i}={a[k]}" for i, k in enumerate(ANSI)], "Ghostty ANSI")
    bash = port(f"bash/{slug}.bash")
    zsh = port(f"zsh/{slug}.zsh")
    for token in ("accent", "blue", "green"):
        triple = ";".join(map(str, rgb(c[token])))
        require(rf"\[\e[38;2;{triple}m\]" in bash, f"Bash {token}")
        require(f"%F{{{c[token]}}}" in zsh, f"Zsh {token}")
    wt = obj(f"ports/windows-terminal/{slug}.json")
    require(set(wt) == set(ANSI + ["name", "background", "foreground", "selectionBackground", "cursorColor"]),
            "Windows Terminal fields")
    require(all(wt[k] == a[k] for k in ANSI) and wt["cursorColor"] == c["cursor"], "Terminal mapping")

    vs = obj(f"ports/vscode/themes/{slug}.json")
    require(vs["type"] == p["mode"] and vs["colors"]["editor.background"] == c["background"], "VS Code mode")
    for key in ANSI:
        mapped = key[0].upper() + key[1:]
        require(vs["colors"]["terminal.ansi"+mapped.replace("Purple", "Magenta")] == a[key],
                f"VS Code ANSI {key}")
    require(all(v[:7] in allowed for v in vs["colors"].values()), "unknown workbench color")
    require(all(item["scope"] and item["settings"]["foreground"] in allowed
                for item in vs["tokenColors"]), "TextMate rules")
    require(set(vs["semanticTokenColors"].values()) <= allowed, "semantic highlighting")

    kde = configparser.ConfigParser()
    kde.read_string(port(f"kde/Chrolomi{p['name']}.colors"))
    triples = {rgb(v) for v in allowed}
    require(len(kde.sections()) == 9, "KDE groups")
    for group in kde.sections():
        if group != "General":
            for value in kde[group].values():
                require(tuple(map(int, value.split(","))) in triples, "KDE RGB")

    for app in ("gtk", "waybar"):
        css = port(f"{app}/{slug}.css")
        tokens = dict(re.findall(r"@define-color chrolomi_(\w+) (#[0-9A-F]{6});", css))
        require(tokens == c and set(re.findall(r"@chrolomi_(\w+)", css)) <= set(c), "CSS color dependency")
        require(css.count("{") == css.count("}") > 0, "CSS blocks")

    qml = port(f"quickshell/{p['name']}.qml")
    props = dict(re.findall(r'readonly property color (\w+): "(#[A-F0-9]+)"', qml))
    require(len(props) == len(UI + SYNTAX + ANSI) and props["accentText"] == c["onAccent"], "QML tokens")
    require(set(props.values()) == allowed, "QML color values")
    for ext in ("conf", "lua"):
        hypr = port(f"hyprland/{slug}.{ext}")
        require(hypr.count("{") == hypr.count("}") and c["accent"][1:] in hypr, "Hyprland borders")
    nvim = port(f"neovim/colors/chrolomi-{slug}.lua")
    require(nvim.count("vim.g.terminal_color_") == 16 and 'hl(0, "Normal",' in nvim, "Neovim")
    for i, key in enumerate(ANSI):
        require(f'vim.g.terminal_color_{i} = "{a[key]}"' in nvim, f"Neovim ANSI {key}")
    for line in port(f"fish/chrolomi-{slug}.theme").splitlines():
        require(re.fullmatch(r"fish_(pager_)?color_\w+ (?:[A-F0-9]{6} )?(?:--background=)?[A-F0-9]{6}", line),
                f"Fish setting {line}")


def wallpapers(palettes):
    root = ROOT / "wallpapers"
    identify = ["magick", "identify"] if shutil.which("magick") else ["identify"]
    expected = []
    for slug in palettes:
        for size in ("3840x2160", "1920x1080", "1080x2340", "800x450"):
            file = "preview.jpg" if size == "800x450" else size + ".jpg"
            expected.append((root / slug / file, "JPEG " + size))
        if slug != "fern":
            expected.append((root / slug / "original.webp", "WEBP 1672x941"))
    for path, size in expected:
        actual = subprocess.check_output([*identify, "-ping", "-format", "%m %wx%h", path], text=True)
        require(actual == size, f"unexpected image {path}: {actual}")
    for row in (root / "sources.sha256").read_text().splitlines():
        digest, path = row.split()
        require(hashlib.sha256((root / path).read_bytes()).hexdigest() == digest, f"modified source {path}")


def main():
    palettes = read_all()
    files = outputs(palettes)
    stale = [p for p, data in files.items() if not (ROOT / p).is_file() or (ROOT / p).read_bytes() != data.encode()]
    require(not stale, "run scripts/generate.py to refresh: " + ", ".join(stale))
    for folder in ("assets", "ports"):
        found = {str(f.relative_to(ROOT)) for f in (ROOT / folder).rglob("*") if f.is_file()}
        require(found <= files.keys(), f"unexpected outputs: {found - files.keys()}")
    for path in files:
        if path.endswith(".svg"):
            node = ElementTree.fromstring(read(path))
            require(node.tag == "{http://www.w3.org/2000/svg}svg" and "viewBox" in node.attrib, path)
            for element in node.iter():
                for attr, value in element.attrib.items():
                    if attr.endswith("href"):
                        require(value.startswith("#") and node.find(f".//*[@id='{value[1:]}']") is not None,
                                f"{path}: missing SVG reference {value}")
    for path in list(ROOT.glob("*.md")) + list((ROOT / "ports").glob("*/README.md")) + [ROOT / "wallpapers/README.md"]:
        targets = re.findall(r'\]\(([^)#]+)|(?:src|href)="([^"#]+)"', path.read_text())
        for markdown, html in targets:
            target = markdown or html
            if not target.startswith("https://"):
                require((path.parent / target).exists(), f"{path.name}: broken link {target}")

    manifest = obj("ports/vscode/package.json")
    themes = manifest["contributes"]["themes"]
    require(len(themes) == len(palettes), "VS Code manifest")
    for entry in themes:
        vs = obj("ports/vscode/" + entry["path"])
        require(entry["label"] == vs["name"], "mismatched theme name")
    for slug, p in palettes.items():
        check_port(slug, p)
    wallpapers(palettes)
    count = len(obj("scripts/ports.json"))
    print(f"Verified {len(files)} outputs, {count} ports, SVGs, Markdown links and wallpapers.")


if __name__ == "__main__":
    main()

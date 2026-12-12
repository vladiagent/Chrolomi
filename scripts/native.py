"""Optional parser and headless tests on a Linux workstation, in a temporary profile."""
import json
import os
import shutil
import subprocess
import tempfile
from pathlib import Path
from palette import ANSI, ROOT, read_all, require, rgb

PORTS = ROOT / "ports"


def test(slug, palette, home):
    c = palette["colors"]
    env = dict(os.environ, HOME=str(home), QT_QPA_PLATFORM="offscreen", XDG_RUNTIME_DIR=str(home))
    for key in ("BASH_ENV", "ENV", "ZDOTDIR", "VSCODE_IPC_HOOK_CLI"):
        env.pop(key, None)
    for key in ("CONFIG_HOME", "CACHE_HOME", "DATA_HOME", "STATE_HOME"):
        env["XDG_" + key] = str(home / key)

    def run(*cmd):
        result = subprocess.run(cmd, env=env, cwd=home, stdout=subprocess.PIPE,
                                stderr=subprocess.STDOUT, text=True, timeout=15)
        require(not result.returncode, f"{cmd[0]} failed: {result.stdout}")
        return result.stdout.strip()

    for shell, flags, script in [
        ("bash", ["--noprofile", "--norc"], 'source "$1" && printf "%s" "${PS1@P}"'),
        ("zsh", ["-f"], 'source "$1" && print -P -- "$PROMPT"'),
    ]:
        path = PORTS / shell / f"{slug}.{shell}"
        run(shell, *flags, "-n", path)
        out = run(shell, *flags, "-c", script, shell, path)
        for token in ("accent", "blue", "green"):
            color = ";".join(map(str, rgb(c[token])))
            require(f"\x1b[38;2;{color}m" in out, f"{shell} prompt: {token}")

    alacritty = PORTS / f"alacritty/{slug}.toml"
    migrated = run("alacritty", "migrate", "--dry-run", "-c", alacritty)
    require(c["text"] in migrated and c["background"] in migrated, "Alacritty dry run")
    ghost = PORTS / f"ghostty/{slug}.conf"
    out = run("ghostty", "+validate-config", f"--config-file={ghost}")
    require(not out, f"Ghostty: {out}")
    config = home / "CONFIG_HOME"
    themes = config / "ghostty/themes"
    themes.mkdir(parents=True)
    shutil.copy(ghost, themes / f"chrolomi-{slug}")
    (themes.parent / "config").write_text(f"theme = chrolomi-{slug}\n")
    resolved = run("ghostty", "+show-config", "--changes-only").lower().splitlines()
    for i, key in enumerate(ANSI):
        require(f"palette = {i}={palette['ansi'][key].lower()}" in resolved, f"Ghostty slot {i}")

    manifest = json.loads((PORTS / "vscode/package.json").read_text())
    extension = f"{manifest['publisher']}.{manifest['name']}"
    version = manifest["version"]
    extensions = home / "extensions"
    shutil.copytree(PORTS / "vscode", extensions / f"{extension}-{version}")
    out = run("code", "--user-data-dir", home / "code", "--extensions-dir", extensions,
              "--list-extensions", "--show-versions")
    require(f"{extension}@{version}" in out.splitlines(), "Code extension missing")

    fish = home / "CONFIG_HOME/fish/themes"
    fish.mkdir(parents=True)
    shutil.copy(PORTS / f"fish/chrolomi-{slug}.theme", fish)
    run("fish", "--no-config", "-c",
        f"fish_config theme choose chrolomi-{slug}; and test $fish_color_command[1] = {c['green'][1:]}")
    out = run("nvim", "--headless", "-u", "NONE", "-i", "NONE", "--cmd",
              "lua vim.opt.rtp:prepend([[" + str(PORTS / "neovim") + "]])",
              "-c", f"colorscheme chrolomi-{slug}", "-c",
              "lua print(vim.g.colors_name, vim.g.terminal_color_1)", "-c", "qall")
    require(out == f"chrolomi-{slug} {palette['ansi']['red']}", out)
    run("kitty", "+runpy", "from kitty.config import load_config; errors=[]; "
        f"o=load_config({str(PORTS / 'kitty' / (slug + '.conf'))!r},accumulate_bad_lines=errors); "
        f"assert not errors and int(o.background)==0x{c['background'][1:]},errors")
    hypr = config / "hypr"
    hypr.mkdir()
    shutil.copy(PORTS / f"hyprland/{slug}.lua", hypr / "chrolomi.lua")
    (hypr / "hyprland.lua").write_text('require("chrolomi")\n')
    require("config ok" in run("Hyprland", "--verify-config", "-c", hypr / "hyprland.lua"),
            "Hyprland config error")
    for folder in ["gtk", "waybar"]:
        run("python3", "-c", "import gi; gi.require_version('Gtk','3.0'); from gi.repository import Gtk; "
            f"Gtk.CssProvider().load_from_path({str(PORTS / folder / (slug + '.css'))!r})")
    bg = run("kreadconfig6", "--file", PORTS / f"kde/Chrolomi{slug.title()}.colors",
             "--group", "Colors:Window", "--key", "BackgroundNormal")
    require(bg == ",".join(map(str, rgb(c["surface"]))), "KDE surface mismatch")
    shutil.copy(PORTS / f"quickshell/{slug.title()}.qml", home / "Chrolomi.qml")
    (home / "shell.qml").write_text("""import QtQuick
import Quickshell
ShellRoot {
    Chrolomi { id: scheme }
    Component.onCompleted: Qt.callLater(() => {
        console.log(scheme.accent, scheme.accentText, scheme.ansiRed)
        Qt.quit()
    })
}
""")
    run("qmllint", home / "Chrolomi.qml")
    out = run("qs", "-p", home)
    expected = f"{c['accent']} {c['onAccent']} {palette['ansi']['red']}".lower()
    require(expected in out.lower(), out)
    print(f"{slug} passed Bash, Zsh, Fish, Alacritty, Ghostty, Code discovery, Neovim, Kitty, "
          "Hyprland Lua, GTK 3, Waybar CSS, KDE and Quickshell checks")


if __name__ == "__main__":
    for key, data in read_all().items():
        with tempfile.TemporaryDirectory() as temp:
            test(key, data, Path(temp))

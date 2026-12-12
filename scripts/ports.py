"""Render native theme formats from one validated palette per flavor."""
import json
from palette import ANSI, UI, SYNTAX, rgb


def lines(items):
    return "".join(f"{key} {value}\n" for key, value in items.items())


def encoded(obj):
    return json.dumps(obj, indent=2, ensure_ascii=False) + "\n"


def kitty(c, a):
    return lines({
        "background": c["background"], "foreground": c["text"],
        "selection_background": c["selection"], "selection_foreground": c["text"],
        "cursor": c["cursor"], "cursor_text_color": c["background"],
        "url_color": c["blue"], "active_border_color": c["accent"],
        "inactive_border_color": c["border"], "bell_border_color": c["yellow"],
        "active_tab_background": c["accent"], "active_tab_foreground": c["onAccent"],
        "inactive_tab_background": c["surface"], "inactive_tab_foreground": c["secondary"],
        "tab_bar_background": c["background"], "mark1_background": c["yellow"],
        "mark1_foreground": c["background"],
        **{f"color{i}": a[k] for i, k in enumerate(ANSI)}
    })


def alacritty(c, a):
    groups = {
        "primary": {"background": c["background"], "foreground": c["text"]},
        "cursor": {"text": c["background"], "cursor": c["cursor"]},
        "selection": {"text": c["text"], "background": c["selection"]},
    }
    for label, keys in (("normal", ANSI[:8]), ("bright", ANSI[8:])):
        groups[label] = {base.replace("purple", "magenta"): a[key]
                         for base, key in zip(ANSI[:8], keys)}
    return "\n".join(f"[colors.{group}]\n" + "".join(f'{k} = "{v}"\n' for k, v in values.items())
                     for group, values in groups.items())


def ghostty(c, a):
    fields = {
        "background": "background", "foreground": "text",
        "cursor-color": "cursor", "cursor-text": "background",
        "selection-background": "selection", "selection-foreground": "text",
    }
    return ("".join(f"{key} = {c[token]}\n" for key, token in fields.items()) +
            "".join(f"palette = {i}={a[key]}\n" for i, key in enumerate(ANSI)))


def bash(c):
    def paint(token, value):
        color = ";".join(map(str, rgb(c[token])))
        return rf"\[\e[38;2;{color}m\]{value}\[\e[0m\]"
    user = paint("accent", r"\u@\h")
    path = paint("blue", r"\w")
    symbol = paint("green", r"\$")
    return f"PS1='{user} {path} {symbol} '\n"


def zsh(c):
    return (f"PROMPT='%F{{{c['accent']}}}%n@%m%f %F{{{c['blue']}}}%~%f "
            f"%F{{{c['green']}}}%#%f '\n")


def windows(name, c, a):
    return encoded({
        "name": f"Chrolomi {name}", "background": c["background"], "foreground": c["text"],
        "selectionBackground": c["selection"], "cursorColor": c["cursor"],
        **{k: a[k] for k in ANSI}
    })


def hyprland(c, legacy=False):
    active, idle, shadow = (c[t][1:] for t in ("accent", "border", "background"))
    if legacy:
        return f"""general {{
    col.active_border = rgb({active})
    col.inactive_border = rgb({idle})
}}
decoration {{
    shadow {{
        color = rgba({shadow}99)
    }}
}}
"""
    return f"""hl.config({{
    general = {{
        col = {{
            active_border = "rgba({active}ff)",
            inactive_border = "rgba({idle}ff)",
        }},
    }},
    decoration = {{ shadow = {{ color = 0x99{shadow} }} }},
}})
"""


def css(c, waybar=False):
    defs = "".join(f"@define-color chrolomi_{key} {c[key]};\n" for key in UI + SYNTAX)
    if waybar:
        return defs + """
window#waybar, tooltip { background-color: @chrolomi_surface; color: @chrolomi_text; }
tooltip { border: 1px solid @chrolomi_border; }
tooltip label { color: @chrolomi_text; }
#workspaces button { color: @chrolomi_secondary; background: transparent; }
#workspaces button:hover { color: @chrolomi_text; background: @chrolomi_overlay; }
#workspaces button.focused, #workspaces button.active {
  background: @chrolomi_accent;
  color: @chrolomi_onAccent;
}
#workspaces button.urgent, #battery.critical { color: @chrolomi_background; background: @chrolomi_red; }
#battery.charging, #network { color: @chrolomi_green; }
#clock { color: @chrolomi_cyan; }
#battery.warning:not(.charging) { color: @chrolomi_yellow; }
"""
    return defs + """
@define-color theme_bg_color @chrolomi_surface;
@define-color theme_fg_color @chrolomi_text;
@define-color theme_base_color @chrolomi_background;
@define-color theme_text_color @chrolomi_text;
@define-color theme_selected_bg_color @chrolomi_selection;
@define-color theme_selected_fg_color @chrolomi_text;
@define-color borders @chrolomi_border;

window, .background, popover, menu, menubar, toolbar, notebook > header {
  background-color: @chrolomi_surface;
  color: @chrolomi_text;
}
headerbar, button {
  background: @chrolomi_elevated;
  color: @chrolomi_text;
  border-color: @chrolomi_border;
  text-shadow: none;
  box-shadow: none;
}
button:hover, menuitem:hover, row:hover { background: @chrolomi_overlay; color: @chrolomi_text; }
entry, textview, textview text, treeview, list, .view {
  background-color: @chrolomi_background;
  color: @chrolomi_text;
  border-color: @chrolomi_border;
  caret-color: @chrolomi_cursor;
}
entry:focus, button:focus { border-color: @chrolomi_accent; }
selection, row:selected, treeview:selected, .view:selected {
  background-color: @chrolomi_selection;
  color: @chrolomi_text;
}
button:checked, button.suggested-action, switch:checked, progressbar progress {
  background: @chrolomi_accent;
  color: @chrolomi_onAccent;
}
button.suggested-action:hover { background: @chrolomi_accentHover; }
button.destructive-action { background: @chrolomi_red; color: @chrolomi_background; }
tooltip, tooltip label { background-color: @chrolomi_elevated; color: @chrolomi_text; }
*:disabled { color: @chrolomi_muted; }
"""


def quickshell(c, a):
    props = {("accentText" if k == "onAccent" else k): c[k] for k in UI + SYNTAX}
    props.update({"ansi" + k[0].upper() + k[1:]: a[k] for k in ANSI})
    return ("import QtQuick\n\nQtObject {\n" +
            "".join(f'    readonly property color {k}: "{v}"\n' for k, v in props.items()) + "}\n")


def fish(c):
    mapping = {
        "normal": "text", "command": "green", "keyword": "purple", "quote": "yellow",
        "redirection": "cyan", "end": "orange", "error": "red", "param": "blue",
        "comment": "muted", "operator": "pink", "escape": "orange", "option": "cyan",
        "autosuggestion": "muted", "valid_path": "green", "user": "green", "host": "cyan",
        "host_remote": "pink", "cwd": "blue", "cancel": "red", "status": "red",
    }
    selection = c["text"] + " --background=" + c["selection"]
    return lines({
        **{"fish_color_" + k: c[v] for k, v in mapping.items()},
        "fish_color_search_match": selection, "fish_color_selection": selection,
        "fish_pager_color_prefix": c["green"], "fish_pager_color_progress": c["cyan"],
        "fish_pager_color_description": c["muted"], "fish_pager_color_completion": c["text"],
        "fish_pager_color_selected_background": "--background=" + c["selection"]
    }).replace("#", "")


def kde(name, c):
    def val(k):
        return ",".join(map(str, rgb(c[k])))
    groups = {
        "Window": "surface", "View": "background", "Button": "elevated",
        "Selection": "selection", "Tooltip": "elevated", "Header": "surface",
        "Complementary": "background",
    }
    out = f"[General]\nName=Chrolomi {name}\nColorScheme=Chrolomi{name}\n"
    for group, bg in groups.items():
        fields = {
            "BackgroundNormal": bg, "BackgroundAlternate": "elevated" if bg == "surface" else "surface",
            "DecorationFocus": "accent", "DecorationHover": "accentHover",
            "ForegroundNormal": "text", "ForegroundInactive": "muted", "ForegroundActive": "accent",
            "ForegroundNegative": "red", "ForegroundNeutral": "yellow", "ForegroundPositive": "green",
            "ForegroundLink": "blue", "ForegroundVisited": "purple",
        }
        if group == "Selection":
            fields.update({k: "text" for k in fields if k.startswith("Foreground")})
        out += f"\n[Colors:{group}]\n" + "".join(f"{k}={val(v)}\n" for k, v in fields.items())
    return out + (f"\n[WM]\nactiveBackground={val('surface')}\nactiveForeground={val('text')}\n"
                  f"inactiveBackground={val('background')}\ninactiveForeground={val('muted')}\n")


def nvim(slug, mode, c, a):
    groups = {
        "Normal": ("text", "background"), "NormalFloat": ("text", "surface"),
        "FloatBorder": ("accent", "surface"), "WinSeparator": ("border",),
        "SignColumn": ("secondary", "background"), "LineNr": ("muted",),
        "CursorLine": (None, "surface"), "CursorLineNr": ("accent", "surface", "bold"),
        "Cursor": ("background", "cursor"), "Visual": ("text", "selection"),
        "Search": ("background", "yellow"), "IncSearch": ("background", "orange"),
        "Pmenu": ("text", "surface"), "PmenuSel": ("onAccent", "accent"),
        "StatusLine": ("text", "elevated"), "StatusLineNC": ("secondary", "surface"),
        "TabLine": ("muted", "surface"), "TabLineSel": ("onAccent", "accent"),
        "Comment": ("muted", None, "italic"), "Constant": ("orange",),
        "String": ("green",), "Character": ("green",), "Number": ("orange",),
        "Boolean": ("pink",), "Identifier": ("text",), "Function": ("blue",),
        "Statement": ("purple",), "Keyword": ("purple",), "Operator": ("cyan",),
        "PreProc": ("pink",), "Type": ("yellow",), "Special": ("cyan",),
        "Delimiter": ("secondary",), "Directory": ("blue",), "NonText": ("muted",),
        "Title": ("accent", None, "bold"), "Todo": ("background", "yellow", "bold"),
        "Error": ("red",), "ErrorMsg": ("red",), "WarningMsg": ("yellow",),
        "DiagnosticError": ("red",), "DiagnosticWarn": ("yellow",),
        "DiagnosticInfo": ("blue",), "DiagnosticHint": ("cyan",),
        "DiffAdd": ("green", "surface"), "DiffDelete": ("red", "surface"),
        "DiffChange": ("blue", "surface"), "DiffText": ("text", "selection"),
        "@variable": ("text",), "@variable.parameter": ("orange",),
        "@property": ("cyan",), "@constructor": ("yellow",),
    }
    out = (f'vim.o.background = "{mode}"\nvim.cmd("highlight clear")\n'
           f'vim.g.colors_name = "chrolomi-{slug}"\nlocal hl = vim.api.nvim_set_hl\n')
    for key, fields in groups.items():
        fg, bg, style = (fields + (None, None))[:3]
        opts = [f'{prop} = "{c[v]}"' for prop, v in [("fg", fg), ("bg", bg)] if v]
        if style:
            opts.append(style + " = true")
        out += f'hl(0, "{key}", {{ ' + ", ".join(opts) + ' })\n'
    return out + "".join(f'vim.g.terminal_color_{i} = "{a[k]}"\n' for i, k in enumerate(ANSI))


def vscode(p):
    c, a = p["colors"], p["ansi"]
    fields = {
        "background": "editor.background terminal.background tab.activeBackground",
        "text": "foreground editor.foreground terminal.foreground input.foreground sideBar.foreground "
                "editor.selectionForeground tab.activeForeground statusBar.foreground",
        "secondary": "tab.inactiveForeground titleBar.activeForeground descriptionForeground",
        "muted": "editorLineNumber.foreground editorWhitespace.foreground disabledForeground",
        "surface": "sideBar.background statusBar.background panel.background activityBar.background "
                   "titleBar.activeBackground editorGroupHeader.tabsBackground editor.lineHighlightBackground",
        "elevated": "input.background dropdown.background tab.inactiveBackground editorWidget.background list.hoverBackground",
        "border": "panel.border input.border sideBar.border editorGroup.border editorIndentGuide.background1",
        "selection": "list.activeSelectionBackground editor.selectionBackground terminal.selectionBackground",
        "cursor": "editorCursor.foreground terminalCursor.foreground",
        "accent": "focusBorder button.background badge.background progressBar.background "
                  "editorLineNumber.activeForeground activityBar.foreground",
        "accentHover": "button.hoverBackground",
        "onAccent": "button.foreground badge.foreground",
        "red": "errorForeground editorError.foreground gitDecoration.deletedResourceForeground",
        "green": "gitDecoration.addedResourceForeground",
        "yellow": "editorWarning.foreground", "blue": "editorInfo.foreground textLink.foreground",
    }
    workbench = {key: c[token] for token, keys in fields.items() for key in keys.split()}
    workbench["list.activeSelectionForeground"] = c["text"]
    workbench["editor.findMatchBackground"] = c["yellow"] + "44"
    for k in ANSI:
        token = {"purple": "magenta", "brightPurple": "brightMagenta"}.get(k, k)
        workbench["terminal.ansi" + token[0].upper() + token[1:]] = a[k]
    groups = {
        "muted": "comment punctuation.definition.comment", "green": "string",
        "orange": "constant.numeric constant.language variable.parameter", "pink": "entity.name.tag storage.modifier",
        "purple": "keyword storage.type", "cyan": "keyword.operator variable.other.property",
        "blue": "entity.name.function support.function", "yellow": "entity.name.type support.type entity.name.class",
        "red": "invalid", "secondary": "punctuation.separator punctuation.terminator",
    }
    return encoded({
        "name": "Chrolomi " + p["name"], "type": p["mode"], "colors": workbench,
        "tokenColors": [{"scope": scopes.split(), "settings": {"foreground": c[key]}}
                        for key, scopes in groups.items()],
        "semanticHighlighting": True,
        "semanticTokenColors": {k: c[v] for k, v in {
            "function": "blue", "method": "blue", "class": "yellow", "type": "yellow",
            "parameter": "orange", "property": "cyan", "enumMember": "pink",
        }.items()}
    })


def manifest(palettes):
    return encoded({
        "name": "chrolomi", "displayName": "Chrolomi", "version": "0.1.0", "publisher": "vladiagent",
        "license": "MIT", "engines": {"vscode": "^1.85.0"}, "categories": ["Themes"],
        "contributes": {"themes": [{
            "label": "Chrolomi " + p["name"], "uiTheme": "vs" if p["mode"] == "light" else "vs-dark",
            "path": f"./themes/{slug}.json"
        } for slug, p in palettes.items()]}
    })


def render(slug, p):
    name, c, a = p["name"], p["colors"], p["ansi"]
    return {
        f"kitty/{slug}.conf": kitty(c, a),
        f"alacritty/{slug}.toml": alacritty(c, a),
        f"ghostty/{slug}.conf": ghostty(c, a),
        f"hyprland/{slug}.lua": hyprland(c),
        f"hyprland/{slug}.conf": hyprland(c, legacy=True),
        f"waybar/{slug}.css": css(c, waybar=True),
        f"quickshell/{name}.qml": quickshell(c, a),
        f"vscode/themes/{slug}.json": vscode(p),
        f"neovim/colors/chrolomi-{slug}.lua": nvim(slug, p["mode"], c, a),
        f"kde/Chrolomi{name}.colors": kde(name, c),
        f"gtk/{slug}.css": css(c),
        f"fish/chrolomi-{slug}.theme": fish(c),
        f"bash/{slug}.bash": bash(c),
        f"zsh/{slug}.zsh": zsh(c),
        f"windows-terminal/{slug}.json": windows(name, c, a),
    }

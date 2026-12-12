"""Palette contract, sRGB contrast checks and shared token ordering."""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FLAVORS = ("dew", "fern", "canopy", "midnight")
SYNTAX = "red orange yellow green cyan blue purple pink".split()
UI = ("background surface elevated overlay border text secondary muted "
      "accent accentHover onAccent selection cursor").split()
ANSI = ("black red green yellow blue purple cyan white brightBlack brightRed "
        "brightGreen brightYellow brightBlue brightPurple brightCyan brightWhite").split()


def rgb(value):
    return tuple(bytes.fromhex(value[1:]))


def luminance(value):
    """Linearize sRGB channels before weighting them."""
    def linear(channel):
        c = channel / 255
        if c <= .04045:
            return c / 12.92
        return ((c + .055) / 1.055) ** 2.4
    r, g, b = map(linear, rgb(value))
    return .2126 * r + .7152 * g + .0722 * b


def contrast(a, b):
    low, high = sorted([luminance(a), luminance(b)])
    return (high + .05) / (low + .05)


def unique(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"duplicate key {key}")
        result[key] = value
    return result


def require(condition, message):
    if not condition:
        raise ValueError(message)


HEX = "#[0-9A-F]{6}"


def schema():
    def fields(props):
        return {"type": "object", "required": list(props), "additionalProperties": False,
                "properties": props}

    color = {"$ref": "#/$defs/color"}
    return {
        "$schema": "https://json-schema.org/draft/2020-12/schema",
        "title": "Chrolomi palette",
        "$defs": {"color": {"type": "string", "pattern": f"^{HEX}$", "maxLength": 7}},
        **fields({
            "name": {"enum": [slug.title() for slug in FLAVORS]},
            "mode": {"enum": ["light", "dark"]},
            "colors": fields(dict.fromkeys(UI + SYNTAX, color)),
            "ansi": fields(dict.fromkeys(ANSI, color)),
        }),
        "if": {"properties": {"name": {"const": "Dew"}}},
        "then": {"properties": {"mode": {"const": "light"}}},
        "else": {"properties": {"mode": {"const": "dark"}}},
    }


def validate(slug, palette):
    require(slug in FLAVORS and isinstance(palette, dict) and
            set(palette) == {"name", "mode", "colors", "ansi"}, f"{slug}: invalid root")
    require(palette["name"] == slug.title(), f"{slug}: name mismatch")
    require(palette["mode"] == ("light" if slug == "dew" else "dark"), f"{slug}: mode")
    c, a = palette["colors"], palette["ansi"]
    for group, keys in [(c, UI + SYNTAX), (a, ANSI)]:
        require(isinstance(group, dict), f"{slug}: expected a color object")
        require(set(group) == set(keys), f"{slug}: unexpected/missing {set(group) ^ set(keys)}")
        for key, value in group.items():
            require(isinstance(value, str) and re.fullmatch(HEX, value), f"{slug}: malformed {key}")
    require(len({c[k] for k in SYNTAX}) == len(SYNTAX), f"{slug}: duplicate syntax colors")
    require(len(set(a.values())) == 16, f"{slug}: duplicate ANSI colors")

    ratios = {}
    def check(fg, bg, minimum=4.5, terminal=False):
        ratio = contrast((a if terminal else c)[fg], c[bg])
        label = ("ansi." if terminal else "") + fg + "/" + bg
        require(ratio >= minimum, f"{slug}: {label} {ratio:.3f} < {minimum}")
        ratios[label] = ratio

    for bg in ("background", "surface", "elevated", "overlay"):
        for fg in ("text", "secondary", "muted"):
            check(fg, bg)
        check("accent", bg, 3)
    for bg in ("background", "surface", "elevated"):
        for fg in SYNTAX + ["accent", "accentHover"]:
            check(fg, bg)
    for fg in ANSI:
        if fg not in ("black", "white", "brightWhite"):
            check(fg, "background", terminal=True)
    check("text", "selection")
    check("onAccent", "accent")
    check("onAccent", "accentHover")
    check("background", "cursor")
    return ratios


def read_all():
    files = (ROOT / "palettes").glob("*.json")
    require({p.stem for p in files} == set(FLAVORS), "unexpected palette file set")
    palettes = {}
    for slug in FLAVORS:
        data = json.loads((ROOT / "palettes" / f"{slug}.json").read_text(), object_pairs_hook=unique)
        ratios = validate(slug, data)
        print(f"{slug:9} {len(ratios)} checks, text {ratios['text/background']:.2f}:1, "
              f"muted {ratios['muted/background']:.2f}:1, accent {ratios['accent/background']:.2f}:1")
        palettes[slug] = data
    return palettes


if __name__ == "__main__":
    read_all()

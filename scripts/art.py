"""Small, self-contained SVGs for GitHub's image proxy."""
from html import escape
import math
from palette import ROOT, SYNTAX, ANSI

BRAND = ROOT / "scripts/branding"
MONO = "DejaVu Sans Mono, monospace"
SANS = "Google Sans, DejaVu Sans, sans-serif"


def logo(color):
    return (BRAND / "logo.svg.in").read_text().format(color=color)


def fern():
    # The rachis is a parabola. Each mirror pair rotates with its local tangent.
    shape = ['<path d="M0 0Q180 -55 400 0" fill="none" stroke="currentColor" stroke-width="2.5"/>']
    for i in range(21):
        t = i / 22
        x, y = 360*t + 40*t*t, -110*t*(1-t)
        angle = math.degrees(math.atan2(220*t-110, 360+80*t))
        length = (.68 + .48*math.sin(3.2*t)) * (1-t**3)
        for side in (-1, 1):
            shape.append(f'<path transform="translate({x:.2f} {y:.2f}) rotate({angle:.2f}) '
                         f'scale({length:.3f} {side*length:.3f})" '
                         'd="M0 0C11 4 22 17 26 31S47 80 72 102Q35 78 19 40Q8 15 0 0Z"/>')
    shape.append('<path d="M369 -7Q397 -19 428 6Q393 5 369 -7Z"/>')
    return "\n".join(shape)


def svg(width, height, title, parts):
    header = (f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" '
              f'viewBox="0 0 {width} {height}" width="{width}" height="{height}" font-family="{SANS}">')
    return "\n".join([header, f"<title>{escape(title)}</title>", *parts, "</svg>", ""])


def rect(x, y, w, h, color, radius=0):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{radius}" fill="{color}"/>'


def label(x, y, value, color, size, *, mono=False, end=False, bold=False):
    return (f'<text x="{x}" y="{y}" font-family="{MONO if mono else SANS}" font-size="{size}" '
            f'fill="{color}" font-weight="{"bold" if bold else "normal"}" '
            f'text-anchor="{"end" if end else "start"}">{escape(value)}</text>')


def banner(c):
    mark = logo(c["accent"]).split("</title>")[1].split("</svg>")[0]
    word = (BRAND / "wordmark.svg.in").read_text()
    tagline = (BRAND / "tagline.svg.in").read_text()
    parts = [
        '<defs><clipPath id="frame"><rect width="1280" height="340" rx="30"/></clipPath>',
        f'<g id="frond" fill="currentColor">{fern()}</g></defs>',
        '<g clip-path="url(#frame)">', rect(0, 0, 1280, 340, c["background"])
    ]
    for x, y, angle, scale, color in [
        (-180, -51, 26, 1.24, "elevated"), (40, 442, -62, 1.05, "overlay"),
        (-141, 309, -38, 1.06, "accent"), (1210, -122, 114, 1.18, "elevated"),
        (1440, 381, -155, 1.16, "overlay"), (1380, -60, 140, 1.10, "accent"),
    ]:
        parts.append(f'<use xlink:href="#frond" transform="translate({x} {y}) rotate({angle}) '
                     f'scale({scale})" color="{c[color]}"/>')
    parts += [
        f'<g fill="{c["accent"]}" transform="translate(362 92) scale(1.48)">{mark}</g>',
        f'<g fill="{c["text"]}" transform="translate(477 180) scale(.111)">{word}</g>',
        f'<g fill="{c["accentHover"]}" transform="translate(500 244) scale(.039)">{tagline}</g>',
        '</g>'
    ]
    return svg(1280, 340, "chrolomi — Naturally digital.", parts)


def preview(p):
    c = p["colors"]
    parts = [
        rect(0, 0, 640, 342, c["background"], 26),
        label(30, 55, p["name"], c["text"], 35, bold=True),
        label(606, 51, "accent  " + c["accent"], c["accent"], 21, mono=True, end=True),
    ]
    for i, key in enumerate(SYNTAX):
        x, y = 30 + 148 * (i % 4), 85 + 77 * (i // 4)
        parts += [rect(x, y, 136, 36, c[key], 9),
                  label(x, y+59, c[key], c["secondary"], 18, mono=True)]
    parts.append(label(30, 261, "ANSI", c["muted"], 17, bold=True))
    for i, key in enumerate(ANSI):
        parts.append(rect(30+(i % 8)*73, 275+(i//8)*23, 69, 19, p["ansi"][key], 4))
    return svg(640, 342, f"Chrolomi {p['name']} · syntax and ANSI colors", parts)

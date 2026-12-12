"""Illustrate a real excerpt of the palette checker and the Bash color test."""
import io
import json
import keyword
import tokenize
from html import escape

from art import label, rect, svg, MONO
from palette import ANSI, ROOT, require

HEIGHT = 560
TERM, EDIT = 514, 750
FIRST, STEP = 86, 24
FONT = 17


def line(x, y, tokens, c):
    spans = "".join(f'<tspan fill="{c[key]}">{escape(value)}</tspan>' for key, value in tokens)
    return (f'<text x="{x}" y="{y}" xml:space="preserve" font-size="{FONT}" '
            f'font-family="{MONO}">{spans}</text>')


def frame(width, c, name):
    return [
        f'<clipPath id="{name}"><rect width="{width}" height="{HEIGHT}" rx="24"/></clipPath>',
        f'<g clip-path="url(#{name})">',
        rect(0, 0, width, HEIGHT, c["background"]),
        rect(0, 0, width, 52, c["surface"]),
        rect(0, HEIGHT-42, width, 42, c["surface"]),
    ]


def terminal(p):
    c = p["colors"]
    parts = frame(TERM, c, "terminal")
    parts += [
        f'<path d="M25 19l8 7-8 7m10 0h9" fill="none" stroke="{c["accent"]}" '
        'stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/>',
        label(60, 32, "bash", c["text"], 18, mono=True),
        label(TERM-24, 32, "~/chrolomi", c["secondary"], 17, mono=True, end=True),
    ]

    def prompt(index, command):
        parts.append(line(26, FIRST+index*STEP, [
            ("accent", "io@pc"), ("blue", " ~/chrolomi "), ("green", "$ "), ("text", command)
        ], c))

    slug = p["name"].lower()
    prompt(0, f"head palettes/{slug}.json")
    for i, row in enumerate(json.dumps(p, indent=2).splitlines()[:10], 1):
        parts.append(line(26, FIRST+i*STEP, [("text", row)], c))
    prompt(12, "bash scripts/ansi.sh")
    for i, key in enumerate(ANSI):
        parts.append(rect(26+51*(i % 8), FIRST+STEP*(13+i//8)-16, 41, 24, p["ansi"][key]))
    prompt(16, "")
    parts += [
        rect(26+round(18*FONT*.602), FIRST+16*STEP-16, 10, 21, c["cursor"]),
        label(25, HEIGHT-15, "1  bash", c["accent"], 16, mono=True),
        label(TERM-24, HEIGHT-15, "2  nvim", c["muted"], 16, mono=True, end=True),
        "</g>",
    ]
    return parts


def code_lines():
    source = (ROOT / "scripts/palette.py").read_text()
    start = source.index("def rgb(")
    sample = source[start:source.index("def unique(")].rstrip()
    rows = sample.splitlines()
    require(len(rows) <= 18 and max(map(len, rows)) <= 63, "update editor layout for palette.py")
    colors = {tokenize.NUMBER: "orange", tokenize.STRING: "green", tokenize.OP: "cyan"}
    result = [[] for _ in rows]
    for token in tokenize.generate_tokens(io.StringIO(sample).readline):
        if not token.string.strip():
            continue
        i, x = token.start
        value = token.string
        key = colors.get(token.type, "text")
        if keyword.iskeyword(value):
            key = "purple"
        elif value in {"tuple", "bytes"}:
            key = "yellow"
        elif value in {"rgb", "luminance", "contrast", "linear", "sorted", "map", "fromhex"}:
            key = "blue"
        elif value in {"(", ")", "[", "]", ":", ",", "."}:
            key = "secondary"
        gap = x - sum(len(text) for _, text in result[i-1])
        result[i-1].append((key, " " * gap + value))
    return source[:start].count("\n") + 1, result


def editor(p):
    c = p["colors"]
    parts = frame(EDIT, c, "editor")
    parts += [
        rect(0, 0, 193, 52, c["background"]), rect(0, 0, 193, 3, c["accent"]),
        label(24, 33, "palette.py", c["text"], 18, mono=True),
        label(160, 33, "×", c["muted"], 20),
        label(218, 33, p["name"].lower()+".json", c["secondary"], 17, mono=True),
        label(EDIT-24, 30, "···", c["muted"], 20, end=True),
    ]
    first, rows = code_lines()
    for i, row in enumerate(rows):
        y = FIRST+i*STEP
        active = i == len(rows)-1
        if active:
            parts.append(rect(0, y-18, EDIT, STEP, c["surface"]))
        parts.append(label(48, y, str(first+i), c["accent" if active else "muted"], 16, mono=True, end=True))
        if row:
            parts.append(line(75, y, row, c))
    length = sum(len(text) for _, text in rows[-1])
    parts += [
        rect(75+round(length*FONT*.602), y-16, 2, 20, c["cursor"]),
        f'<path d="M29 528v14m0-4q12 0 12-9" fill="none" stroke="{c["accent"]}" stroke-width="2"/>',
        *[f'<circle cx="{x}" cy="{y}" r="3" fill="{c["accent"]}"/>' for x, y in ((29,528),(29,544),(41,529))],
        label(55, HEIGHT-15, "main", c["text"], 16, mono=True),
        label(EDIT-24, HEIGHT-15, f"Ln {first+len(rows)-1}, Col {length+1}    UTF-8    Python",
              c["secondary"], 16, mono=True, end=True), "</g>",
    ]
    return parts


def views(p):
    title = "Chrolomi " + p["name"]
    left, right = terminal(p), editor(p)
    return {
        "terminal": svg(TERM, HEIGHT, title+" · Bash and ANSI colors", left),
        "editor": svg(EDIT, HEIGHT, title+" · Python in the editor", right),
        "workspace": svg(1280, HEIGHT, title+" · terminal and editor",
                         [*left, f'<g transform="translate({1280-EDIT} 0)">', *right, "</g>"]),
    }

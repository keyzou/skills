"""Draw a ticket diagram in the Linear dark skin and render it to a PNG.

Colours come from the diagram-design profile ~/.diagram-design/profiles/linear-dark.md
(dark column of "Semantic roles" plus the "Ticket palette" table): change them there.

    import sys; sys.path.insert(0, "<skill>/scripts")
    from ticket_diagram import Diagram
    d = Diagram("fab270-flow", 720, 300, "Short title", "One sentence on the content.")
    h = d.box(20, 100, 200, "Closed Won", ["site contracts terminated"], tag="FAB-270", focal=True)
    d.line(220, 120, 300, 120, accent=True)
    png = d.render(out_dir)   # raises LayoutError when a text overflows its box or the canvas

Each render writes <slug>-vN.png with a new N, so a viewer never shows a cached old image.
The canvas is at most 728px wide, Linear's description column: a wider canvas is shrunk to fit,
and its 9-11px labels become unreadable.
"""

import os
import re
import subprocess
from pathlib import Path

PROFILE = Path.home() / ".diagram-design" / "profiles" / "linear-dark.md"
SANS = "Inter,system-ui,sans-serif"
MONO = "JetBrains Mono,ui-monospace,monospace"
FONTS = (
    '<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600'
    '&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet">'
)
# Width budget per character, in em (diagram-design style guide): sans 0.60, mono 0.62.
EM_PER_CHAR = {SANS: 0.60, MONO: 0.62}


# Linear's description column: a wider canvas is scaled down and its small text becomes unreadable.
MAX_WIDTH = 728


class LayoutError(Exception):
    pass


def load_palette(profile=PROFILE):
    text = profile.read_text()
    palette = {}
    for match in re.finditer(r"^\| `([a-z0-9-]+)` \|(.*)\|\s*$", text, flags=re.M):
        cells = [cell.strip() for cell in match.group(2).split("|")]
        colours = [re.search(r"`(#[0-9a-fA-F]{6})`", cell) for cell in cells]
        colours = [found.group(1) for found in colours if found]
        if not colours:
            continue
        # Semantic roles: light then dark, take dark. Ticket palette: dark only.
        palette.setdefault(match.group(1), colours[-1])
    return palette


def text_width(text, size, font):
    return len(text) * size * EM_PER_CHAR[font]


class Diagram:
    def __init__(self, slug, width, height, title, description):
        self.slug = slug
        self.width = width
        self.height = height
        self.colour = load_palette()
        self.parts = []
        self.problems = []
        if width > MAX_WIDTH:
            self.problems.append(
                f"the canvas is {width}px wide; Linear shows it at {MAX_WIDTH}px, shrinking 11px text to "
                f"{11 * MAX_WIDTH / width:.1f}px: stack the boxes, or split the diagram"
            )
        c = self.colour
        self.parts.append(
            f'<svg viewBox="0 0 {width} {height}" style="min-width:{width}px" '
            f'xmlns="http://www.w3.org/2000/svg" role="img" '
            f'aria-labelledby="{slug}-title {slug}-desc">'
            f'<title id="{slug}-title">{title}</title><desc id="{slug}-desc">{description}</desc>'
            f'<defs><marker id="{slug}-arrow" markerWidth="8" markerHeight="6" refX="7" refY="3" orient="auto">'
            f'<polygon points="0 0, 8 3, 0 6" fill="{c["tert"]}"/></marker>'
            f'<marker id="{slug}-arrow-accent" markerWidth="8" markerHeight="6" refX="7" refY="3" orient="auto">'
            f'<polygon points="0 0, 8 3, 0 6" fill="{c["accent"]}"/></marker></defs>'
            f'<rect width="100%" height="100%" fill="{c["paper"]}"/>'
        )

    def resolve(self, colour):
        return self.colour.get(colour, colour)

    def raw(self, svg):
        self.parts.append(svg)

    def text(self, x, y, content, colour="ink", size=13, weight=400, font=SANS,
             anchor="start", tracking=0, max_width=None):
        width = text_width(content, size, font)
        left = {"start": x, "middle": x - width / 2, "end": x - width}[anchor]
        if max_width is not None and width > max_width:
            self.problems.append(f'"{content}" is {width:.0f}px wide, its box allows {max_width:.0f}px')
        if left < 0 or left + width > self.width:
            self.problems.append(f'"{content}" runs off the {self.width}px canvas')
        if y > self.height:
            self.problems.append(f'"{content}" sits below the {self.height}px canvas')
        self.parts.append(
            f'<text x="{x:.0f}" y="{y:.0f}" fill="{self.resolve(colour)}" font-size="{size}" '
            f'font-weight="{weight}" font-family="{font}" text-anchor="{anchor}" '
            f'letter-spacing="{tracking}em">{content}</text>'
        )

    def eyebrow(self, x, y, content, colour="soft", anchor="start"):
        self.text(x, y, content, colour, 10, 500, MONO, anchor, 0.12)

    def line(self, x1, y1, x2, y2, accent=False, dash=None, arrow=True):
        stroke = self.colour["accent"] if accent else self.colour["tert"]
        dashed = f' stroke-dasharray="{dash}"' if dash else ""
        marker = f' marker-end="url(#{self.slug}-arrow{"-accent" if accent else ""})"' if arrow else ""
        self.parts.append(
            f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{stroke}" stroke-width="1.2"{dashed}{marker}/>'
        )

    def path(self, d, accent=False, dash=None):
        """An orthogonal connector: write elbows as Q curves of radius 8."""
        stroke = self.colour["accent"] if accent else self.colour["tert"]
        dashed = f' stroke-dasharray="{dash}"' if dash else ""
        self.parts.append(
            f'<path d="{d}" fill="none" stroke="{stroke}" stroke-width="1.2"{dashed} '
            f'marker-end="url(#{self.slug}-arrow{"-accent" if accent else ""})"/>'
        )

    def label(self, x, y, content, colour="soft", anchor="middle"):
        """An arrow label on an opaque mask; keep it 6-10px off its stroke."""
        width = text_width(content, 10, MONO) + 10
        left = {"middle": x - width / 2, "start": x - 5, "end": x - width + 5}[anchor]
        self.parts.append(
            f'<rect x="{left:.0f}" y="{y - 11}" width="{width:.0f}" height="15" rx="2" fill="{self.colour["paper"]}"/>'
        )
        self.text(x, y, content, colour, 10, 400, MONO, anchor, 0.06)

    def box(self, x, y, width, name, lines=(), tag=None, focal=False, height=None, dash=False):
        """A node with an optional tag chip, a name and sublines. Returns its height.

        The height is computed from the content; pass `height` only to align boxes, and it must
        be at least the computed one.
        """
        c = self.colour
        if not lines and not tag:
            needed = 40
        else:
            needed = (48 if tag else 26) + 16 * len(lines) + 10
        if height is None:
            height = needed
        elif height < needed:
            self.problems.append(f'box "{name}" needs {needed}px of height, got {height}px')
        if y + height > self.height:
            self.problems.append(f'box "{name}" ends at {y + height}px, below the {self.height}px canvas')
        stroke = c["accent"] if focal else c["rule-solid"]
        fill = c["accent-tint"] if focal else c["paper"]
        dashed = ' stroke-dasharray="4,3"' if dash else ""
        self.parts.append(
            f'<rect x="{x}" y="{y}" width="{width}" height="{height}" rx="6" fill="{c["paper"]}"/>'
            f'<rect x="{x}" y="{y}" width="{width}" height="{height}" rx="6" fill="{fill}" '
            f'stroke="{stroke}" stroke-width="1"{dashed}/>'
        )
        inner = width - 24
        if not lines and not tag:
            self.text(x + width / 2, y + height / 2 + 5, name, "ink", 13, 600, anchor="middle", max_width=inner)
            return height
        name_y = y + 26
        if tag:
            chip = text_width(tag, 9, MONO) + 10
            self.parts.append(
                f'<rect x="{x + 12}" y="{y + 12}" width="{chip:.0f}" height="15" rx="3" '
                f'fill="{c["accent"] if focal else c["paper-2"]}"/>'
            )
            self.text(x + 12 + chip / 2, y + 23, tag, "#ffffff" if focal else "soft", 9, 500, MONO, "middle", 0.06,
                      max_width=inner)
            name_y = y + 48
        self.text(x + 12, name_y, name, "ink", 13, 600, max_width=inner)
        for index, content in enumerate(lines):
            self.text(x + 12, name_y + 18 + 16 * index, content, "muted", 11, max_width=inner)
        return height

    def bar(self, x, y, width, height, kind="neutral"):
        """A chart bar: kind is neutral, focal, positive or negative."""
        c = self.colour
        fill, stroke = {
            "neutral": (c["paper-2"], c["rule-solid"]),
            "focal": (c["accent-tint"], c["accent"]),
            "positive": (c["positive-tint"], c["positive"]),
            "negative": (c["negative-tint"], c["negative"]),
        }[kind]
        self.parts.append(
            f'<rect x="{x}" y="{y}" width="{width}" height="{height}" rx="4" fill="{fill}" stroke="{stroke}" stroke-width="1"/>'
        )

    def render(self, out_dir):
        """Check the layout, write <slug>.html and a new <slug>-vN.png, return the PNG path."""
        if self.problems:
            raise LayoutError("\n".join(self.problems))
        out = Path(out_dir)
        out.mkdir(parents=True, exist_ok=True)
        html = out / f"{self.slug}.html"
        html.write_text(
            '<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8">'
            f'<meta name="viewport" content="width=device-width,initial-scale=1"><title>{self.slug}</title>'
            f'{FONTS}<style>*{{margin:0;padding:0;box-sizing:border-box}}'
            f'body{{background:{self.colour["paper"]}}}svg{{width:100%;display:block}}</style></head>'
            f'<body>{"".join(self.parts)}</svg></body></html>'
        )
        version = 1
        while (out / f"{self.slug}-v{version}.png").exists():
            version += 1
        png = out / f"{self.slug}-v{version}.png"
        subprocess.run(
            ["chromium", "--headless", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=2",
             f"--window-size={self.width},{self.height}", "--virtual-time-budget=5000",
             f"--screenshot={png}", html.resolve().as_uri()],
            check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
        )
        return png

#!/usr/bin/env python3
"""Make every NaikLabs icon file for a product from one silhouette.

    python3 make_icons.py --name Trodden --cx 32 --cy 26.5 --out public/ \
        --path "M32 62 L14.5 42 A23.5 23.5 0 1 1 49.5 42 Z"

The silhouette is SVG path data in a 64 x 64 box. The script cuts the hexagon at
(cx, cy), drops in the lit ASH cube and writes the SVG, PNG and ICO files.

Needs Python 3.9+ and one of: rsvg-convert (macOS: brew install librsvg,
Debian: apt install librsvg2-bin) or the cairosvg Python package.
With --svg-only it needs neither.
"""
import argparse
import re
import shutil
import struct
import subprocess
import sys
from pathlib import Path
from xml.sax.saxutils import escape

CLARET, SKY, LAMP = "#6B1232", "#A9D8F0", "#FFC83D"

# The ASH cube, traced from Ash's original. The letters are the faces.
S_FACE = "M0 0H10V3H7.6V2.55H2.4V3.6H10V10H0V7H2.4V7.45H7.6V6.4H0Z"
H_FACE = "M0 0H2.6V3.75H7.4V0H10V10H7.4V6.2H2.6V10H0Z"
A_LID = "M0 0H10V10H7.5V7.5H2.5V10H0Z M2.5 2.5V4.9H7.5V2.5Z"
PLAIN = "M0 0H10V10H0Z"
FACES = ("2.425 1.4 0 2.8 7.75 18", "2.425 -1.4 0 2.8 32 32", "2.425 -1.4 2.425 1.4 7.75 18")


def cube(cx, cy, r, body, lid, plain=False):
    k = (r - 2.4) / 28
    shapes = (PLAIN,) * 3 if plain else (S_FACE, H_FACE, A_LID)
    inset = "translate(.25 .25) scale(.95)" if plain else "translate(.33 .33) scale(.934)"
    faces = "".join(
        f'<g transform="matrix({m}) {inset}"><path fill="{lid if i == 2 else body}" fill-rule="evenodd" d="{d}"/></g>'
        for i, (m, d) in enumerate(zip(FACES, shapes))
    )
    return f'<g transform="translate({cx - 32 * k:.3f} {cy - 32 * k:.3f}) scale({k:.4f})">{faces}</g>'


def mark(a, body=SKY, lid=LAMP, plain=False):
    x, y, r = a.cx, a.cy, a.radius
    w = 0.8660254 * r
    hexagon = (
        f"M{x:g} {y - r:g} L{x + w:.2f} {y - r / 2:g} V{y + r / 2:g} "
        f"L{x:g} {y + r:g} L{x - w:.2f} {y + r / 2:g} V{y - r / 2:g} Z"
    )
    shape = f'<path fill="{body}" fill-rule="evenodd" d="{escape(a.path)} {hexagon}"/>'
    return shape + cube(x, y, r, body, lid, plain)


def tile(inside, scale, corner):
    at = 50 - 32 * scale
    return (
        f'<rect width="100" height="100" rx="{corner}" fill="{CLARET}"/>'
        f'<g transform="translate({at:.3f} {at:.3f}) scale({scale})">{inside}</g>'
    )


def svg(inside, name, box=100):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {box} {box}" role="img">'
        f"<title>{escape(name)}</title>{inside}</svg>\n"
    )


def renderer():
    if shutil.which("rsvg-convert"):
        return lambda src, dst, px: subprocess.run(
            ["rsvg-convert", "-w", str(px), "-h", str(px), "-o", str(dst), str(src)], check=True
        )
    try:
        import cairosvg
    except ImportError:
        sys.exit("Needs rsvg-convert (brew install librsvg) or cairosvg (pip install cairosvg), or use --svg-only.")
    return lambda src, dst, px: cairosvg.svg2png(url=str(src), write_to=str(dst), output_width=px, output_height=px)


def ico(pngs, dst):
    """An .ico is a small index followed by the PNG files."""
    data = [p.read_bytes() for p in pngs]
    head = struct.pack("<HHH", 0, 1, len(data))
    at = 6 + 16 * len(data)
    for d in data:
        px = struct.unpack(">I", d[16:20])[0]
        head += struct.pack("<BBBBHHII", px % 256, px % 256, 0, 0, 1, 32, len(d), at)
        at += len(d)
    dst.write_bytes(head + b"".join(data))


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--name", required=True, help="product name, used as the picture's title")
    p.add_argument("--path", required=True, help="silhouette path data in a 64 x 64 box")
    p.add_argument("--cx", type=float, default=32, help="middle of the hexagon, across (default 32)")
    p.add_argument("--cy", type=float, default=32, help="middle of the hexagon, down (default 32)")
    p.add_argument("--radius", type=float, default=16.5, help="hexagon radius (default 16.5)")
    p.add_argument("--out", required=True, type=Path)
    p.add_argument("--svg-only", action="store_true")
    a = p.parse_args()
    if not re.fullmatch(r"[MmLlHhVvCcSsQqTtAaZz0-9eE\s,.+-]+", a.path):
        sys.exit("--path must be SVG path data only.")
    if a.radius <= 2.4:
        sys.exit("--radius must be more than 2.4.")

    draw = None if a.svg_only else renderer()
    out = a.out
    out.mkdir(parents=True, exist_ok=True)
    big, small = mark(a), mark(a, plain=True)
    files = {
        "icon.svg": svg(tile(big, 1.22, 22.5), a.name),
        "icon-square.svg": svg(tile(big, 1.12, 0), a.name),
        "icon-maskable.svg": svg(tile(big, 0.94, 0), a.name),
        "favicon.svg": svg(tile(small, 1.32, 22.5), a.name),
        "mark-on-dark.svg": svg(big, a.name, 64),
        "mark-one-colour.svg": svg(mark(a, CLARET, CLARET), a.name, 64),
    }
    for f, text in files.items():
        (out / f).write_text(text, encoding="utf-8")
    if draw:
        for px in (512, 192):
            draw(out / "icon.svg", out / f"icon-{px}.png", px)
        draw(out / "icon-square.svg", out / "apple-touch-icon.png", 180)
        draw(out / "icon-maskable.svg", out / "icon-maskable-512.png", 512)
        small_pngs = [out / f"favicon-{px}.png" for px in (48, 32, 16)]
        for f, px in zip(small_pngs, (48, 32, 16)):
            draw(out / "favicon.svg", f, px)
        ico(small_pngs, out / "favicon.ico")
    print(f"{a.name}: {len(list(out.glob('*icon*')) + list(out.glob('mark-*')))} files in {out}")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""
mark_site.py - the site's mark, every served icon, from one constant.

The site prints one crow: the white silhouette the header carries on every
page (navgen.CROW). Until 2026-12-10 the icons a visitor meets before the page
- the browser tab, the home-screen tile, the link preview - were a different
drawing: the July fog mark in navy, which reads as a smudge on a dark tab, and
a social card still carrying a retired desk name. MARK-2026-12-10: every
served icon is rendered here from navgen.CROW's own path data, white on black,
so the mark in the tab is the mark in the header. Nothing below is drawn by
hand, and no coordinate is repeated: the geometry is read out of the constant.

    python mark_site.py              write the set into docs/
    python mark_site.py OUTDIR       write it somewhere else
    python mark_site.py --check      read-only: exit 1 if docs/crow_mark.svg or
                                     docs/favicon.svg differ from this build

Emits
    crow_mark.svg          the mark on a clear ground, its cuts real holes
    favicon.svg            the tab icon where SVG is taken: the crow's head
    favicon.ico            16, 32 and 48 px, the head
    favicon.png            48 px, the head
    apple-touch-icon.png   180 px, the whole crow on a black plate
    crow_mark_512.png      512 px, the whole crow on a black plate
    og_nebelkraehe.png     1200 x 630 link-preview card: the crow and the name

WHY THE TAB CARRIES THE HEAD. The mark is 2.4 times as wide as it is tall. In
a 16-pixel square the whole bird is fourteen pixels by six and prints as two
grey smudges. The head alone - the same drawing, cut at the neck line the
header already draws - fills the square and stays a bird. From 180 px up the
tile carries the whole crow. At 16 px the eye is left out: it is a third of a
pixel there. Those are the only optical adjustments.

The July mark (mark_build.py, mark_package.py, docs/brand/) is the print kit
and is left as built.

Writing the set needs Pillow, as mark_build.py does; --check does not. ASCII
source.

Drafted by the desk's assistant (claude-fable-5-2) under the operator's
direction, 2026-12-10.
"""

import math
import re
import sys
from pathlib import Path

try:
    from PIL import Image, ImageDraw, ImageFont
except Exception:        # --check reads two SVG files and needs no raster library
    Image = ImageDraw = ImageFont = None

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import navgen  # noqa: E402

VB_W, VB_H = 729.0, 300.0
FONTS = HERE / "docs" / "fonts"
WORD = "NEBELKR\u00c4HE"
LINE = "Retro-Prescient Audit"


def geometry():
    """The four paths of navgen.CROW: body, wing cut, neck stroke, eye."""
    paths = re.findall(r'<path d="([^"]+)"([^>]*)>', navgen.CROW)
    if len(paths) != 4:
        raise SystemExit("navgen.CROW no longer carries four paths - read it before rendering")

    def pts(d):
        nums = [float(x) for x in re.findall(r"-?\d+(?:\.\d+)?", d)]
        return list(zip(nums[0::2], nums[1::2]))

    sw = re.search(r'stroke-width="([\d.]+)"', paths[2][1])
    ml = re.search(r'stroke-miterlimit="([\d.]+)"', paths[2][1])
    return {"body": pts(paths[0][0]), "cut": pts(paths[1][0]),
            "neck": pts(paths[2][0]), "eye": pts(paths[3][0]),
            "d": [p[0] for p in paths],
            "stroke": float(sw.group(1)) if sw else 40.0,
            "miter": float(ml.group(1)) if ml else 12.0}


def stroke_polys(line, width, miterlimit):
    """A polyline's stroke as polygons: butt caps, miter joins."""
    hw = width / 2.0
    out = []
    segs = []
    for (x0, y0), (x1, y1) in zip(line, line[1:]):
        dx, dy = x1 - x0, y1 - y0
        L = math.hypot(dx, dy)
        if L == 0:
            continue
        ux, uy = dx / L, dy / L
        nx, ny = -uy, ux
        segs.append(((x0, y0), (x1, y1), (ux, uy), (nx, ny)))
        out.append([(x0 + nx * hw, y0 + ny * hw), (x1 + nx * hw, y1 + ny * hw),
                    (x1 - nx * hw, y1 - ny * hw), (x0 - nx * hw, y0 - ny * hw)])
    for a, b in zip(segs, segs[1:]):
        P = a[1]
        (u1x, u1y), (n1x, n1y) = a[2], a[3]
        (u2x, u2y), (n2x, n2y) = b[2], b[3]
        cross = u1x * u2y - u1y * u2x
        if abs(cross) < 1e-9:
            continue
        s = -1.0 if cross > 0 else 1.0          # the outer side of the turn
        A = (P[0] + s * n1x * hw, P[1] + s * n1y * hw)
        B = (P[0] + s * n2x * hw, P[1] + s * n2y * hw)
        mx, my = n1x + n2x, n1y + n2y
        ml = math.hypot(mx, my)
        cos_half = ml / 2.0                      # cos of half the turn angle
        if ml > 1e-9 and (1.0 / cos_half) <= miterlimit:
            tip = (P[0] + s * mx / ml * hw / cos_half, P[1] + s * my / ml * hw / cos_half)
            out.append([P, A, tip, B])
        else:
            out.append([P, A, B])
    return out


def mask(g, scale, ox, oy, size, eye=True):
    """The mark as an L mask at `scale`, offset (ox, oy), in a canvas of `size`."""
    T = lambda p: (p[0] * scale + ox, p[1] * scale + oy)
    body = Image.new("L", size, 0)
    ImageDraw.Draw(body).polygon([T(p) for p in g["body"]], fill=255)
    cuts = Image.new("L", size, 0)
    dc = ImageDraw.Draw(cuts)
    dc.polygon([T(p) for p in g["cut"]], fill=255)
    for poly in stroke_polys(g["neck"], g["stroke"], g["miter"]):
        dc.polygon([T(p) for p in poly], fill=255)
    if eye:
        dc.polygon([T(p) for p in g["eye"]], fill=255)
    return Image.composite(Image.new("L", size, 0), body, cuts)


def plate(g, w, h, mark_w, eye=True, dy=0.0, SS=4):
    """The mark `mark_w` px wide, centred on a black plate w x h."""
    W, H = w * SS, h * SS
    s = mark_w * SS / VB_W
    ox = (W - VB_W * s) / 2.0
    oy = (H - VB_H * s) / 2.0 + dy * SS
    m = mask(g, s, ox, oy, (W, H), eye=eye).resize((w, h), Image.LANCZOS)
    img = Image.new("RGB", (w, h), (0, 0, 0))
    img.paste(Image.new("RGB", (w, h), (255, 255, 255)), (0, 0), m)
    return img


def svg_clear(g):
    """crow_mark.svg: white on a clear ground, the cuts real holes."""
    d = g["d"]
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 729 300" width="729" height="300" '
        'role="img" aria-label="NebelKr&#228;he">'
        '<mask id="m" maskUnits="userSpaceOnUse" x="0" y="0" width="729" height="300">'
        f'<path d="{d[0]}" fill="#fff"/><path d="{d[1]}" fill="#000"/>'
        f'<path d="{d[2]}" fill="none" stroke="#000" stroke-width="{g["stroke"]:g}" '
        f'stroke-linejoin="miter" stroke-miterlimit="{g["miter"]:g}"/>'
        f'<path d="{d[3]}" fill="#000"/></mask>'
        f'<path d="{d[0]}" fill="#fff" mask="url(#m)"/></svg>\n')


# The head: everything left of the neck apex, framed in a square.
NECK_X = 268.5
HEAD_BOX = (4.0, 4.0, 268.0, 200.0)      # x0, y0, x1, y1 in the drawing's units
HEAD_FILL = 0.86                         # share of the square the head spans


def head_frame():
    """The square, in drawing units, that frames the head: x, y, side."""
    x0, y0, x1, y1 = HEAD_BOX
    side = max(x1 - x0, y1 - y0) / HEAD_FILL
    return ((x0 + x1) / 2.0 - side / 2.0, (y0 + y1) / 2.0 - side / 2.0, side)


def head_plate(g, px, eye=True, SS=8):
    """The head on a black square px x px."""
    fx, fy, side = head_frame()
    W = px * SS
    s = W / side
    m = mask(g, s, -fx * s, -fy * s, (W, W), eye=eye)
    ImageDraw.Draw(m).rectangle([(NECK_X - fx) * s, 0, W, W], fill=0)
    m = m.resize((px, px), Image.LANCZOS)
    img = Image.new("RGB", (px, px), (0, 0, 0))
    img.paste(Image.new("RGB", (px, px), (255, 255, 255)), (0, 0), m)
    return img


def svg_tab(g):
    """favicon.svg: the head on a black square, from the same four paths."""
    d = g["d"]
    fx, fy, side = head_frame()
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{fx:g} {fy:g} {side:g} {side:g}" '
        'width="64" height="64">'
        f'<rect x="{fx:g}" y="{fy:g}" width="{side:g}" height="{side:g}" fill="#000"/>'
        f'<path d="{d[0]}" fill="#fff"/><path d="{d[1]}" fill="#000"/>'
        f'<path d="{d[2]}" fill="none" stroke="#000" stroke-width="{g["stroke"]:g}" '
        f'stroke-linejoin="miter" stroke-miterlimit="{g["miter"]:g}"/>'
        f'<path d="{d[3]}" fill="#000"/>'
        f'<rect x="{NECK_X:g}" y="{fy:g}" width="{fx + side - NECK_X:g}" height="{side:g}" fill="#000"/>'
        '</svg>\n')


def font(name, size):
    p = FONTS / name
    try:
        return ImageFont.truetype(str(p), size)
    except Exception:
        return None


def tracked(draw, xy, text, fnt, fill, tracking):
    """Text with letter-spacing; returns the width drawn."""
    x, y = xy
    for ch in text:
        draw.text((x, y), ch, font=fnt, fill=fill)
        x += draw.textlength(ch, font=fnt) + tracking
    return x - xy[0] - tracking


def tracked_width(draw, text, fnt, tracking):
    return sum(draw.textlength(ch, font=fnt) for ch in text) + tracking * (len(text) - 1)


def og_card(g, word_font, line_font):
    """1200 x 630: the mark over the name. No name of a retired desk."""
    SS = 2
    W, H = 1200 * SS, 630 * SS
    img = plate(g, 1200, 630, 520, dy=-78, SS=SS * 2).resize((W, H), Image.LANCZOS)
    d = ImageDraw.Draw(img)
    wf = font(word_font, 76 * SS)
    lf = font(line_font, 30 * SS)
    if wf is not None:
        tr = 76 * SS * 0.2
        w = tracked_width(d, WORD, wf, tr)
        tracked(d, ((W - w) / 2.0, 392 * SS), WORD, wf, (255, 255, 255), tr)
    if lf is not None:
        w = d.textlength(LINE, font=lf)
        d.text(((W - w) / 2.0, 508 * SS), LINE, font=lf, fill=(196, 199, 204))
    return img.resize((1200, 630), Image.LANCZOS), (wf is not None and lf is not None)


def find_font(*patterns):
    for pat in patterns:
        hits = sorted(FONTS.glob(pat))
        if hits:
            return hits[0].name
    return ""


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    check = "--check" in sys.argv[1:]
    out = Path(args[0]) if args else HERE / "docs"
    g = geometry()
    clear, tab = svg_clear(g), svg_tab(g)
    if check:
        bad = [n for n, want in (("crow_mark.svg", clear), ("favicon.svg", tab))
               if not (out / n).exists()
               or (out / n).read_text(encoding="utf-8").replace("\r\n", "\n") != want]
        if bad:
            print("MARK - DRIFT: " + ", ".join(bad) + " differ from navgen.CROW's geometry")
            return 1
        print("MARK - current: crow_mark.svg and favicon.svg are navgen.CROW's geometry")
        return 0
    if Image is None:
        print("MARK - Pillow is not installed (pip install pillow); nothing written")
        return 2
    out.mkdir(parents=True, exist_ok=True)
    (out / "crow_mark.svg").write_bytes(clear.encode("utf-8"))
    (out / "favicon.svg").write_bytes(tab.encode("utf-8"))
    frames = [head_plate(g, px, eye=(px >= 32)) for px in (16, 32, 48)]
    frames[2].save(out / "favicon.ico", format="ICO", sizes=[(16, 16), (32, 32), (48, 48)],
                   append_images=frames[:2])
    frames[2].save(out / "favicon.png", optimize=True)
    plate(g, 180, 180, 148, SS=6).save(out / "apple-touch-icon.png", optimize=True)
    plate(g, 512, 512, 432, SS=4).save(out / "crow_mark_512.png", optimize=True)
    wf = find_font("Cinzel-500-latin.woff2", "Cinzel-*-latin.woff2")
    lf = find_font("IBMPlexSans-400-latin.woff2", "IBMPlexSans-*-latin.woff2")
    card, typed = og_card(g, wf, lf)
    card.save(out / "og_nebelkraehe.png", optimize=True)
    if not typed:
        print("MARK - NOTE: a face under docs/fonts did not load; the card carries the mark alone")
    for n in ("crow_mark.svg", "favicon.svg", "favicon.ico", "favicon.png",
              "apple-touch-icon.png", "crow_mark_512.png", "og_nebelkraehe.png"):
        print(f"  {n:24s} {(out / n).stat().st_size:>8,} bytes")
    return 0


if __name__ == "__main__":
    sys.exit(main())

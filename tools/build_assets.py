"""Build the profile README images in the style of pim-cabanlit.vercel.app.

Every image is written twice, as name-dark.svg ("night", the site's default) and
name-light.svg ("paper"), and the README picks one with <picture> to follow the
viewer's GitHub theme, the way the site follows its theme switch.

GitHub shows README images through <img>, which cannot load web fonts, so all text
is converted to outlines from the site's own fonts (Archivo, Newsreader, IBM Plex Mono).

Run from this repo:
    pip install fonttools brotli
    python tools/build_assets.py [path to personal-website/node_modules]
"""

from __future__ import annotations

import io
import math
import random
import sys
from pathlib import Path

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer

REPO = Path(__file__).resolve().parent.parent
OUT = REPO / "assets"
MODULES = Path(sys.argv[1]) if len(sys.argv) > 1 else REPO.parent / "personal-website" / "node_modules"

W = 1200  # every image is 1200 wide, so they scale together at width="100%"

# The site's colour tokens (src/styles/tokens.css).
THEMES = {
    "dark": dict(
        bg="#07080c", deep="#11131b", ink="#f2efe7", soft="#bcb9b0", muted="#8f8d86",
        rule="#252731", blue="#aab9ff", orange="#ff5b2e", teal="#7fe0c5",
        field="#dfe4ff", field_accent="#ff5b2e", dot_min=0.35, dot_max=0.95,
    ),
    "light": dict(
        bg="#f3f0e8", deep="#e7e3d7", ink="#0a0b10", soft="#3c3d44", muted="#63646b",
        rule="#d2cec2", blue="#2538c9", orange="#d13a0f", teal="#0f766e",
        field="#0a0b10", field_accent="#e2461a", dot_min=0.25, dot_max=0.8,
    ),
}


def num(v: float) -> str:
    s = f"{v:.1f}"
    return s[:-2] if s.endswith(".0") else s


# --------------------------------------------------------------------------- fonts

class Face:
    """A static instance of one font, able to turn a line of text into an SVG path."""

    def __init__(self, file: Path, **axes: float):
        tt = TTFont(file)
        if axes and "fvar" in tt:
            tt = instancer.instantiateVariableFont(tt, axes)
            buf = io.BytesIO()
            tt.flavor = None
            tt.save(buf)
            buf.seek(0)
            tt = TTFont(buf)
        self.tt = tt
        self.gs = tt.getGlyphSet()
        self.cmap = tt.getBestCmap()
        self.upm = tt["head"].unitsPerEm
        self.hmtx = tt["hmtx"]
        self.order = tt.getGlyphOrder()
        self.kern = self._read_kerning()
        self.cap = getattr(tt["OS/2"], "sCapHeight", 0) or self.upm * 0.7

    def _read_kerning(self) -> dict:
        """Pair kerning from GPOS (PairPos formats 1 and 2), as {(left, right): x advance}."""
        pairs: dict = {}
        if "GPOS" not in self.tt:
            return pairs
        gpos = self.tt["GPOS"].table
        kern_lookups = set()
        for fr in gpos.FeatureList.FeatureRecord:
            if fr.FeatureTag == "kern":
                kern_lookups.update(fr.Feature.LookupListIndex)
        for li in kern_lookups:
            lookup = gpos.LookupList.Lookup[li]
            for st in lookup.SubTable:
                if lookup.LookupType == 9:
                    st = st.ExtSubTable
                if getattr(st, "LookupType", 2) != 2:
                    continue
                cov = st.Coverage.glyphs
                if st.Format == 1:
                    for first, pset in zip(cov, st.PairSet):
                        for rec in pset.PairValueRecord:
                            v = getattr(rec.Value1, "XAdvance", 0) if rec.Value1 else 0
                            if v:
                                pairs.setdefault((first, rec.SecondGlyph), v)
                elif st.Format == 2:
                    c1 = st.ClassDef1.classDefs
                    c2 = st.ClassDef2.classDefs
                    seconds: dict = {}
                    for g, c in c2.items():
                        seconds.setdefault(c, []).append(g)
                    for first in cov:
                        rec1 = st.Class1Record[c1.get(first, 0)]
                        for cls2, rec2 in enumerate(rec1.Class2Record):
                            v = getattr(rec2.Value1, "XAdvance", 0) if rec2.Value1 else 0
                            if not v or cls2 == 0:
                                continue
                            for second in seconds.get(cls2, []):
                                pairs.setdefault((first, second), v)
        return pairs

    def _glyphs(self, text: str):
        names = []
        for ch in text:
            g = self.cmap.get(ord(ch))
            if g is None:
                raise ValueError(f"{ch!r} is not in the font")
            names.append(g)
        return names

    def layout(self, text: str, size: float, track: float = 0.0):
        """Glyph names with their x offsets (in px), and the total width."""
        s = size / self.upm
        names = self._glyphs(text)
        xs, x = [], 0.0
        for i, g in enumerate(names):
            xs.append(x)
            x += self.hmtx[g][0] * s + track * size
            if i + 1 < len(names):
                x += self.kern.get((g, names[i + 1]), 0) * s
        width = x - (track * size if names else 0)
        return names, xs, width

    def width(self, text: str, size: float, track: float = 0.0) -> float:
        return self.layout(text, size, track)[2]

    def glyph_path(self, g: str, size: float, x: float, y: float) -> str:
        s = size / self.upm
        pen = SVGPathPen(self.gs, ntos=num)
        self.gs[g].draw(TransformPen(pen, (s, 0, 0, -s, x, y)))
        return pen.getCommands()

    def path(self, text: str, size: float, x: float, y: float, anchor: str = "start", track: float = 0.0) -> str:
        names, xs, width = self.layout(text, size, track)
        if anchor == "middle":
            x -= width / 2
        elif anchor == "end":
            x -= width
        return "".join(self.glyph_path(g, size, x + dx, y) for g, dx in zip(names, xs))


ARCHIVO = MODULES / "@fontsource-variable/archivo/files/archivo-latin-wdth-normal.woff2"
NEWSREADER = MODULES / "@fontsource-variable/newsreader/files/newsreader-latin-opsz-normal.woff2"
PLEX = MODULES / "@fontsource/ibm-plex-mono/files"

DISPLAY = Face(ARCHIVO, wght=800, wdth=62)        # .display: font-stretch 62%, weight 800
HEADER = Face(ARCHIVO, wght=700, wdth=100)        # the name in the site header
SERIF = Face(NEWSREADER, wght=350, opsz=28)       # .hero-statement
SERIF_SMALL = Face(NEWSREADER, wght=400, opsz=14)
MONO = Face(PLEX / "ibm-plex-mono-latin-400-normal.woff2")
LABEL_TRACK = 0.09                                # --tracking-label


def text(face: Face, s: str, size: float, x: float, y: float, fill: str, anchor: str = "start",
         track: float = 0.0, extra: str = "") -> str:
    return f'<path d="{face.path(s, size, x, y, anchor, track)}" fill="{fill}"{extra}/>'


def label(s: str, x: float, y: float, fill: str, size: float = 12, anchor: str = "start") -> str:
    return text(MONO, s.upper(), size, x, y, fill, anchor, LABEL_TRACK)


def star(cx: float, cy: float, r: float, color: str, width: float) -> str:
    """The site's ✳ mark, drawn as four strokes."""
    lines = []
    for k in range(4):
        a = math.pi / 4 * k
        dx, dy = r * math.cos(a), r * math.sin(a)
        lines.append(f'M{num(cx - dx)} {num(cy - dy)}L{num(cx + dx)} {num(cy + dy)}')
    return f'<path d="{"".join(lines)}" stroke="{color}" stroke-width="{width}" stroke-linecap="round" fill="none"/>'


def arrow_ne(x: float, y: float, s: float, color: str, width: float) -> str:
    """↗, with (x, y) at its lower left."""
    return (f'<path d="M{num(x)} {num(y)}L{num(x + s)} {num(y - s)}M{num(x + s * 0.3)} {num(y - s)}'
            f'L{num(x + s)} {num(y - s)}L{num(x + s)} {num(y - s * 0.7)}" stroke="{color}" '
            f'stroke-width="{width}" stroke-linecap="square" fill="none"/>')


def arrow_down(x: float, y: float, s: float, color: str, width: float, cls: str = "") -> str:
    """↓, with (x, y) at its top."""
    c = f' class="{cls}"' if cls else ""
    return (f'<path{c} d="M{num(x)} {num(y)}L{num(x)} {num(y + s)}M{num(x - s * 0.32)} {num(y + s * 0.68)}'
            f'L{num(x)} {num(y + s)}L{num(x + s * 0.32)} {num(y + s * 0.68)}" stroke="{color}" '
            f'stroke-width="{width}" fill="none"/>')


def write(name: str, height: int, build, title: str) -> None:
    for theme, t in THEMES.items():
        body, style = build(t)
        svg = (
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {height}" width="{W}" height="{height}" '
            f'role="img" aria-label="{title}"><title>{title}</title>'
            f'<style>{style}@media (prefers-reduced-motion: reduce){{*{{animation:none!important}}}}</style>'
            f'{body}</svg>'
        )
        path = OUT / f"{name}-{theme}.svg"
        path.write_text(svg, encoding="utf-8")
        print(f"{path.relative_to(REPO)}  {len(svg) / 1024:.0f} KB")


# --------------------------------------------------------------------------- hero

def orb_points(seed: int = 7):
    """Points for the particle orb: a sphere, a faint inner sphere and a tilted ring."""
    rnd = random.Random(seed)
    pts = []  # (x, y, r, kind) with kind in back, sphere, inner, front

    def sphere(n, radius, kind):
        for _ in range(n):
            z = rnd.uniform(-1, 1)
            phi = rnd.uniform(0, 2 * math.pi)
            rr = math.sqrt(1 - z * z)
            pts.append((rr * math.cos(phi) * radius, rr * math.sin(phi) * radius, z, kind))

    sphere(1000, 1.0, "sphere")
    sphere(170, 0.46, "inner")
    tilt = math.radians(-24)
    for _ in range(520):
        t = rnd.uniform(0, 2 * math.pi)
        a = 1.78 * (1 + rnd.gauss(0, 0.012))
        b = 0.09 * (1 + rnd.gauss(0, 0.25))
        ex, ey = a * math.cos(t), b * math.sin(t)
        x = ex * math.cos(tilt) - ey * math.sin(tilt)
        y = ex * math.sin(tilt) + ey * math.cos(tilt)
        pts.append((x, y, 0, "front" if math.sin(t) > 0 else "back"))
    return pts


ORB = orb_points()


def hero(t):
    H = 540
    pad = 48
    rnd = random.Random(11)
    cx, cy, R = 905, 182, 104

    dots = {"back": [], "sphere": [], "inner": [], "front": []}
    for x, y, z, kind in ORB:
        if kind == "sphere":
            op = t["dot_min"] + (t["dot_max"] - t["dot_min"]) * rnd.random() * (0.55 + 0.45 * abs(z))
        elif kind == "inner":
            op = t["dot_min"] * 0.8
        elif kind == "front":
            op = t["dot_max"]
        else:
            op = t["dot_min"]
        color = t["field_accent"] if rnd.random() < 0.13 else t["field"]
        r = rnd.uniform(0.55, 1.35) if kind != "front" else rnd.uniform(0.8, 1.6)
        tw = rnd.random()
        cls = ' class="tw1"' if tw < 0.08 else (' class="tw2"' if tw < 0.16 else "")
        dots[kind].append(
            f'<circle{cls} cx="{num(cx + x * R)}" cy="{num(cy + y * R)}" r="{num(r)}" fill="{color}" '
            f'opacity="{op:.2f}"/>'
        )
    orb = (
        f'<g>{"".join(dots["back"])}</g>'
        f'<g class="spin">{"".join(dots["inner"])}{"".join(dots["sphere"])}</g>'
        f'<g>{"".join(dots["front"])}</g>'
    )

    # Header: the name with the accent dot, and the site's title on the right.
    head_w = HEADER.width("PIM CABANLIT", 22)
    header = (
        text(HEADER, "PIM CABANLIT", 22, pad, 62, t["ink"])
        + f'<circle cx="{num(pad + head_w + 10)}" cy="55" r="4.5" fill="{t["orange"]}"/>'
        + label("Notebook & portfolio", W - pad, 61, t["muted"], size=14, anchor="end")
    )

    statement = (
        text(SERIF, "I work with data and AI to solve", 31, pad, 148, t["ink"], track=-0.01)
        + text(SERIF, "problems and build useful things.", 31, pad, 188, t["ink"], track=-0.01)
    )
    award_x = pad
    award = (
        label("Grand Prize", award_x, 240, t["ink"], size=14)
        + star(award_x + MONO.width("GRAND PRIZE", 14, LABEL_TRACK) + 17, 235, 7, t["orange"], 2.4)
        + label("Inside the Game Hackathon · Microsoft × Premier League",
                award_x + MONO.width("GRAND PRIZE", 14, LABEL_TRACK) + 34, 240, t["soft"], size=14)
    )

    # The name, sized to fill the width, each letter rising into place.
    size = 100
    target = W - 2 * pad
    size *= target / DISPLAY.width("PIM CABANLIT", size, -0.012)
    base = 462
    names, xs, _ = DISPLAY.layout("PIM CABANLIT", size, -0.012)
    cap = DISPLAY.cap * size / DISPLAY.upm
    letters = []
    for i, (g, dx) in enumerate(zip(names, xs)):
        d = DISPLAY.glyph_path(g, size, pad + dx, base)
        if d:
            letters.append(f'<path class="ch" style="animation-delay:{0.08 + i * 0.045:.3f}s" d="{d}" fill="{t["ink"]}"/>')
    name = (
        f'<clipPath id="mask"><rect x="0" y="{num(base - cap - 12)}" width="{W}" height="{num(cap + 16)}"/></clipPath>'
        f'<g clip-path="url(#mask)">{"".join(letters)}</g>'
    )

    foot_y = 516
    foot = f'<rect x="{pad}" y="486" width="{W - 2 * pad}" height="1" fill="{t["rule"]}"/>'
    fx = pad
    for word in ("Data", "AI", "Analytics"):
        foot += label(word, fx, foot_y, t["muted"], size=14)
        fx += MONO.width(word.upper(), 14, LABEL_TRACK) + 40
    foot += label("Scroll", W - pad - 20, foot_y, t["ink"], size=14, anchor="end")
    foot += arrow_down(W - pad - 6, foot_y - 11, 13, t["orange"], 1.6, "nudge")

    body = (
        f'<rect width="{W}" height="{H}" rx="14" fill="{t["bg"]}"/>'
        f"{orb}{header}{statement}{award}{name}{foot}"
    )
    style = (
        f".spin{{transform-box:view-box;transform-origin:{cx}px {cy}px;animation:spin 140s linear infinite}}"
        "@keyframes spin{to{transform:rotate(360deg)}}"
        ".tw1{animation:tw 3.2s ease-in-out infinite}.tw2{animation:tw 4.6s 1.3s ease-in-out infinite}"
        "@keyframes tw{50%{opacity:.08}}"
        f".ch{{animation:rise 1s cubic-bezier(0.16,1,0.3,1) both}}"
        f"@keyframes rise{{from{{transform:translateY({num(cap + 20)}px)}}to{{transform:none}}}}"
        ".nudge{animation:nudge 1.8s cubic-bezier(0.76,0,0.24,1) infinite}"
        "@keyframes nudge{50%{transform:translateY(4px)}}"
    )
    return body, style


# --------------------------------------------------------------------------- band

def band(t):
    H = 116
    size = 66
    base = 82
    phrases = ["Things I’m building", "Things I’m learning", "Ideas I’m still figuring out"]
    parts, x = [], 0.0
    for i, p in enumerate(phrases):
        s = p.upper()
        d = DISPLAY.path(s, size, x, base, track=-0.012)
        if i % 2 == 1:
            parts.append(f'<path d="{d}" fill="none" stroke="{t["ink"]}" stroke-width="1.3"/>')
        else:
            parts.append(f'<path d="{d}" fill="{t["ink"]}"/>')
        x += DISPLAY.width(s, size, -0.012) + 30
        parts.append(star(x + 13, base - 24, 14, t["orange"], 4.6))
        x += 26 + 34
    seq = x
    copies = math.ceil(W / seq) + 1
    track = "".join(f'<g transform="translate({num(seq * k)} 0)">{"".join(parts)}</g>' for k in range(copies))
    body = (
        f'<rect y="0" width="{W}" height="1" fill="{t["rule"]}"/>'
        f'<rect y="{H - 1}" width="{W}" height="1" fill="{t["rule"]}"/>'
        f'<clipPath id="c"><rect y="1" width="{W}" height="{H - 2}"/></clipPath>'
        f'<g clip-path="url(#c)"><g class="track">{track}</g></g>'
    )
    style = (
        f".track{{animation:slide {seq / 55:.1f}s linear infinite}}"
        f"@keyframes slide{{to{{transform:translateX(-{num(seq)}px)}}}}"
    )
    return body, style


# --------------------------------------------------------------------------- section heads

def section_head(title: str, number: str, more: str | None = None):
    def build(t):
        H = 150
        size = 112
        base = 118
        tw = DISPLAY.width(title.upper(), size, -0.012)
        cap = DISPLAY.cap * size / DISPLAY.upm
        body = text(DISPLAY, title.upper(), size, 0, base, t["ink"], track=-0.012)
        body += text(MONO, number, 18, tw + 16, base - cap + 16, t["orange"])
        if more:
            mw = MONO.width(more.upper(), 12, LABEL_TRACK)
            body += label(more, W - 28, base - 4, t["blue"], size=17, anchor="end")
            body += arrow_ne(W - 16, base - 4, 12, t["blue"], 1.8)
        body += f'<rect y="{H - 2}" width="{W}" height="1" fill="{t["rule"]}"/>'
        return body, ""
    return build


# --------------------------------------------------------------------------- Pitch Ledger

def pitch_flow(t):
    H = 300
    kinds = {
        "code": (t["teal"], "Code · data"),
        "ai": (t["blue"], "AI agent"),
        "person": (t["ink"], "A person"),
    }
    steps = [
        ("code", "Match events", "Synthetic feed via", "Azure Event Hubs"),
        ("code", "Stats engine", "Possession, pressing,", "tempo, key moments"),
        ("ai", "Explainer", "Drafts why the", "moment matters"),
        ("ai", "Auditor", "Recomputes every", "figure from events"),
        ("person", "Producer", "Approves or blocks", "before it airs"),
        ("code", "Ledger", "Numbers, evidence", "and audit trail"),
    ]
    bw, bh, y0, gap = 170, 136, 44, 30
    x0 = (W - (6 * bw + 5 * gap)) / 2
    body = f'<rect width="{W}" height="{H}" rx="14" fill="{t["deep"]}"/>'
    style = (
        ".hl{opacity:0;animation:pulse 6s infinite}"
        "@keyframes pulse{0%{opacity:0}6%{opacity:1}18%{opacity:0}100%{opacity:0}}"
    )
    for i, (kind, title, c1, c2) in enumerate(steps):
        color, kind_label = kinds[kind]
        x = x0 + i * (bw + gap)
        body += f'<rect x="{num(x)}" y="{y0}" width="{bw}" height="{bh}" rx="10" fill="{t["bg"]}" stroke="{t["rule"]}" stroke-width="1.5"/>'
        body += (f'<rect class="hl" style="animation-delay:{i}s" x="{num(x)}" y="{y0}" width="{bw}" height="{bh}" '
                 f'rx="10" fill="none" stroke="{color}" stroke-width="2.5"/>')
        body += label(kind_label, x + 16, y0 + 28, color, size=12)
        tsize = 30
        while DISPLAY.width(title.upper(), tsize) > bw - 30:
            tsize -= 1
        body += text(DISPLAY, title.upper(), tsize, x + 16, y0 + 66, t["ink"], track=-0.012)
        for j, line in enumerate((c1, c2)):
            csize = 15.5
            while SERIF_SMALL.width(line, csize) > bw - 30:
                csize -= 0.5
            body += text(SERIF_SMALL, line, csize, x + 16, y0 + 96 + j * 20, t["soft"])
        if i < 5:
            ax = x + bw + 5
            body += (f'<path d="M{num(ax)} {y0 + bh / 2}L{num(ax + gap - 12)} {y0 + bh / 2}M{num(ax + gap - 17)} '
                     f'{y0 + bh / 2 - 5}L{num(ax + gap - 11)} {y0 + bh / 2}L{num(ax + gap - 17)} {y0 + bh / 2 + 5}" '
                     f'stroke="{t["muted"]}" stroke-width="1.6" fill="none"/>')
    # The Auditor can send a draft back to the Explainer.
    ex = x0 + 2 * (bw + gap) + bw / 2
    au = x0 + 3 * (bw + gap) + bw / 2
    yb = y0 + bh
    body += (f'<path d="M{num(au)} {yb}L{num(au)} {yb + 42}L{num(ex)} {yb + 42}L{num(ex)} {yb + 8}" fill="none" '
             f'stroke="{t["orange"]}" stroke-width="1.6" stroke-dasharray="5 5"/>'
             f'<path d="M{num(ex - 5)} {yb + 14}L{num(ex)} {yb + 7}L{num(ex + 5)} {yb + 14}" fill="none" '
             f'stroke="{t["orange"]}" stroke-width="1.6"/>')
    mid = (ex + au) / 2
    pill_w = MONO.width("SENT BACK", 12, LABEL_TRACK) + 26
    body += (f'<rect x="{num(mid - pill_w / 2)}" y="{yb + 30}" width="{num(pill_w)}" height="24" rx="12" '
             f'fill="{t["deep"]}" stroke="{t["orange"]}" stroke-width="1.3"/>')
    body += label("Sent back", mid, yb + 46.5, t["orange"], size=12, anchor="middle")
    body += text(SERIF_SMALL, "a planted false stat was caught here", 15, au + 14, yb + 32, t["orange"])
    # Legend
    lx = x0
    for kind in ("code", "ai", "person"):
        color, kind_label = kinds[kind]
        extra = " · Microsoft Agent Framework on Foundry" if kind == "ai" else ""
        body += f'<circle cx="{num(lx + 4)}" cy="{H - 26}" r="4" fill="{color}"/>'
        body += label(kind_label + extra, lx + 16, H - 21, t["muted"], size=13)
        lx += 16 + MONO.width((kind_label + extra).upper(), 13, LABEL_TRACK) + 34
    return body, style


def pitch_numbers(t):
    H = 176
    cols = [
        ("54", ("Moments flagged", "in the demo match")),
        ("17", ("Aired after audit", "and producer approval")),
        ("~$0.07", ("Model cost for", "the whole match")),
        ("1/1", ("Planted false stat", "caught by the Auditor")),
    ]
    cw = W / 4
    body = f'<rect width="{W}" height="1" fill="{t["rule"]}"/><rect y="{H - 1}" width="{W}" height="1" fill="{t["rule"]}"/>'
    for i, (n, (l1, l2)) in enumerate(cols):
        x = i * cw + (0 if i == 0 else 28)
        if i:
            body += f'<rect x="{num(i * cw)}" y="22" width="1" height="{H - 44}" fill="{t["rule"]}"/>'
        body += text(DISPLAY, n, 88, x, 104, t["ink"], track=-0.012)
        body += label(l1, x, 136, t["muted"], size=14)
        body += label(l2, x, 156, t["muted"], size=14)
    return body, ""


# --------------------------------------------------------------------------- stack

STACK = [
    ("Languages", "Python · TypeScript · JavaScript"),
    ("AI", "Microsoft Foundry · Agent Framework · Claude · Gemini · MCP"),
    ("Data & ML", "Azure Data Explorer · Event Hubs · CatBoost · Postgres · SQLite"),
    ("Web", "Astro · Next.js · React · FastAPI"),
    ("Cloud & tools", "Azure Container Apps · Firebase · Docker · GitHub Actions · Claude Code"),
]


def stack(t):
    row = 58
    H = row * len(STACK) + 1
    body = ""
    for i, (k, v) in enumerate(STACK):
        y = i * row
        body += f'<rect y="{y}" width="{W}" height="1" fill="{t["rule"]}"/>'
        body += label(k, 0, y + 36, t["muted"], size=15)
        size = 23
        while SERIF.width(v, size) > W - 260:
            size -= 0.5
        body += text(SERIF, v, size, 240, y + 38, t["ink"], track=-0.005)
    body += f'<rect y="{H - 1}" width="{W}" height="1" fill="{t["rule"]}"/>'
    return body, ""


# --------------------------------------------------------------------------- elsewhere

def elsewhere(name: str, note: str, last: bool = False):
    def build(t):
        H = 132
        size = 100
        base = 108
        nw = DISPLAY.width(name.upper(), size, -0.012)
        body = f'<rect width="{W}" height="1" fill="{t["rule"]}"/>'
        if last:
            body += f'<rect y="{H - 1}" width="{W}" height="1" fill="{t["rule"]}"/>'
        body += text(DISPLAY, name.upper(), size, 0, base, t["ink"], track=-0.012)
        body += arrow_ne(nw + 14, base - 6, 30, t["orange"], 4)
        body += label(note, W, base - 4, t["muted"], size=17, anchor="end")
        return body, ""
    return build


# --------------------------------------------------------------------------- main

def main() -> None:
    OUT.mkdir(exist_ok=True)
    write("hero", 540, hero, "Pim Cabanlit. I work with data and AI to solve problems and build useful things.")
    write("band", 116, band, "Things I’m building, things I’m learning, ideas I’m still figuring out")
    heads = [
        ("about", "About", "(01)", None),
        ("featured", "Featured build", "(02)", "Read the write-up"),
        ("builds", "More builds", "(03)", "All projects"),
        ("notes", "Notes", "(04)", "The notebook"),
        ("stack", "Stack", "(05)", None),
        ("activity", "Activity", "(06)", None),
        ("elsewhere", "Elsewhere", "(07)", None),
    ]
    for slug, title, n, more in heads:
        write(f"head-{slug}", 150, section_head(title, n, more), title)
    write("pitch-ledger-flow", 300, pitch_flow,
          "How Pitch Ledger works: match events, stats engine, Explainer agent, Auditor agent, producer, ledger")
    write("pitch-ledger-numbers", 176, pitch_numbers,
          "54 moments flagged, 17 aired after audit and approval, about 7 US cents of model cost, 1 of 1 planted false stats caught")
    write("stack", 58 * len(STACK) + 1, stack, "Stack")
    write("elsewhere-linkedin", 132, elsewhere("LinkedIn", "The formal version"), "LinkedIn")
    write("elsewhere-website", 132, elsewhere("Website", "pim-cabanlit.vercel.app", last=True), "Website")


if __name__ == "__main__":
    main()

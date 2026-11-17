#!/usr/bin/env python3
"""Generates the README artwork (assets/light, assets/dark).

Run from the repo root:  python3 scripts/build_assets.py
Edit STACK below, re-run, commit the generated SVGs.
"""
import base64
import io
import os
from html import escape

from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PORTRAIT = os.path.join(ROOT, "assets", "ascii-portrait.png")

THEMES = {
    "dark": dict(ink="#ECE9E2", muted="#8A909B", line="#2B313B", accent="#D9A441", chip="#12161C", glyph=(236, 233, 226)),
    "light": dict(ink="#15171C", muted="#5F6571", line="#D8D9DD", accent="#946508", chip="#F6F6F4", glyph=(21, 23, 28)),
}

SERIF = "'Iowan Old Style','Palatino Linotype',Palatino,'Book Antiqua',Georgia,serif"
SANS = "-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"
MONO = "ui-monospace,'SF Mono',SFMono-Regular,Menlo,Consolas,monospace"

W = 1000

# Each lane is a row of chips that scrolls sideways. Directions alternate.
STACK = [
    ("Languages", ["TypeScript", "JavaScript", "Swift", "Python", "C++", "Java"]),
    ("Frontend", ["HTML5", "CSS3", "React", "Next.js", "Tailwind CSS", "Framer Motion", "GSAP", "Shadcn UI", "Radix UI"]),
    ("Backend", ["Node.js", "Express.js", "FastAPI", "REST APIs", "Firebase", "Prisma", "Google Cloud"]),
    ("Data and AI", ["MongoDB Atlas", "MySQL", "PostgreSQL", "Firebase Firestore", "Gemini API", "OpenAI API", "TensorFlow.js"]),
    ("Tools", ["Git", "GitHub", "VS Code", "Cursor", "Postman", "Figma", "Claude Code"]),
]

LANE_H = 76
LABEL_W = 150
SPEED = 34  # px per second
CHIP_H = 42
CHIP_GAP = 14


def b64_png(img):
    buf = io.BytesIO()
    img.save(buf, "PNG", optimize=True)
    return base64.b64encode(buf.getvalue()).decode()


def portrait_uri(rgb, gain=1.1, invert=False):
    im = Image.open(PORTRAIT).convert("RGBA")
    im = im.resize((620, round(620 * im.height / im.width)), Image.LANCZOS)
    alpha = im.split()[3]
    lum = im.convert("L")
    if invert:
        # light theme: dark ink on a light page, so photo-dark areas must be dense
        lum = Image.eval(lum, lambda v: 255 - v)
    a = Image.composite(lum, Image.new("L", im.size, 0), alpha)
    a = Image.eval(a, lambda v: min(255, int(v * gain)))
    solid = Image.new("RGB", im.size, rgb)
    solid.putalpha(a)
    return "data:image/png;base64," + b64_png(solid)


def svg(width, height, body, title, defs="", style=""):
    st = f"<style>{style}</style>" if style else ""
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" '
        f'viewBox="0 0 {width} {height}" width="{width}" height="{height}" role="img" aria-label="{escape(title)}">'
        f"<title>{escape(title)}</title>{st}<defs>{defs}</defs>{body}</svg>"
    )


def heading(t, text, y=46):
    return (
        f'<text x="0" y="{y}" font-family="{SERIF}" font-size="34" fill="{t["ink"]}" letter-spacing="-0.5">{escape(text)}</text>'
        f'<rect x="0" y="{y + 18}" width="40" height="2" fill="{t["accent"]}"/>'
    )


def hero(t, uri):
    H = 548
    defs = f"""
<linearGradient id="fade" x1="0" y1="0" x2="0" y2="1">
  <stop offset="0" stop-color="#fff"/><stop offset="0.62" stop-color="#fff"/><stop offset="1" stop-color="#000"/>
</linearGradient>
<mask id="m" maskUnits="userSpaceOnUse" x="0" y="40" width="500" height="470">
  <rect x="0" y="40" width="500" height="470" fill="url(#fade)"/>
</mask>
"""
    rows = [
        ("Works in", "TypeScript, Next.js, Node.js"),
        ("Community", "GDG NMIT"),
        ("Reach", "ssrujan246@gmail.com"),
    ]
    body = f'<g mask="url(#m)"><g><image x="34" y="48" width="470" height="{round(470 * 1087 / 1170)}" href="{uri}" xlink:href="{uri}"/></g></g>'
    X = 540
    body += f'<text x="{X}" y="92" font-family="{MONO}" font-size="14" fill="{t["muted"]}">github.com/srujan-s22</text>'
    body += f'<text x="{X - 4}" y="196" font-family="{SERIF}" font-size="112" fill="{t["ink"]}" letter-spacing="-3">Srujan S</text>'
    body += f'<rect x="{X}" y="228" width="56" height="3" fill="{t["accent"]}"/>'
    body += (
        f'<text font-family="{SERIF}" font-size="27" fill="{t["ink"]}" font-style="italic">'
        f'<tspan x="{X}" y="282">I build full-stack web products</tspan>'
        f'<tspan x="{X}" y="318">and the occasional macOS app.</tspan></text>'
    )
    y0 = 372
    for i, (k, v) in enumerate(rows):
        y = y0 + i * 40
        body += f'<line x1="{X}" y1="{y - 24}" x2="{W}" y2="{y - 24}" stroke="{t["line"]}"/>'
        body += f'<text x="{X}" y="{y}" font-family="{MONO}" font-size="14" fill="{t["muted"]}">{k}</text>'
        body += f'<text x="{X + 130}" y="{y}" font-family="{MONO}" font-size="14" fill="{t["ink"]}">{v}</text>'
    yl = y0 + len(rows) * 40 - 24
    body += f'<line x1="{X}" y1="{yl}" x2="{W}" y2="{yl}" stroke="{t["line"]}"/>'
    return svg(W, H, body, "Srujan S, full-stack developer. Portrait rendered in ASCII characters.", defs)


def chip_w(label):
    return round(len(label) * 8.8 + 56)


def lane_unit(items):
    """Repeat items until one loop unit is wide enough to fill the viewport."""
    unit, width = [], 0
    while width < (W - LABEL_W) + 200:
        for it in items:
            unit.append(it)
            width += chip_w(it) + CHIP_GAP
    return unit, width


def chips(t, unit, y):
    out, x = [], 0
    for it in unit:
        w = chip_w(it)
        out.append(
            f'<rect x="{x}" y="{y}" width="{w}" height="{CHIP_H}" rx="{CHIP_H // 2}" fill="{t["chip"]}" stroke="{t["line"]}"/>'
            f'<circle cx="{x + 20}" cy="{y + CHIP_H / 2}" r="3" fill="{t["accent"]}"/>'
            f'<text x="{x + 34}" y="{y + CHIP_H / 2 + 6}" font-family="{SANS}" font-size="17" fill="{t["ink"]}">{escape(it)}</text>'
        )
        x += w + CHIP_GAP
    return "".join(out)


def stack(t):
    top = 100
    n = len(STACK)
    H = top + n * LANE_H + 28
    css = [
        "@media (prefers-reduced-motion: reduce){.lane{animation:none!important}}",
        ".lane{animation-timing-function:linear;animation-iteration-count:infinite}",
    ]
    body = heading(t, "Stack")
    defs = f"""
<linearGradient id="edge" x1="0" y1="0" x2="1" y2="0">
  <stop offset="0" stop-color="#000"/><stop offset="0.07" stop-color="#fff"/>
  <stop offset="0.93" stop-color="#fff"/><stop offset="1" stop-color="#000"/>
</linearGradient>
<mask id="edgemask" maskUnits="userSpaceOnUse" x="{LABEL_W}" y="0" width="{W - LABEL_W}" height="{H}">
  <rect x="{LABEL_W}" y="0" width="{W - LABEL_W}" height="{H}" fill="url(#edge)"/>
</mask>
"""
    lanes = ""
    for i, (label, items) in enumerate(STACK):
        y = top + i * LANE_H
        unit, uw = lane_unit(items)
        dur = round(uw / SPEED, 1)
        frm, to = (0, -uw) if i % 2 == 0 else (-uw, 0)
        css.append(f"@keyframes l{i}{{from{{transform:translateX({frm}px)}}to{{transform:translateX({to}px)}}}}")
        css.append(f".l{i}{{animation-name:l{i};animation-duration:{dur}s}}")
        body += f'<line x1="0" y1="{y}" x2="{W}" y2="{y}" stroke="{t["line"]}"/>'
        body += f'<text x="0" y="{y + LANE_H / 2 + 5}" font-family="{MONO}" font-size="14" fill="{t["muted"]}">{label}</text>'
        cy = y + (LANE_H - CHIP_H) / 2
        lanes += (
            f'<g transform="translate({LABEL_W},0)"><g class="lane l{i}">'
            f'<g>{chips(t, unit, cy)}</g><g transform="translate({uw},0)">{chips(t, unit, cy)}</g>'
            f"</g></g>"
        )
    body += f'<g mask="url(#edgemask)">{lanes}</g>'
    body += f'<line x1="0" y1="{top + n * LANE_H}" x2="{W}" y2="{top + n * LANE_H}" stroke="{t["line"]}"/>'
    body = f'<g transform="translate(0,24)">{body}</g>'
    flat = "; ".join(f"{k}: {', '.join(v)}" for k, v in STACK)
    return svg(W, H + 24, body, "Technology stack. " + flat, defs, "".join(css))


def contact_head(t):
    body = heading(t, "Say hello", y=84)
    body += (
        f'<text x="{W}" y="80" text-anchor="end" font-family="{SERIF}" font-style="italic" font-size="22" fill="{t["muted"]}">'
        f"Building something? I like hearing about it.</text>"
    )
    return svg(W, 112, body, "Say hello")


def pill(t, label, value):
    w, h = 488, 72
    css = (
        ".ring{transform-box:fill-box;transform-origin:center;animation:ring 2.6s ease-out infinite}"
        "@keyframes ring{0%{transform:scale(1);opacity:.7}70%,100%{transform:scale(4);opacity:0}}"
        "@media (prefers-reduced-motion: reduce){.ring{animation:none;opacity:0}}"
    )
    body = f'<rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="36" fill="none" stroke="{t["line"]}"/>'
    body += f'<circle class="ring" cx="36" cy="36" r="4" fill="{t["accent"]}" opacity="0"/>'
    body += f'<circle cx="36" cy="36" r="4" fill="{t["accent"]}"/>'
    body += f'<text x="58" y="42" font-family="{MONO}" font-size="14" fill="{t["muted"]}">{label}</text>'
    body += f'<text x="{w - 32}" y="42" text-anchor="end" font-family="{SANS}" font-size="18" fill="{t["ink"]}">{escape(value)}</text>'
    return svg(w, h, body, f"{label}: {value}", "", css)


def main():
    for name, t in THEMES.items():
        out = os.path.join(ROOT, "assets", name)
        os.makedirs(out, exist_ok=True)
        files = {
            "hero.svg": hero(t, portrait_uri(t["glyph"], 1.1 if name == "dark" else 0.8, invert=name == "light")),
            "stack.svg": stack(t),
            "contact-head.svg": contact_head(t),
            "contact-email.svg": pill(t, "Email", "ssrujan246@gmail.com"),
            "contact-instagram.svg": pill(t, "Instagram", "@srujan_s22"),
        }
        for fn in os.listdir(out):  # drop stale files (e.g. removed sections)
            if fn.endswith(".svg") and fn not in files:
                os.remove(os.path.join(out, fn))
        for fn, content in files.items():
            with open(os.path.join(out, fn), "w") as f:
                f.write(content)
        print(name, len(files), "files")


if __name__ == "__main__":
    main()

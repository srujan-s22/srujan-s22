#!/usr/bin/env python3
"""Generates the README artwork (assets/light, assets/dark).

Run from the repo root:  python3 scripts/build_assets.py
Edit PROJECTS / STACK below, re-run, commit the generated SVGs.
"""
import base64
import io
import os
from html import escape

from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PORTRAIT = os.path.join(ROOT, "assets", "ascii-portrait.png")

THEMES = {
    "dark": dict(ink="#ECE9E2", muted="#8A909B", line="#2B313B", accent="#D9A441", glyph=(236, 233, 226)),
    "light": dict(ink="#15171C", muted="#5F6571", line="#D8D9DD", accent="#946508", glyph=(21, 23, 28)),
}

SERIF = "'Iowan Old Style','Palatino Linotype',Palatino,'Book Antiqua',Georgia,serif"
SANS = "-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"
MONO = "ui-monospace,'SF Mono',SFMono-Regular,Menlo,Consolas,monospace"

W = 1000

STACK = [
    ("Languages", ["TypeScript", "JavaScript", "Swift", "Python", "C++", "Java"]),
    ("Frontend", ["HTML5", "CSS3", "React", "Next.js", "Tailwind CSS", "Framer Motion", "GSAP", "Shadcn UI", "Radix UI"]),
    ("Backend", ["Node.js", "Express.js", "FastAPI", "REST APIs", "Firebase", "Prisma"]),
    ("Databases", ["MongoDB Atlas", "MySQL", "PostgreSQL", "Firebase Firestore"]),
    ("AI and ML", ["Gemini API", "OpenAI API", "TensorFlow.js"]),
    ("Cloud", ["Google Cloud"]),
    ("Tools", ["Git", "GitHub", "VS Code", "Cursor", "Postman", "Figma", "Claude Code"]),
]

# slug, display name, language, two description lines, stack line
PROJECTS = [
    ("queue-less", "QueueLess", "TypeScript",
     ["Campus canteen pre-ordering and queue management.", "Order during class, collect hot meals when they are ready."],
     "Next.js, Tailwind CSS, Docker"),
    ("swasthya-setu", "SwasthyaSetu", "TypeScript",
     ["Finds healthcare access gaps in households and connects", "each need to action. Built for SIH 2026."],
     "TypeScript, Firebase"),
    ("hackleague", "NMIT HackLeague", "TypeScript",
     ["One verified place to run campus hackathons at NMIT:", "registration, teams and administration."],
     "Next.js, Supabase"),
    ("x402-final", "MicroCreate", "TypeScript",
     ["Pay-per-action creative infrastructure where people and AI", "agents request, pay for and receive verified assets."],
     "Next.js, MongoDB"),
    ("driver-drowsiness-detector", "Drowsiness Detector", "JavaScript",
     ["Real-time drowsiness detection that runs entirely in the", "browser, tracking facial landmarks with MediaPipe."],
     "React, Vite, MediaPipe"),
    ("schema-flow", "SchemaFlow", "JavaScript",
     ["Learning management system. Teachers publish courses and", "unit-wise notes, students enroll and study from a dashboard."],
     "Full stack, role-based auth"),
]


def b64_png(img):
    buf = io.BytesIO()
    img.save(buf, "PNG", optimize=True)
    return base64.b64encode(buf.getvalue()).decode()


def portrait_uri(rgb, gain=1.1, invert=False):
    im = Image.open(PORTRAIT).convert("RGBA")
    im = im.resize((620, round(620 * im.height / im.width)), Image.LANCZOS)
    alpha = im.split()[3]
    # glyphs are white on transparent: keep their brightness as alpha, recolor to theme ink
    lum = im.convert("L")
    if invert:
        # light theme: dark ink on a light page, so photo-dark areas must be dense
        lum = Image.eval(lum, lambda v: 255 - v)
    a = Image.composite(lum, Image.new("L", im.size, 0), alpha)
    a = Image.eval(a, lambda v: min(255, int(v * gain)))
    solid = Image.new("RGB", im.size, rgb)
    solid.putalpha(a)
    return "data:image/png;base64," + b64_png(solid)


def svg(width, height, body, title, defs=""):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" '
        f'viewBox="0 0 {width} {height}" width="{width}" height="{height}" role="img" aria-label="{escape(title)}">'
        f"<title>{escape(title)}</title><defs>{defs}</defs>{body}</svg>"
    )


def wrap(items, limit):
    lines, cur = [], ""
    for i, it in enumerate(items):
        piece = it + ("," if i < len(items) - 1 else "")
        if cur and len(cur) + 1 + len(piece) > limit:
            lines.append(cur)
            cur = piece
        else:
            cur = f"{cur} {piece}".strip()
    lines.append(cur)
    return lines


def heading(t, text, sub=None, y=46):
    s = (
        f'<text x="0" y="{y}" font-family="{SERIF}" font-size="34" fill="{t["ink"]}" letter-spacing="-0.5">{escape(text)}</text>'
        f'<rect x="0" y="{y + 18}" width="40" height="2" fill="{t["accent"]}"/>'
    )
    if sub:
        s += (
            f'<text x="{W}" y="{y - 4}" text-anchor="end" font-family="{MONO}" font-size="13" '
            f'fill="{t["muted"]}">{escape(sub)}</text>'
        )
    return s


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
        ("Building", "QueueLess, NMIT HackLeague"),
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


def stack(t):
    LIMIT = 74
    y = 46
    body = heading(t, "Stack")
    y = 100
    for label, items in STACK:
        lines = wrap(items, LIMIT)
        h = 24 + len(lines) * 28
        body += f'<line x1="0" y1="{y}" x2="{W}" y2="{y}" stroke="{t["line"]}"/>'
        body += f'<text x="0" y="{y + 30}" font-family="{MONO}" font-size="14" fill="{t["muted"]}">{label}</text>'
        for j, ln in enumerate(lines):
            body += f'<text x="240" y="{y + 31 + j * 28}" font-family="{SANS}" font-size="19" fill="{t["ink"]}">{escape(ln)}</text>'
        y += h
    body += f'<line x1="0" y1="{y}" x2="{W}" y2="{y}" stroke="{t["line"]}"/>'
    body = f'<g transform="translate(0,24)">{body}</g>'
    return svg(W, y + 4 + 24, body, "Technology stack: " + "; ".join(f"{k}: {', '.join(v)}" for k, v in STACK))


def work_head(t):
    return svg(W, 112, heading(t, "Selected work", y=84), "Selected work")


def project(t, p, last=False):
    slug, name, lang, desc, tech = p
    H = 128
    body = f'<line x1="0" y1="0.5" x2="{W}" y2="0.5" stroke="{t["line"]}"/>'
    body += f'<text x="0" y="56" font-family="{SERIF}" font-size="30" fill="{t["ink"]}" letter-spacing="-0.4">{escape(name)}</text>'
    body += f'<circle cx="5" cy="86" r="4" fill="{t["accent"]}"/>'
    body += f'<text x="18" y="91" font-family="{MONO}" font-size="13" fill="{t["muted"]}">{lang}</text>'
    body += (
        f'<text font-family="{SANS}" font-size="17" fill="{t["ink"]}">'
        f'<tspan x="340" y="46">{escape(desc[0])}</tspan><tspan x="340" y="71">{escape(desc[1])}</tspan></text>'
    )
    body += f'<text x="340" y="98" font-family="{MONO}" font-size="13" fill="{t["muted"]}">{escape(tech)}</text>'
    if last:
        body += f'<line x1="0" y1="{H - 0.5}" x2="{W}" y2="{H - 0.5}" stroke="{t["line"]}"/>'
    return svg(W, H, body, f"{name}: {desc[0]} {desc[1]}")


def contact_head(t):
    body = heading(t, "Say hello", y=84)
    body += (
        f'<text x="{W}" y="80" text-anchor="end" font-family="{SERIF}" font-style="italic" font-size="22" fill="{t["muted"]}">'
        f"Building something? I like hearing about it.</text>"
    )
    return svg(W, 112, body, "Say hello")


def pill(t, label, value):
    w, h = 488, 72
    body = f'<rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="36" fill="none" stroke="{t["line"]}"/>'
    body += f'<circle cx="36" cy="36" r="4" fill="{t["accent"]}"/>'
    body += f'<text x="58" y="42" font-family="{MONO}" font-size="14" fill="{t["muted"]}">{label}</text>'
    body += f'<text x="{w - 32}" y="42" text-anchor="end" font-family="{SANS}" font-size="18" fill="{t["ink"]}">{escape(value)}</text>'
    return svg(w, h, body, f"{label}: {value}")


def main():
    for name, t in THEMES.items():
        out = os.path.join(ROOT, "assets", name)
        os.makedirs(out, exist_ok=True)
        files = {
            "hero.svg": hero(t, portrait_uri(t["glyph"], 1.1 if name == "dark" else 0.8, invert=name == "light")),
            "stack.svg": stack(t),
            "work-head.svg": work_head(t),
            "contact-head.svg": contact_head(t),
            "contact-email.svg": pill(t, "Email", "ssrujan246@gmail.com"),
            "contact-instagram.svg": pill(t, "Instagram", "@srujan_s22"),
        }
        for i, p in enumerate(PROJECTS):
            files[f"project-{p[0]}.svg"] = project(t, p, last=i == len(PROJECTS) - 1)
        for fn, content in files.items():
            with open(os.path.join(out, fn), "w") as f:
                f.write(content)
        print(name, len(files), "files")


if __name__ == "__main__":
    main()

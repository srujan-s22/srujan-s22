#!/usr/bin/env python3
"""Generates the README artwork into assets/ and writes README.md.

Run from the repo root:  python3 scripts/build_assets.py
Edit PROFILE / STACK / FOCUS / LOG below, re-run, commit README.md and the generated SVGs.

Look: dark terminal / IDE panels with a mint + cyan accent. Every panel carries its
own background, so it reads the same on GitHub's light and dark themes.
"""
import os
import random
from html import escape

from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "assets")
# Cut-out portrait: grayscale + alpha (background already removed and tone-mapped).
PORTRAIT = os.path.join(ROOT, "assets", "portrait.png")
ASCII_COLS = 160  # more columns = more detail, smaller characters

# ---------------------------------------------------------------- content

NAME = "Srujan S"
ROLE = "full-stack engineer  //  web + macOS"
TAGLINE = ["I build full-stack web products", "and the occasional macOS app."]
PROFILE = [  # neofetch-style rows in the hero
    ("role", "Full-stack developer"),
    ("focus", "TypeScript · Next.js · Swift"),
    ("building", "Trace, swipe-typing for the Mac"),
    ("community", "GDG NMIT"),
    ("host", "MacBook Air M4 · macOS"),
    ("shell", "zsh · VS Code · Cursor"),
]

STACK = [
    ("languages", ["TypeScript", "JavaScript", "Swift", "Python", "C++", "Java"]),
    ("frontend", ["React", "Next.js", "Tailwind CSS", "Framer Motion", "GSAP", "Shadcn UI", "Radix UI", "HTML5", "CSS3"]),
    ("backend", ["Node.js", "Express.js", "FastAPI", "REST APIs", "Prisma", "Firebase", "Google Cloud"]),
    ("data+ai", ["PostgreSQL", "MongoDB Atlas", "MySQL", "Firestore", "Gemini API", "OpenAI API", "TensorFlow.js"]),
    ("tools", ["Git", "GitHub", "VS Code", "Cursor", "Claude Code", "Postman", "Figma"]),
]

# What I build: four tiles. badge, title, two description lines, tags
FOCUS = [
    ("RT", "Real-time multiplayer",
     ["Synchronized match engines with authoritative", "timing, live rooms and instant leaderboards."],
     ["real-time", "Next.js", "Node.js"]),
    ("AI", "AI-native products",
     ["LLM features that do real work: performance", "coaching, health triage, agent payments."],
     ["Gemini", "OpenAI", "TensorFlow.js"]),
    ("IM", "Tech for real problems",
     ["Healthcare access, agriculture and campus life,", "built for SIH 2026, ideathons and hackathons."],
     ["SIH 2026", "ideathons", "hackathons"]),
    ("OS", "Native Mac tools",
     ["Trace turns the MacBook trackpad into a swipe", "keyboard that types into any app."],
     ["Swift", "macOS", "menu bar"]),
]
PRIVATE_NOTE = "Most of my work lives in private repos. Happy to walk you through it, just ask."

# Highlights, newest first, shown as git log output. kind is the conventional-commit prefix.
LOG = [
    ("a1f3c9e", "feat", "demoed a real-time multiplayer match engine to a live room"),
    ("7be21d4", "feat", "built a healthcare access platform for SIH 2026"),
    ("c04e8aa", "feat", "shipped Trace, swipe-typing for the Mac"),
    ("5d9f0b2", "feat", "building NMIT HackLeague, a campus hackathon platform"),
    ("9e2a7f1", "community", "building with GDG NMIT"),
]
LOG_WIP = "something new, in a private repo"

EMAIL = "ssrujan246@gmail.com"
INSTAGRAM = "srujan_s22"

# ---------------------------------------------------------------- look

C = dict(
    bg="#0A0E14", bar="#10161E", line="#1E2833", text="#E6EDF3", muted="#8B98A5", dim="#4D5966",
    mint="#3DF5A7", cyan="#5CC8FF", amber="#FFC857", red="#FF5F57", violet="#C792EA",
)
KIND_COLOR = {"feat": C["mint"], "community": C["violet"], "fix": C["red"], "wip": C["amber"]}
SANS = "'Inter','SF Pro Display',-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"
MONO = "'JetBrains Mono','SF Mono',SFMono-Regular,ui-monospace,Menlo,Consolas,monospace"
W = 1000
BAR = 44  # window title bar height

BASE_CSS = (
    ".f{animation:fade .5s ease-out both}"
    "@keyframes fade{from{opacity:0;transform:translateY(4px)}to{opacity:1;transform:none}}"
    ".k{animation:key .01s linear both}@keyframes key{from{opacity:0}to{opacity:1}}"
    ".cur{animation:blink 1.1s steps(1) infinite}@keyframes blink{50%{opacity:0}}"
    ".pulse{transform-box:fill-box;transform-origin:center;animation:pulse 2.4s ease-out infinite}"
    "@keyframes pulse{0%{transform:scale(1);opacity:.7}70%,100%{transform:scale(3.6);opacity:0}}"
    "@media (prefers-reduced-motion: reduce){.f,.k,.cur,.pulse,.scan{animation:none!important}.pulse,.scan{opacity:0}}"
)


def d(s):
    return f' style="animation-delay:{s:.2f}s"'


def svg(width, height, body, title, defs="", css=""):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" '
        f'viewBox="0 0 {width} {height}" width="{width}" height="{height}" role="img" aria-label="{escape(title)}">'
        f"<title>{escape(title)}</title><style>{BASE_CSS}{css}</style>"
        f'<defs><pattern id="grid" width="24" height="24" patternUnits="userSpaceOnUse">'
        f'<path d="M24 0H0V24" fill="none" stroke="#FFFFFF" stroke-opacity="0.035"/></pattern>{defs}</defs>'
        f"{body}</svg>"
    )


def window(x, y, w, h, title, right="", grid=True):
    """A terminal window frame: panel, title bar with traffic lights, centred title."""
    s = f'<rect x="{x + 0.5}" y="{y + 0.5}" width="{w - 1}" height="{h - 1}" rx="14" fill="{C["bg"]}" stroke="{C["line"]}"/>'
    if grid:
        s += f'<rect x="{x + 1}" y="{y + BAR}" width="{w - 2}" height="{h - BAR - 1}" rx="13" fill="url(#grid)"/>'
    s += f'<path d="M{x + 14.5} {y + 0.5}H{x + w - 14.5}a14 14 0 0 1 14 14V{y + BAR}H{x + 0.5}V{y + 14.5}a14 14 0 0 1 14-14z" fill="{C["bar"]}" stroke="{C["line"]}"/>'
    for i, col in enumerate(["#FF5F57", "#FEBC2E", "#28C840"]):
        s += f'<circle cx="{x + 24 + i * 20}" cy="{y + BAR / 2}" r="6" fill="{col}"/>'
    s += f'<text x="{x + w / 2}" y="{y + BAR / 2 + 5}" text-anchor="middle" font-family="{MONO}" font-size="13" fill="{C["muted"]}">{escape(title)}</text>'
    if right:
        s += f'<text x="{x + w - 20}" y="{y + BAR / 2 + 5}" text-anchor="end" font-family="{MONO}" font-size="12" fill="{C["dim"]}">{escape(right)}</text>'
    return s


def prompt(x, y, cmd, start, size=15, cps=0.06):
    """'➜ ~ cmd' where the command types itself out one key at a time. Returns (svg, end_time)."""
    cw = size * 0.6
    s = f'<g class="f"{d(start)}>'
    s += f'<text x="{x}" y="{y}" font-family="{MONO}" font-size="{size}" fill="{C["mint"]}" font-weight="700">➜</text>'
    s += f'<text x="{x + cw * 2}" y="{y}" font-family="{MONO}" font-size="{size}" fill="{C["cyan"]}">~</text></g>'
    t = start + 0.25
    for i, ch in enumerate(cmd):
        if ch != " ":
            s += f'<text class="k"{d(t)} x="{x + cw * (4 + i):.1f}" y="{y}" font-family="{MONO}" font-size="{size}" fill="{C["text"]}">{escape(ch)}</text>'
        t += cps
    return s, t


RAMP = " .'`^\",:;Il!i><~+_-?][}{1)(|/tfjrxnuvczXYUJCLQ0OZmwqpdbkhao*#MW&8%B@$"
RAIN_GLYPHS = "01ｱｲｳｴｵｶｷｸｹｺｻｼｽｾｿﾀﾁﾂﾃﾄ:=+*<>"


def ascii_portrait(cols, width, gamma=1.15):
    """Turn the cut-out portrait into rows of (char, tone 0-11). Transparent cells become spaces."""
    im = Image.open(PORTRAIT).convert("LA")
    cw = width / cols
    ch = cw * 1.72
    rows = round(cols * im.height / im.width * cw / ch)
    small = im.resize((cols, rows), Image.LANCZOS)
    out = []
    for y in range(rows):
        row = []
        for x in range(cols):
            v, a = small.getpixel((x, y))
            if a < 110:
                row.append((" ", -1))
                continue
            v = (v / 255) ** gamma
            row.append((RAMP[1 + int(v * (len(RAMP) - 2) + 0.5)], min(11, int(v * 12))))
        out.append(row)
    return out, cw, ch


def tone_colors(n=12):
    stops = [(0, (26, 74, 55)), (0.45, (39, 170, 118)), (0.75, (112, 244, 192)), (1, (246, 255, 251))]
    cols = []
    for i in range(n):
        u = i / (n - 1)
        for (a, ca), (b, cb) in zip(stops, stops[1:]):
            if a <= u <= b:
                k = (u - a) / (b - a)
                cols.append("#%02X%02X%02X" % tuple(int(ca[j] + (cb[j] - ca[j]) * k) for j in range(3)))
                break
    return cols


def matrix_portrait(x0, y0, width):
    """ASCII portrait revealed by Matrix-style falling code on load. Returns (svg, height)."""
    rows, cw, ch = ascii_portrait(ASCII_COLS, width)
    H = len(rows) * ch
    fs = cw * 1.66
    tones = tone_colors()
    rnd = random.Random(22)  # fixed seed: same output on every build
    art = f'<g font-family="{MONO}" font-size="{fs:.2f}">'
    for y, row in enumerate(rows):
        x = 0
        while x < len(row):
            if row[x][0] == " ":
                x += 1
                continue
            x1 = x
            while x1 < len(row) and row[x1][0] != " ":
                x1 += 1
            seg = row[x:x1]
            art += f'<text x="{x0 + x * cw:.1f}" y="{y0 + (y + 1) * ch - 1:.1f}" textLength="{len(seg) * cw:.1f}" lengthAdjust="spacingAndGlyphs">'
            cur, buf = seg[0][1], ""
            for c, t in seg:
                if t != cur:
                    art += f'<tspan fill="{tones[cur]}">{escape(buf)}</tspan>'
                    buf, cur = "", t
                buf += c
            art += f'<tspan fill="{tones[cur]}">{escape(buf)}</tspan></text>'
            x = x1
    art += "</g>"

    # Falling code: one strip per two columns. Each strip is a background-coloured curtain with a
    # bright head glyph and a fading trail above it; sliding down, it uncovers the portrait.
    trail_n = 9
    travel = H + trail_n * ch + 20
    sw = 2 * cw
    rain = f'<g clip-path="url(#artclip)" font-family="{MONO}" font-size="{fs * 1.25:.2f}" text-anchor="middle">'
    for i in range(ASCII_COLS // 2):
        x = x0 + i * sw
        dur, delay = rnd.uniform(1.1, 2.3), rnd.uniform(0.0, 1.0)
        # fallback (no CSS animation or reduced motion): the transform attribute parks it off-screen
        rain += f'<g class="rain" style="animation-duration:{dur:.2f}s;animation-delay:{delay:.2f}s" transform="translate(0 {travel:.0f})">'
        rain += f'<rect x="{x - 0.3:.1f}" y="{y0}" width="{sw + 0.6:.1f}" height="{H + 2:.1f}" fill="{C["bg"]}"/>'
        rain += f'<text x="{x + sw / 2:.1f}" y="{y0 - 2:.1f}" fill="#F4FFFA">{escape(rnd.choice(RAIN_GLYPHS))}</text>'
        for k in range(1, trail_n + 1):
            op = 0.85 * (1 - k / (trail_n + 1))
            rain += f'<text x="{x + sw / 2:.1f}" y="{y0 - 2 - k * ch * 1.15:.1f}" fill="{C["mint"]}" fill-opacity="{op:.2f}">{escape(rnd.choice(RAIN_GLYPHS))}</text>'
        rain += "</g>"
    rain += "</g>"
    clip = f'<clipPath id="artclip"><rect x="{x0 - 2}" y="{y0}" width="{width + 4}" height="{H + 2:.1f}"/></clipPath>'
    css = (f".rain{{animation-name:rain;animation-timing-function:linear;animation-fill-mode:both}}"
           f"@keyframes rain{{from{{transform:translateY(0)}}to{{transform:translateY({travel:.0f}px)}}}}"
           f"@media (prefers-reduced-motion: reduce){{.rain{{animation:none!important}}}}")
    return art + rain, H, clip, css


def corners(x, y, w, h, n=16, col=None):
    col = col or C["mint"]
    p = (f"M{x} {y + n}V{y}H{x + n} M{x + w - n} {y}H{x + w}V{y + n} "
         f"M{x + w} {y + h - n}V{y + h}H{x + w - n} M{x + n} {y + h}H{x}V{y + h - n}")
    return f'<path d="{p}" fill="none" stroke="{col}" stroke-width="2" stroke-opacity="0.7"/>'


def wrap_tags(tags, x_right, y, size=12):
    """Outlined tags laid out right-to-left ending at x_right."""
    s, xr = "", x_right
    for tag in reversed(tags):
        tw = len(tag) * size * 0.61 + 18
        xr -= tw
        s += (f'<rect x="{xr:.1f}" y="{y - 16}" width="{tw:.1f}" height="23" rx="6" fill="none" stroke="{C["line"]}"/>'
              f'<text x="{xr + tw / 2:.1f}" y="{y}" text-anchor="middle" font-family="{MONO}" font-size="{size}" fill="{C["muted"]}">{escape(tag)}</text>')
        xr -= 6
    return s


# ---------------------------------------------------------------- sections

def hero():
    H = 610
    px, py, pw = 36, 92, 420
    art, ph, clip, rain_css = matrix_portrait(px + 1, py, pw - 2)
    defs = f"""{clip}
<linearGradient id="namefill" x1="0" y1="0" x2="1" y2="0">
  <stop offset="0" stop-color="{C["text"]}"/><stop offset="1" stop-color="{C["mint"]}"/>
</linearGradient>
"""
    b = window(0, 0, W, H, "srujan@github: ~ — zsh", "120×36")
    b += art
    b += corners(px - 10, py - 14, pw + 20, ph + 24)
    b += (f'<text x="{px - 10}" y="{py + ph + 38:.0f}" font-family="{MONO}" font-size="11" fill="{C["dim"]}" letter-spacing="1.5">'
          f'ASCII://SRUJAN-S22 · {ASCII_COLS} COLS · DECODED ON LOAD</text>')

    X = 500
    s, t = prompt(X, 96, "whoami", 0.2)
    b += s
    t += 0.15
    b += f'<text class="f"{d(t)} x="{X - 3}" y="166" font-family="{SANS}" font-size="68" font-weight="800" fill="url(#namefill)" letter-spacing="-2">{escape(NAME)}</text>'
    b += f'<text class="f"{d(t + 0.15)} x="{X}" y="200" font-family="{MONO}" font-size="14" fill="{C["mint"]}">{escape(ROLE)}</text>'
    b += (f'<text class="f"{d(t + 0.3)} font-family="{SANS}" font-size="21" fill="{C["text"]}">'
          f'<tspan x="{X}" y="240">{escape(TAGLINE[0])}</tspan><tspan x="{X}" y="268">{escape(TAGLINE[1])}</tspan></text>')
    s, t = prompt(X, 320, "neofetch --short", t + 0.6)
    b += s
    t += 0.1
    y = 354
    for i, (k, v) in enumerate(PROFILE):
        b += (f'<g class="f"{d(t + i * 0.09)}>'
              f'<text x="{X}" y="{y + i * 27}" font-family="{MONO}" font-size="14.5" fill="{C["cyan"]}">{k}</text>'
              f'<text x="{X + 100}" y="{y + i * 27}" font-family="{MONO}" font-size="14.5" fill="{C["dim"]}">:</text>'
              f'<text x="{X + 118}" y="{y + i * 27}" font-family="{MONO}" font-size="14.5" fill="{C["text"]}">{escape(v)}</text></g>')
    t += len(PROFILE) * 0.09
    py2 = y + len(PROFILE) * 27 + 4
    pal = ["#1E2833", "#FF5F57", "#3DF5A7", "#FFC857", "#5CC8FF", "#C792EA", "#7FDBCA", "#E6EDF3"]
    b += f'<g class="f"{d(t + 0.05)}>' + "".join(
        f'<rect x="{X + i * 30}" y="{py2}" width="26" height="14" rx="3" fill="{c}"/>' for i, c in enumerate(pal)) + "</g>"
    s, _ = prompt(X, py2 + 54, "", t + 0.3)
    b += s
    b += f'<rect class="cur" x="{X + 15 * 0.6 * 4}" y="{py2 + 54 - 14}" width="9" height="18" fill="{C["mint"]}"/>'
    return svg(W, H, b, f"{NAME}, {ROLE}. {' '.join(TAGLINE)} ASCII portrait.", defs, rain_css)


def stack():
    col_w = (W - 64) / len(STACK)
    top = BAR + 92
    lh = 27
    rows = max(len(v) for _, v in STACK)
    H = top + 34 + rows * lh + 70
    b = window(0, 0, W, H, "~/stack — tree", "zsh")
    s, t = prompt(32, BAR + 46, "tree ~/stack -L 2", 0.1, cps=0.035)
    b += s
    b += f'<line x1="32" y1="{BAR + 66}" x2="{W - 32}" y2="{BAR + 66}" stroke="{C["line"]}" stroke-dasharray="2 4"/>'
    files = 0
    for i, (cat, items) in enumerate(STACK):
        x = 32 + i * col_w
        b += f'<g class="f"{d(t + 0.1 + i * 0.12)}>'
        b += f'<text x="{x}" y="{top}" font-family="{MONO}" font-size="15" font-weight="700" fill="{C["mint"]}">{cat}/</text>'
        b += f'<text x="{x + col_w - 22}" y="{top}" text-anchor="end" font-family="{MONO}" font-size="12" fill="{C["dim"]}">{len(items):02d}</text>'
        for j, it in enumerate(items):
            branch = "└─" if j == len(items) - 1 else "├─"
            yy = top + 34 + j * lh
            b += f'<text x="{x}" y="{yy}" font-family="{MONO}" font-size="14" fill="{C["dim"]}">{branch}</text>'
            b += f'<text x="{x + 24}" y="{yy}" font-family="{MONO}" font-size="14" fill="{C["text"]}">{escape(it)}</text>'
        b += "</g>"
        files += len(items)
    b += (f'<text class="f"{d(t + 0.9)} x="32" y="{H - 30}" font-family="{MONO}" font-size="13" fill="{C["muted"]}">'
          f'{len(STACK)} directories, {files} files</text>')
    flat = "; ".join(f"{k}: {', '.join(v)}" for k, v in STACK)
    return svg(W, H, b, "Tech stack. " + flat)


def focus():
    """What I build: a 2x2 grid of capability tiles plus a note about private work."""
    top, gap, tile_h = BAR + 90, 16, 178
    tile_w = (W - 64 - gap) / 2
    rows = (len(FOCUS) + 1) // 2
    H = top + rows * tile_h + (rows - 1) * gap + 84
    b = window(0, 0, W, H, "~/focus — cat what-i-build.md", "zsh")
    s, t = prompt(32, BAR + 46, "cat what-i-build.md", 0.1, cps=0.035)
    b += s
    for i, (badge, title, lines, tags) in enumerate(FOCUS):
        x = 32 + (i % 2) * (tile_w + gap)
        y = top + (i // 2) * (tile_h + gap)
        b += f'<g class="f"{d(t + 0.1 + i * 0.12)}>'
        b += f'<rect x="{x + 0.5}" y="{y + 0.5}" width="{tile_w - 1}" height="{tile_h - 1}" rx="12" fill="{C["bar"]}" stroke="{C["line"]}"/>'
        b += f'<rect x="{x + 0.5}" y="{y + 18}" width="3" height="40" rx="1.5" fill="{C["mint"]}"/>'
        b += (f'<rect x="{x + 22}" y="{y + 20}" width="38" height="38" rx="9" fill="{C["mint"]}" fill-opacity="0.1" stroke="{C["mint"]}" stroke-opacity="0.45"/>'
              f'<text x="{x + 41}" y="{y + 44}" text-anchor="middle" font-family="{MONO}" font-size="14" font-weight="700" fill="{C["mint"]}">{badge}</text>')
        b += f'<text x="{x + 74}" y="{y + 46}" font-family="{SANS}" font-size="22" font-weight="700" fill="{C["text"]}" letter-spacing="-0.4">{escape(title)}</text>'
        b += f'<text x="{x + tile_w - 20}" y="{y + 44}" text-anchor="end" font-family="{MONO}" font-size="12" fill="{C["dim"]}">{i + 1:02d}</text>'
        b += f'<text font-family="{SANS}" font-size="15.5" fill="{C["muted"]}">'
        b += "".join(f'<tspan x="{x + 22}" y="{y + 88 + j * 23}">{escape(ln)}</tspan>' for j, ln in enumerate(lines))
        b += "</text>"
        b += f'<line x1="{x + 22}" y1="{y + tile_h - 48}" x2="{x + tile_w - 20}" y2="{y + tile_h - 48}" stroke="{C["line"]}"/>'
        tx = x + 22
        for tag in tags:
            tw = len(tag) * 12 * 0.61 + 18
            b += (f'<rect x="{tx:.1f}" y="{y + tile_h - 36}" width="{tw:.1f}" height="23" rx="6" fill="none" stroke="{C["line"]}"/>'
                  f'<text x="{tx + tw / 2:.1f}" y="{y + tile_h - 20}" text-anchor="middle" font-family="{MONO}" font-size="12" fill="{C["muted"]}">{escape(tag)}</text>')
            tx += tw + 6
        b += "</g>"
    ny = H - 34
    b += (f'<g class="f"{d(t + 0.8)}><rect x="32" y="{ny - 19}" width="9" height="9" rx="2" fill="{C["amber"]}"/>'
          f'<text x="50" y="{ny - 10}" font-family="{MONO}" font-size="13.5" fill="{C["muted"]}">'
          f'<tspan fill="{C["amber"]}">note:</tspan> {escape(PRIVATE_NOTE)}</text></g>')
    flat = " ".join(f"{t_}: {' '.join(l)}" for _, t_, l, _ in FOCUS)
    return svg(W, H, b, "What I build. " + flat + " " + PRIVATE_NOTE)


def log():
    """Highlights as git log --oneline output, ending on a blinking work-in-progress line."""
    top, lh = BAR + 96, 36
    H = top + (len(LOG) + 1) * lh + 30
    b = window(0, 0, W, H, "~/journey — git log", "main")
    s, t = prompt(32, BAR + 46, "git log --oneline --highlights", 0.1, cps=0.03)
    b += s
    b += f'<line x1="32" y1="{BAR + 66}" x2="{W - 32}" y2="{BAR + 66}" stroke="{C["line"]}" stroke-dasharray="2 4"/>'
    gx = 40  # graph rail
    b += f'<line x1="{gx}" y1="{top - 5}" x2="{gx}" y2="{top + len(LOG) * lh - 5}" stroke="{C["line"]}" stroke-width="2"/>'
    rows = [("•" * 7, "wip", LOG_WIP)] + LOG
    for i, (h, kind, msg) in enumerate(rows):
        y = top + i * lh
        col = KIND_COLOR.get(kind, C["cyan"])
        b += f'<g class="f"{d(t + 0.1 + i * 0.1)}>'
        if kind == "wip":
            b += f'<circle class="pulse" cx="{gx}" cy="{y - 5}" r="5" fill="{C["amber"]}"/>'
        b += f'<circle cx="{gx}" cy="{y - 5}" r="5" fill="{C["bg"]}" stroke="{col}" stroke-width="2.5"/>'
        b += f'<text x="{gx + 24}" y="{y}" font-family="{MONO}" font-size="14.5" fill="{C["amber"] if kind != "wip" else C["dim"]}">{escape(h)}</text>'
        x = gx + 24 + 8 * 8.7
        if i == 1:
            dec = "(HEAD -> main)"
            b += (f'<text x="{x}" y="{y}" font-family="{MONO}" font-size="14.5" fill="{C["cyan"]}" font-weight="700">{dec}</text>')
            x += (len(dec) + 1) * 8.7
        if kind == "wip":
            b += f'<text x="{x}" y="{y}" font-family="{MONO}" font-size="14.5" fill="{C["dim"]}">(working tree)</text>'
            x += 15 * 8.7
        b += f'<text x="{x}" y="{y}" font-family="{MONO}" font-size="14.5" fill="{col}" font-weight="700">{kind}:</text>'
        x += (len(kind) + 2) * 8.7
        b += f'<text x="{x}" y="{y}" font-family="{MONO}" font-size="14.5" fill="{C["text"] if kind != "wip" else C["muted"]}">{escape(msg)}</text>'
        if kind == "wip":
            b += f'<rect class="cur" x="{x + (len(msg) + 1) * 8.7}" y="{y - 13}" width="8" height="17" fill="{C["amber"]}"/>'
        b += "</g>"
    flat = "; ".join(f"{k}: {m}" for _, k, m in LOG)
    return svg(W, H, b, "Highlights. " + flat)


GUTTER = 8  # half the gap between two side-by-side halves


def half_frame(side):
    half = W // 2
    return (0, half - GUTTER) if side == 0 else (GUTTER, half - GUTTER)


def contact_head():
    H = 168
    b = window(0, 0, W, H, "~/contact", "zsh")
    s, t = prompt(32, BAR + 44, 'echo "$NEXT_PROJECT"', 0.1, cps=0.035)
    b += s
    b += (f'<text class="f"{d(t + 0.15)} x="32" y="{BAR + 94}" font-family="{SANS}" font-size="30" font-weight="700" fill="{C["text"]}" letter-spacing="-0.6">'
          f'Have an idea worth building? <tspan fill="{C["mint"]}">Let\'s ship it.</tspan></text>')
    return svg(W, H, b, "Have an idea worth building? Let's ship it.")


def contact_pill(cmd, value, side):
    half, h = W // 2, 74
    x0, w = half_frame(side)
    b = f'<rect x="{x0 + 0.5}" y="0.5" width="{w - 1}" height="{h - 1}" rx="14" fill="{C["bg"]}" stroke="{C["line"]}"/>'
    b += f'<circle class="pulse" cx="{x0 + 30}" cy="37" r="4" fill="{C["mint"]}"/><circle cx="{x0 + 30}" cy="37" r="4" fill="{C["mint"]}"/>'
    b += f'<text x="{x0 + 50}" y="42" font-family="{MONO}" font-size="14" fill="{C["mint"]}">{escape(cmd)}</text>'
    b += f'<text x="{x0 + w - 56}" y="42" text-anchor="end" font-family="{SANS}" font-size="18" font-weight="600" fill="{C["text"]}">{escape(value)}</text>'
    b += f'<text x="{x0 + w - 26}" y="43" text-anchor="end" font-family="{MONO}" font-size="18" fill="{C["mint"]}">→</text>'
    return svg(half, h, b, f"{cmd} {value}")


def statusbar():
    H = 34
    b = f'<rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="8" fill="{C["bar"]}" stroke="{C["line"]}"/>'
    b += f'<path d="M8.5 0.5H150V{H - 0.5}H8.5a8 8 0 0 1-8-8V8.5a8 8 0 0 1 8-8z" fill="{C["mint"]}"/>'
    b += f'<text x="20" y="22" font-family="{MONO}" font-size="12.5" font-weight="700" fill="{C["bg"]}">git:main ✓</text>'
    b += f'<text x="168" y="22" font-family="{MONO}" font-size="12.5" fill="{C["muted"]}">0 errors · 0 warnings · always shipping</text>'
    b += f'<text x="{W - 18}" y="22" text-anchor="end" font-family="{MONO}" font-size="12.5" fill="{C["muted"]}">TypeScript · Swift · UTF-8 · <tspan fill="{C["text"]}">srujan-s22</tspan></text>'
    return svg(W, H, b, "Status bar")


def main():
    files = {
        "hero.svg": hero(),
        "stack.svg": stack(),
        "focus.svg": focus(),
        "journey.svg": log(),
        "contact-head.svg": contact_head(),
        "contact-email.svg": contact_pill("$ mail", EMAIL, 0),
        "contact-instagram.svg": contact_pill("$ open ig", "@" + INSTAGRAM, 1),
        "statusbar.svg": statusbar(),
    }
    for fn in os.listdir(OUT):  # drop stale generated files
        if fn.endswith(".svg") and fn not in files:
            os.remove(os.path.join(OUT, fn))
    for fn, content in files.items():
        with open(os.path.join(OUT, fn), "w") as f:
            f.write(content)
    write_readme()
    print(len(files), "files")


def write_readme():
    def img(name, alt, width="100%"):
        return f'<img src="assets/{name}.svg" alt="{escape(alt)}" width="{width}">'

    out = ['<div align="center">', "",
           img("hero", f"{NAME}, {ROLE}"), "",
           img("stack", "Tech stack"), "",
           img("focus", "What I build"), "",
           img("journey", "Highlights"), "",
           img("contact-head", "Get in touch"), "",
           # two links on ONE line with no space between them, so the halves meet exactly
           f'<a href="mailto:{EMAIL}">{img("contact-email", "Email " + EMAIL, "50%")}</a>'
           f'<a href="https://instagram.com/{INSTAGRAM}">{img("contact-instagram", "Instagram @" + INSTAGRAM, "50%")}</a>', "",
           img("statusbar", "Status bar"), "",
           "</div>", ""]
    with open(os.path.join(ROOT, "README.md"), "w") as f:
        f.write("\n".join(out))


if __name__ == "__main__":
    main()

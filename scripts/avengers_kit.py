"""SVG primitives for the Spider-Man x Avengers GitHub profile. Every SVG runs standalone in <img>."""
from base64 import b64encode
from functools import lru_cache
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
THEME = ROOT / "themes" / "avengers"
OUT = ROOT / "assets" / "avengers"

BG = "#080d18"
PANEL = "#0b1220"
PANEL2 = "#111b30"
RED = "#e62429"
RED_BRIGHT = "#ff4d57"
BLUE = "#168bff"
CYAN = "#58c7ff"
GOLD = "#f5c542"
SILVER = "#e5ecf5"
WEB = "#dce5f0"
MUTED = "#8fa3bf"

SANS = "'Segoe UI','DejaVu Sans',Arial,sans-serif"
DISPLAY = "'Impact','Arial Black','Segoe UI',sans-serif"
MONO = "'Cascadia Code','Consolas','Menlo',monospace"


def text(x, y, value, size, color=SILVER, font=SANS, anchor="start", weight=700, space=0, extra=""):
    return (f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" fill="{color}" '
            f'font-family="{font}" text-anchor="{anchor}" letter-spacing="{space}" {extra}>'
            f'{escape(str(value))}</text>')


def group(body, transform="", extra=""):
    t = f' transform="{transform}"' if transform else ""
    e = f' {extra}' if extra else ""
    return f'<g{t}{e}>{body}</g>'


def path(d, fill="none", stroke="none", width=1, extra=""):
    e = f' {extra}' if extra else ""
    return f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{width}"{e}/>'


def circle(x, y, r, fill, stroke="none", width=1, extra=""):
    e = f' {extra}' if extra else ""
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{width}"{e}/>'


def box(x, y, w, h, color, extra=""):
    e = f' {extra}' if extra else ""
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{color}"{e}/>'


@lru_cache(None)
def art(name):
    return b64encode((THEME / "art" / (name + ".webp")).read_bytes()).decode("ascii")


def picture(name, x, y, w, h, extra=""):
    e = f' {extra}' if extra else ""
    return (f'<image x="{x}" y="{y}" width="{w}" height="{h}" preserveAspectRatio="xMidYMid slice" '
            f'href="data:image/webp;base64,{art(name)}"{e}/>')


def motion(values, duration, delay=0, kind="translate", key_times=""):
    kt = f' keyTimes="{key_times}"' if key_times else ""
    return (f'<animateTransform attributeName="transform" type="{kind}" values="{values}" '
            f'dur="{duration}s" begin="-{delay}s" repeatCount="indefinite"{kt}/>')


def pulse(values, duration, delay=0):
    return (f'<animate attributeName="opacity" values="{values}" dur="{duration}s" '
            f'begin="-{delay}s" repeatCount="indefinite"/>')


def dash_anim(length, duration, delay=0):
    return (f'<animate attributeName="stroke-dashoffset" values="{length};0;0;{length}" '
            f'keyTimes="0;0.35;0.82;1" dur="{duration}s" begin="-{delay}s" repeatCount="indefinite"/>')


def gradient(name, *colors, horizontal=False):
    stops = "".join(f'<stop offset="{i/(len(colors)-1):.2f}" stop-color="{v}"/>' for i, v in enumerate(colors))
    return f'<linearGradient id="{name}" x2="{int(horizontal)}" y2="{int(not horizontal)}">{stops}</linearGradient>'


def svg(title, height, body, defs="", width=1200):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
            f'viewBox="0 0 {width} {height}" role="img"><title>{escape(title)}</title>'
            f'<defs>{defs}</defs>{body}</svg>')


def spider_emblem(x, y, scale=1.0, color=RED):
    """Crisp minimalist Spider-Man emblem."""
    body = (
        '<ellipse cx="0" cy="-7" rx="4.5" ry="5.5" fill="' + color + '"/>'
        '<path d="M0 -2 L6 8 L0 19 L-6 8 Z" fill="' + color + '"/>'
        '<g fill="none" stroke="' + color + '" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round">'
        '<path d="M-4 -8 L-15 -16 L-21 -26"/>'
        '<path d="M-5 -3 L-18 -6 L-25 -14"/>'
        '<path d="M-5 3 L-18 8 L-23 19"/>'
        '<path d="M-3 8 L-13 18 L-16 30"/>'
        '<path d="M4 -8 L15 -16 L21 -26"/>'
        '<path d="M5 -3 L18 -6 L25 -14"/>'
        '<path d="M5 3 L18 8 L23 19"/>'
        '<path d="M3 8 L13 18 L16 30"/>'
        '</g>'
    )
    return group(body, f"translate({x} {y}) scale({scale})")


def chapter(title, x, y, label="", end=1174):
    """Avengers HUD section header with Spider emblem and crimson-to-blue laser rail."""
    w = end - x
    return (
        spider_emblem(x + 22, y - 12, 0.72, RED) +
        text(x + 56, y, title, 34, SILVER, SANS, weight=800, space=3) +
        text(end, y - 2, label, 20, CYAN, SANS, "end", weight=700, space=1.2) +
        box(x, y + 12, round(w * 0.36), 3, RED, 'rx="1.5"') +
        box(x + round(w * 0.36) + 6, y + 12, round(w * 0.64) - 6, 2, BLUE, 'rx="1" opacity="0.65"')
    )


def spiderman_swing_sprite(scale=1.0):
    """Recognizable Spider-Man swinging silhouette with glowing white eye lenses and red/blue suit accents."""
    return group(
        # Taut silver web line up to anchor
        '<line x1="16" y1="-34" x2="0" y2="-390" stroke="#dce5f0" stroke-opacity="0.82" stroke-width="1.8"/>'
        '<line x1="16" y1="-34" x2="0" y2="-390" stroke="#168bff" stroke-opacity="0.32" stroke-width="4.2"/>'
        # Raised web-holding arm
        + path("M6 -10 L15 -28 L19 -38 L13 -39 L6 -24 L-1 -13 Z", "#131929", RED_BRIGHT, 1.3)
        # Head & mask
        + '<ellipse cx="3" cy="-12" rx="6.6" ry="8.0" transform="rotate(-10 3 -12)" fill="#b91c22" stroke="#ff5c63" stroke-width="1.1"/>'
        # Iconic glowing white eye lenses
        + path("M4 -14.2 L9.0 -15.8 L8.0 -11.4 Z", "#ffffff")
        + path("M0.5 -13.0 L3.4 -14.0 L2.7 -10.8 Z", "#e5ecf5")
        # Athletic torso (crimson chest + midnight blue suit)
        + path("M-2 -7 C7 -7 12 0 9 9 C5 16 -3 19 -11 15 C-14 10 -12 -2 -2 -7 Z", "#111a2e", RED_BRIGHT, 1.3)
        + path("M-2 -5 L6 1 L2 8 L-6 3 Z", RED)
        # Trailing arm
        + path("M-8 -1 L-22 7 L-32 14 L-29 19 L-17 11 L-5 4 Z", "#111a2e", CYAN, 1.2)
        # Forward tucked leg
        + path("M4 11 L19 21 L13 37 L8 35 L12 23 L-2 17 Z", "#111a2e", RED_BRIGHT, 1.2)
        # Trailing extended leg
        + path("M-8 13 L-24 25 L-40 33 L-37 38 L-19 30 L-3 20 Z", "#111a2e", CYAN, 1.2),
        f"scale({scale})"
    )


def number(value):
    return f"{value:,}".replace(",", ".")

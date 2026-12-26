"""Dynamic New York City & Avengers Tower sky banner with animated webs, swinging Spider-Man, and seasonal effects."""
import datetime as dt
import os
import random
from math import cos, sin, tau

from avengers_kit import (BG, BLUE, CYAN, GOLD, MONO, OUT, RED, RED_BRIGHT, SANS, SILVER, THEME, WEB,
                          box, circle, dash_anim, group, motion, path, picture, pulse,
                          spiderman_swing_sprite, svg, text)
from avengers_art import skyline_scene
from lunar import in_tet_season

VIETNAM = dt.timezone(dt.timedelta(hours=7))
SKIES = {"dawn": "Bình minh", "day": "Ban trưa", "sunset": "Hoàng hôn", "night": "Về đêm"}


def sky(hour):
    if 5 <= hour < 11:
        return "dawn"
    if 11 <= hour < 17:
        return "day"
    if 17 <= hour < 19:
        return "sunset"
    return "night"


def season(date, birthday=""):
    if birthday and date.strftime("%m-%d") == birthday:
        return "birthday"
    if in_tet_season(date):
        return "tet"
    if date.month == 12:
        return "snow"
    return "embers"


def corner_webs():
    """Animated spider webs extending from top-right and top-left corners with gentle breeze sway."""
    tr_spokes = [
        ("M1200 0 L810 34", 410, 0.0),
        ("M1200 0 L855 128", 380, 0.5),
        ("M1200 0 L928 228", 360, 1.0),
        ("M1200 0 L1026 306", 360, 1.5),
        ("M1200 0 L1138 358", 370, 2.0),
    ]
    tr_rings = [
        ("M1112 8 Q1121 28 1124 36 Q1139 58 1145 66 Q1166 83 1176 89 Q1191 96 1196 98", 320, 2.2, WEB, 0.42),
        ("M1018 16 Q1036 52 1043 68 Q1072 110 1084 125 Q1124 158 1144 170 Q1174 184 1188 189", 460, 3.0, RED_BRIGHT, 0.42),
        ("M922 25 Q948 76 959 100 Q1002 162 1020 185 Q1078 234 1109 252 Q1156 273 1179 280", 620, 3.8, WEB, 0.34),
        ("M836 32 Q870 98 885 128 Q940 208 964 238 Q1038 302 1078 325 Q1139 352 1169 360", 740, 4.6, CYAN, 0.30),
    ]
    tr = ""
    for d, length, delay in tr_spokes:
        tr += (f'<path d="{d}" fill="none" stroke="{WEB}" stroke-opacity="0.34" stroke-width="1.25" '
               f'stroke-dasharray="{length}" stroke-dashoffset="{length}">{dash_anim(length, 16, delay)}</path>')
    for d, length, delay, col, op in tr_rings:
        tr += (f'<path d="{d}" fill="none" stroke="{col}" stroke-opacity="{op}" stroke-width="1.25" '
               f'stroke-dasharray="{length}" stroke-dashoffset="{length}">{dash_anim(length, 16, delay)}</path>')
    tr_group = group(
        group(motion("0 1200 0;1.5 1200 0;0 1200 0", 11, 0, "rotate") + tr)
    )

    tl_spokes = [
        ("M0 0 L285 34", 310, 0.4),
        ("M0 0 L235 128", 290, 0.9),
        ("M0 0 L152 212", 280, 1.4),
        ("M0 0 L52 256", 270, 1.9),
    ]
    tl_rings = [
        ("M122 15 Q108 44 100 58 Q74 88 61 99 Q34 114 20 121", 260, 2.5, WEB, 0.34),
        ("M226 27 Q200 80 185 106 Q137 158 113 178 Q64 204 37 216", 420, 3.4, CYAN, 0.34),
    ]
    tl = ""
    for d, length, delay in tl_spokes:
        tl += (f'<path d="{d}" fill="none" stroke="{WEB}" stroke-opacity="0.28" stroke-width="1.15" '
               f'stroke-dasharray="{length}" stroke-dashoffset="{length}">{dash_anim(length, 18, delay)}</path>')
    for d, length, delay, col, op in tl_rings:
        tl += (f'<path d="{d}" fill="none" stroke="{col}" stroke-opacity="{op}" stroke-width="1.15" '
               f'stroke-dasharray="{length}" stroke-dashoffset="{length}">{dash_anim(length, 18, delay)}</path>')
    tl_group = group(
        group(motion("0 0 0;-1.3 0 0;0 0 0", 13, 1, "rotate") + tl)
    )

    # Occasional cinematic web-shoot line across the upper NYC sky
    shot1 = (f'<path d="M0 165 Q280 105 620 26" fill="none" stroke="{WEB}" stroke-width="1.8" stroke-linecap="round" '
             f'stroke-dasharray="680" stroke-dashoffset="680">'
             f'<animate attributeName="stroke-dashoffset" values="680;680;0;0;0" keyTimes="0;0.14;0.24;0.38;1" dur="14s" repeatCount="indefinite"/>'
             f'<animate attributeName="opacity" values="0;0;0.82;0.35;0;0" keyTimes="0;0.13;0.20;0.34;0.42;1" dur="14s" repeatCount="indefinite"/>'
             f'</path>')
    shot2 = (f'<path d="M1200 220 Q920 155 660 44" fill="none" stroke="{CYAN}" stroke-width="1.5" stroke-linecap="round" '
             f'stroke-dasharray="620" stroke-dashoffset="620">'
             f'<animate attributeName="stroke-dashoffset" values="620;620;0;0;0" keyTimes="0;0.58;0.68;0.80;1" dur="17s" repeatCount="indefinite"/>'
             f'<animate attributeName="opacity" values="0;0;0.75;0.3;0;0" keyTimes="0;0.57;0.64;0.77;0.84;1" dur="17s" repeatCount="indefinite"/>'
             f'</path>')
    return tr_group + tl_group + shot1 + shot2


def swinging_spiderman():
    """Smooth SMIL parabolic swing of Spider-Man across the NYC skyline."""
    glide = motion("-110 85;220 198;560 224;900 155;1320 40", 15, 2.5, "translate")
    pendulum = motion("26 0 -320;4 0 -320;-28 0 -320", 15, 2.5, "rotate")
    fade = pulse("0;0.96;1;0.96;0", 15, 2.5)
    return group(glide + fade + group(pendulum + spiderman_swing_sprite(1.32)))


def embers(rng):
    """Drifting Spider-Man red & electric-blue Spider-Verse sparks."""
    items = []
    for i in range(22):
        x = rng.randint(30, 1170)
        y = rng.randint(240, 560)
        dx = rng.randint(-55, 55)
        dy = rng.randint(150, 290)
        col = [RED_BRIGHT, BLUE, CYAN, WEB][i % 4]
        r = 1.4 + (i % 4) * 0.55
        items.append(group(
            motion(f"{x} {y};{x+dx} {y-dy}", 10 + i % 7, i * 1.4) +
            pulse("0;0.85;0.65;0", 10 + i % 7, i * 1.4) +
            circle(0, 0, r, col)
        ))
    return "".join(items)


def snow(rng):
    body = []
    for i in range(64):
        x = rng.randint(-60, 1200)
        body.append(group(motion(f"{x} -8;{x+52} 190;{x+28} 380;{x+86} 615", 9 + i % 9, i * 2.8) +
                          circle(0, 0, 1 + i % 4 * .72, "#fff"), extra=f'opacity="{.42 + i % 5 * .11:.2f}"'))
    return "".join(body)


def tet():
    line = path("M0 0Q65 98 135 0", "none", "#551916", 3)
    for x, y in [(25, 30), (68, 49), (110, 30)]:
        lantern = (box(-10, 0, 20, 50, "#722119") + circle(0, 25, 21, "#c82216", GOLD, 2) +
                   path("M-3 5Q-18 25 -3 45M3 5Q18 25 3 45M0 5V45M0 50V67", "none", GOLD, 2))
        line += group(group(motion("-6;5;-6", 4, x * .12, "rotate") + lantern), f"translate({x} {y})")
    return line


def fireworks():
    bursts = []
    for x, y, hue, delay in ((460, 195, "#ffdf82", 0), (140, 240, "#58c7ff", 1.8), (940, 120, "#ff5c63", 3.4)):
        sparks = "".join(path(f"M{72*cos(a):.1f} {72*sin(a):.1f}L{92*cos(a):.1f} {92*sin(a):.1f}",
                              "none", hue, 2.8) for a in (i * tau / 22 for i in range(22)))
        bursts.append(group(group(motion(".01;1;1.12;1.22", 4.8, delay, "scale") +
                                  pulse("0;1;0;0", 4.8, delay) + sparks), f"translate({x} {y})"))
    return "".join(bursts)


def banner(phase, weather):
    rng = random.Random(616)  # Earth-616
    title = f"Bình An · Spider-Man × Avengers · {SKIES[phase]} ở New York"
    sky_body, sky_defs = skyline_scene(phase)
    scene = sky_body

    # Subtle bottom-left cinematic vignette + Stark HUD badge
    scene += box(0, 446, 1200, 150, "url(#bFade)")

    if phase == "night":
        for _ in range(28):
            x, y = rng.randint(24, 1176), rng.randint(10, 165)
            scene += group(pulse(".15;1;.15", 3 + rng.randrange(3), x / 10) + circle(x, y, 1.4, "#fff"))

    # Animated corner webs + swinging Spider-Man + glowing particles
    scene += corner_webs()
    scene += swinging_spiderman()
    scene += embers(rng)

    if weather == "snow":
        scene += snow(rng)
    elif weather == "tet":
        scene += tet()
    elif weather == "birthday":
        scene += fireworks()

    # Sleek Stark / Earth-616 HUD corner stamp (bottom-left)
    scene += (
        box(28, 526, 4, 42, RED, 'rx="2"') +
        text(44, 546, "SPIDER-MAN  ×  AVENGERS  ·  EARTH-616", 18, SILVER, SANS, weight=800, space=2.4) +
        text(44, 567, f"NEW YORK SKYLINE  ·  {SKIES[phase].upper()}  ·  @nguyenminhbinhan", 13.5, CYAN, MONO, weight=600, space=1.2)
    )

    # Top/bottom crisp Stark edge bars
    scene += box(0, 0, 1200, 3, "url(#topBar)")
    defs = (
        '<linearGradient id="bFade" x2="0" y2="1">'
        '<stop offset="0" stop-color="#080d18" stop-opacity="0"/>'
        '<stop offset="0.72" stop-color="#080d18" stop-opacity="0.72"/>'
        '<stop offset="1" stop-color="#080d18" stop-opacity="0.98"/>'
        '</linearGradient>'
        '<linearGradient id="topBar" x2="1" y2="0">'
        f'<stop offset="0" stop-color="{RED}"/>'
        f'<stop offset="0.5" stop-color="{BLUE}"/>'
        f'<stop offset="1" stop-color="{RED}"/>'
        '</linearGradient>'
    )
    return svg(title, 596, scene, sky_defs + defs)


def write_banner(now=None):
    now = now or dt.datetime.now(VIETNAM)
    phase = sky(now.hour)
    weather = season(now.date(), os.getenv("PROFILE_BIRTHDAY", ""))
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "banner.svg").write_text(banner(phase, weather) + "\n", encoding="utf-8", newline="\n")
    print(f"Avengers Banner / {phase} / {weather}")


if __name__ == "__main__":
    if (THEME.parent / "ACTIVE").read_text(encoding="utf-8").strip() == "avengers":
        write_banner()

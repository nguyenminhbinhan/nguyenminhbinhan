"""Avenger File dossier, Arc Reactor streak bar, 6 Infinity Stack powers, AI Avengers Squad, and Stark Mission Board."""
from avengers_art import board_bg, dossier_bg, squad_art
from avengers_kit import (BG, BLUE, CYAN, GOLD, MONO, MUTED, PANEL, PANEL2, RED, RED_BRIGHT,
                          SANS, SILVER, WEB, box, chapter, circle, gradient, group, motion,
                          number, path, picture, pulse, spider_emblem, svg, text)

DISPLAY_NAME = "Bình An"
ROLE_LINE = "Fullstack  •  Mobile  •  IoT"

RANKS = [
    (0, "Recruit", "I"),
    (100, "Friendly Neighbor", "II"),
    (500, "Web-Slinger", "III"),
    (1500, "Iron Spider", "IV"),
    (3000, "Avenger", "V"),
    (5000, "Prime Avenger", "VI"),
    (10000, "Earth's Mightiest", "Ω"),
]


def rank(total):
    idx = max(i for i, entry in enumerate(RANKS) if total >= entry[0])
    return RANKS[idx], RANKS[idx + 1] if idx + 1 < len(RANKS) else None


def shield_stamp(name, numeral):
    """Animated S.H.I.E.L.D. / Spider holographic rank seal."""
    outer_spin = group(
        motion("0;360", 28, 0, "rotate") +
        circle(0, 0, 96, "none", BLUE, 2.2, 'stroke-dasharray="24 8 10 8 42 10" opacity="0.85"')
    )
    inner_spin = group(
        motion("360;0", 20, 0, "rotate") +
        circle(0, 0, 84, "none", RED_BRIGHT, 1.8, 'stroke-dasharray="14 6 6 6" opacity="0.9"')
    )
    core = (
        circle(0, 0, 78, "#091122", RED, 3.2, 'fill-opacity="0.88"') +
        spider_emblem(0, -14, 1.05, RED_BRIGHT) +
        text(0, 35, f"TIER {numeral}", 17, CYAN, MONO, "middle", 800, 2) +
        text(0, 55, name.upper(), 11.2, SILVER, SANS, "middle", 800, 0.8)
    )
    return group(outer_spin + inner_spin + core, "translate(1015 182)")


def dossier(d):
    (start, name, numeral), upcoming = rank(d.total_all)
    target = upcoming[0] if upcoming else d.total_all
    level = (d.total_all - start) / (target - start) if upcoming else 1
    left = f"Còn {number(target - d.total_all)} để lên {upcoming[1]}" if upcoming else "Đã đạt cấp tối đa"
    title = f"{DISPLAY_NAME} · {name} · {number(d.total_all)} đóng góp · {left}"

    handle = "/  @" + d.login
    scanline = group(
        motion("0 18;0 340;0 18", 8, 0, "translate") +
        box(325, 0, 555, 2.2, CYAN, 'opacity="0.32"')
    )

    bg_body, bg_defs = dossier_bg()
    body = (
        bg_body +
        # Dark Stark holographic glass panel behind dossier text for crystal-clear readability
        box(316, 30, 574, 303, "#070c18", 'rx="14" fill-opacity="0.86" stroke="#168bff" stroke-opacity="0.45" stroke-width="1.6"') +
        # Corner crimson tactical brackets
        path("M316 56 V30 H344 M862 30 H890 V56 M316 307 V333 H344 M862 333 H890 V307", "none", RED_BRIGHT, 3) +
        scanline +
        text(344, 96, "AVENGER FILE", 48, SILVER, SANS, weight=900, space=3) +
        box(344, 109, 210, 3.5, RED, 'rx="1.5"') +
        box(560, 109, 298, 2, BLUE, 'rx="1" opacity="0.7"') +
        text(344, 158, DISPLAY_NAME, 38, SILVER, SANS, weight=800) +
        text(516, 156, handle, 23, CYAN, MONO, weight=700) +
        text(344, 202, ROLE_LINE, 24, "#c8d9f0", SANS, weight=600, space=1.1) +
        # Animated energy progress bar
        box(344, 228, 514, 12, "#15233d", 'rx="6"') +
        box(344, 228, max(16, round(514 * level, 2)), 12, "url(#starkBar)", 'rx="6"') +
        text(344, 274, number(d.total_all) + " đóng góp", 21, SILVER, SANS, weight=700) +
        text(858, 274, left, 18.5, GOLD, SANS, "end", weight=700) +
        text(344, 308, "S.H.I.E.L.D. CLEARANCE · ĐẠI HỌC KIẾN TRÚC ĐÀ NẴNG", 13.5, MUTED, MONO, weight=600, space=1.3) +
        shield_stamp(name, numeral) +
        box(0, 0, 1200, 363, "none", 'stroke="#168bff" stroke-opacity="0.28" stroke-width="2"')
    )
    defs = bg_defs + gradient("starkBar", RED, "#ff6b35", BLUE, horizontal=True)
    return svg(title, 363, body, defs)


def reactor_level(longest):
    return sum(longest >= n for n in (7, 30, 100))


def arc_reactor(level):
    """Animated spinning Iron Man Arc Reactor / Spider-Sense Core."""
    palette = [
        ("#38c6ff", "#168bff", "#9be7ff"),   # Mk I Arc Core
        ("#ff4d57", "#168bff", "#ff9da3"),   # Mk II Spider-Sense
        ("#ff4d57", "#f5c542", "#ffe28a"),   # Mk III Iron Spider
        ("#c77dff", "#38c6ff", "#e8c7ff"),   # Mk IV Infinity Reactor
    ][level]
    c_main, c_ring, c_core = palette
    ring1 = group(
        motion("0;360", 14, 0, "rotate") +
        circle(0, 0, 42, "none", c_ring, 3.2, 'stroke-dasharray="18 7 8 7"')
    )
    ring2 = group(
        motion("360;0", 9, 0, "rotate") +
        circle(0, 0, 31, "none", c_main, 2.4, 'stroke-dasharray="9 6"')
    )
    glow = group(pulse("0.55;1;0.55", 2.4) + circle(0, 0, 20, c_main, extra='opacity="0.32"'))
    tri = path("M0 -13 L12 8 L-12 8 Z", c_core, "#ffffff", 1.2)
    return group(circle(0, 0, 45, "#070c18", c_ring, 1.5, 'stroke-opacity="0.45"') + ring1 + ring2 + glow + tri, "translate(81 66)")


def record(d, compact=False):
    level = reactor_level(d.longest)
    name = ("Arc Reactor Mk I", "Spider-Sense Mk II", "Iron Spider Mk III", "Infinity Core Mk IV")[level]
    w, h = (650, 245) if compact else (1200, 130)
    body = (
        box(0, 0, w, h, PANEL) +
        box(0, 0, w, 2.5, "url(#recRail)") +
        arc_reactor(level) +
        text(142, 57, name, 26, SILVER, SANS, weight=800) +
        text(142, 92, f"Kỷ lục {d.longest} ngày", 20, CYAN, MONO, weight=700)
    )
    stats = [
        (f"{d.streak} ngày", "Chuỗi hiện tại", RED_BRIGHT),
        (f"{d.active30} / 30", "Ngày hoạt động", CYAN),
        (number(d.total_year), "Đóng góp năm qua", GOLD),
    ]
    for i, (value, label, col) in enumerate(stats):
        x = ([353, 45, 353] if compact else [430, 685, 945])[i]
        y = 115 if compact and i > 0 else 0
        body += (
            path(f"M{x} {24+y}v82", "none", "#1c2d4d", 2) +
            text(x + 28, 60 + y, value, 32, col, SANS, weight=800) +
            text(x + 28, 93 + y, label, 18.5, MUTED, SANS, weight=600)
        )
    defs = gradient("recRail", RED, BLUE, RED, horizontal=True)
    return svg(f"{name} · kỷ lục {d.longest} ngày", h, body, defs, width=w)


POWERS = [
    ("POWER", "JS · TypeScript", "#ff4d57",
     "M-4 -24 L16 -4 L3 -4 L12 24 L-18 2 L-4 2 Z"),
    ("SPACE", "Vue 3 · React", "#38a8ff",
     "M0 -24 L21 -12 V12 L0 24 L-21 12 V-12 Z M0 -11 L10 -5 V5 L0 11 L-10 5 V-5 Z"),
    ("MIND", "NestJS · Laravel", "#ffd43b",
     "M0 -24 L7 -7 L24 0 L7 7 L0 24 L-7 7 L-24 0 L-7 -7 Z"),
    ("TIME", "Kotlin · Android", "#3ddc97",
     "M-17 -20 H17 L5 0 L17 20 H-17 L-5 0 Z"),
    ("REALITY", "MySQL · Redis", "#ff922b",
     "M-20 -13 H20 V-5 H-20 Z M-20 -2 H20 V6 H-20 Z M-20 9 H20 V17 H-20 Z"),
    ("SOUL", "Docker · Figma", "#c77dff",
     "M0 -24 C15 -14 22 0 0 24 C-22 0 -15 -14 0 -24 Z M0 -9 A9 9 0 1 0 0 9 A9 9 0 1 0 0 -9 Z"),
]


def powers(compact=False):
    w, h = (642, 514) if compact else (1200, 298)
    body = box(0, 0, w, h, BG) + chapter("INFINITY STACK", 29, 50, "Năng lực & Công nghệ", w - 27)
    for i, (stone, tech, color, glyph) in enumerate(POWERS):
        spin = group(
            motion("0;360" if i % 2 == 0 else "360;0", 18 + i * 2, i * 1.5, "rotate") +
            circle(0, 0, 49, "none", color, 2.2, 'stroke-dasharray="32 9 12 9"')
        )
        aura = group(pulse("0.10;0.24;0.10", 3.2 + i * 0.4, i * 0.6) + circle(0, 0, 44, color))
        medal = (
            aura + spin +
            circle(0, 0, 41, "#0b1220", color, 1.2, 'stroke-opacity="0.65"') +
            path(glyph, color, extra='fill-rule="evenodd"') +
            text(0, 86, stone, 22, color, SANS, "middle", 800, 2) +
            text(0, 114, tech, 17, SILVER, MONO, "middle", 600)
        )
        x, y = (111 + 210 * (i % 3), 148 + 216 * (i // 3)) if compact else (110 + 196 * i, 144)
        body += group(medal, f"translate({x} {y})")
    return svg(f"Infinity Stack · Công nghệ của {DISPLAY_NAME}", h, body, width=w)


def allies():
    body = box(0, 0, 1200, 412, BG) + chapter("AVENGERS SQUAD", 29, 50, "Biệt đội AI & Công cụ")
    defs = ""
    squad = [
        ("ally_iron", "Gemini", "STARK CORE", "#ff5c63"),
        ("ally_mystic", "ChatGPT", "MYSTIC ARTS", "#3ddc97"),
        ("ally_vibranium", "Claude", "VIBRANIUM LAB", "#c77dff"),
        ("ally_spidey", "Antigravity", "SPIDER-VERSE", "#38a8ff"),
    ]
    for i, (art_name, name, role, color) in enumerate(squad):
        frame = "M0 16 L18 0 H270 V244 L252 262 H0 Z"
        defs += f'<clipPath id="sq{i}">{path(frame, "#fff")}</clipPath>'
        sheen = group(
            motion("-120 0;360 0", 5.5 + i * 0.7, i * 1.1, "translate") +
            path("M0 0 L48 0 L12 262 L-36 262 Z", "#ffffff", extra='opacity="0.09"')
        )
        portrait = (
            group(squad_art(art_name) + sheen, extra=f'clip-path="url(#sq{i})"') +
            path(frame, "none", color, 2.2) +
            path("M0 32 V16 L18 0 H36 M234 262 H252 L270 244 V226", "none", "#ffffff", 2, 'opacity="0.7"') +
            text(135, 298, name, 28, SILVER, SANS, "middle", 800, 1.2) +
            text(135, 321, role, 13, color, MONO, "middle", 700, 2) +
            box(68, 330, 134, 2.5, color, 'rx="1.2" opacity="0.8"')
        )
        body += group(portrait, f"translate({30 + i * 290} 76)")
    return svg("Avengers Squad · Gemini, ChatGPT, Claude, Antigravity", 412, body, defs)


def grade(project):
    if project["pinned"]:
        return "S"
    if project["stars"]:
        return "A"
    if project["commits"] >= 40:
        return "B"
    return "C" if project["commits"] >= 5 else "D"


def mission_card(repo, width):
    letter = grade(repo)
    color = {"S": RED_BRIGHT, "A": GOLD, "B": BLUE, "C": "#3ddc97", "D": "#c77dff"}[letter]
    name = repo["name"]
    if len(name) > 25:
        name = name[:23] + "…"
    frame = f"M0 14 L14 0 H{width} V114 L{width-14} 128 H0 Z"
    card = (
        path(frame, "url(#hudCard)", color, 1.8, 'stroke-opacity="0.72"') +
        path(f"M0 30 V14 L14 0 H34 M{width-34} 128 H{width-14} L{width} 114 V96", "none", color, 3) +
        # Pulsing active LED dot
        group(pulse("0.35;1;0.35", 2.2) + circle(width - 24, 22, 4.5, color))
    )
    seal = (
        group(motion("0;360", 22, 0, "rotate") + circle(0, 0, 36, "none", color, 2, 'stroke-dasharray="14 6"')) +
        circle(0, 0, 29, "#070c18", color, 2.4) +
        text(0, 15, letter, 40, color, SANS, "middle", 900)
    )
    card += group(seal, "translate(68 64)")
    fit = f'textLength="{width - 156}" lengthAdjust="spacingAndGlyphs"' if len(name) * 20 > width - 156 else ""
    card += text(126, 56, name, 30, SILVER, SANS, weight=800, extra=fit)
    detail = f"{repo['language']}   ·   {number(repo['commits'])} commits   ·   ★ {repo['stars']}"
    fit2 = f'textLength="{width - 156}" lengthAdjust="spacingAndGlyphs"' if len(detail) * 11 > width - 156 else ""
    card += text(126, 92, detail, 19.5, CYAN, MONO, weight=600, extra=fit2)
    return card


HUD_CARD_GRAD = gradient("hudCard", "#0e172a", "#09101f")


def board(repo):
    body = (
        board_bg() +
        chapter("AVENGERS MISSION BOARD", 29, 54, "Dự án nổi bật") +
        group(mission_card(repo, 820), "translate(190 162)") +
        text(600, 346, "BẢNG NHIỆM VỤ  /  CHỌN MỘT DỰ ÁN ĐỂ XEM MÃ NGUỒN", 18.5, MUTED, MONO, "middle", 700, 1.5)
    )
    return svg("Avengers Mission Board · " + repo["name"], 398, body, HUD_CARD_GRAD)


def assignment(repo):
    body = box(0, 0, 580, 148, BG) + group(mission_card(repo, 560), "translate(10 10)")
    return svg(repo["name"], 148, body, HUD_CARD_GRAD, 580)

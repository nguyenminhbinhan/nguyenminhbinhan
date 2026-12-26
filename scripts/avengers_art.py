"""Pure-SVG cinematic Spider-Man x Avengers vector illustrations with native SMIL animations."""
from avengers_kit import (BG, BLUE, CYAN, GOLD, MONO, PANEL, RED, RED_BRIGHT, SILVER, WEB,
                          box, circle, group, motion, path, pulse, text)


def skyline_scene(phase):
    """Four cinematic Manhattan + Avengers Tower skies (dawn, day, sunset, night) in crisp vector."""
    palettes = {
        "dawn":   ("#091124", "#1b3360", "#c85d46", "#ffbe73", "#0b1428", "#070c18", "#ffbe73", 0.34, True),
        "day":    ("#0a234e", "#1d5ca8", "#4e9ae8", "#a8d6ff", "#102342", "#091529", "#fff4c9", 0.30, False),
        "sunset": ("#120721", "#4b1236", "#c62332", "#ff7d3b", "#130b20", "#080b16", "#ff683b", 0.42, True),
        "night":  ("#03060e", "#080d18", "#0e1a33", "#18284d", "#091122", "#050912", "#dce5f0", 0.28, False),
    }
    s0, s1, s2, s3, far_c, near_c, orb_c, orb_op, is_warm = palettes[phase]

    defs = (
        f'<linearGradient id="nycSky" x2="0" y2="1">'
        f'<stop offset="0" stop-color="{s0}"/><stop offset="0.45" stop-color="{s1}"/>'
        f'<stop offset="0.80" stop-color="{s2}"/><stop offset="1" stop-color="{s3}"/>'
        f'</linearGradient>'
        f'<radialGradient id="orbGlow" cx="50%" cy="50%" r="50%">'
        f'<stop offset="0" stop-color="{orb_c}" stop-opacity="{orb_op}"/>'
        f'<stop offset="1" stop-color="{orb_c}" stop-opacity="0"/>'
        f'</radialGradient>'
        f'<radialGradient id="redMist" cx="80%" cy="35%" r="48%">'
        f'<stop offset="0" stop-color="{RED}" stop-opacity="0.22"/>'
        f'<stop offset="1" stop-color="{BG}" stop-opacity="0"/>'
        f'</radialGradient>'
        f'<radialGradient id="blueMist" cx="22%" cy="55%" r="48%">'
        f'<stop offset="0" stop-color="{BLUE}" stop-opacity="0.24"/>'
        f'<stop offset="1" stop-color="{BG}" stop-opacity="0"/>'
        f'</radialGradient>'
        f'<linearGradient id="sweepB" x2="1" y2="0">'
        f'<stop offset="0" stop-color="{CYAN}" stop-opacity="0"/>'
        f'<stop offset="0.5" stop-color="{CYAN}" stop-opacity="0.22"/>'
        f'<stop offset="1" stop-color="{CYAN}" stop-opacity="0"/>'
        f'</linearGradient>'
        f'<clipPath id="towerClip">'
        f'<rect x="64" y="340" width="58" height="260"/>'
        f'<polygon points="274,390 288,236 318,236 332,390 332,600 274,600"/>'
        f'<rect x="520" y="305" width="54" height="295"/>'
        f'<path d="M770 596 V220 L808 168 L848 168 L848 242 L878 242 L878 264 L848 264 V596 Z"/>'
        f'<rect x="975" y="315" width="60" height="285"/>'
        f'</clipPath>'
    )

    # Sky + glowing sun/moon + Spider-Verse crimson/blue atmospheric wash
    orb_x, orb_y = (820, 140) if phase == "night" else (610, 265)
    scene = box(0, 0, 1200, 596, "url(#nycSky)")
    scene += circle(orb_x, orb_y, 210, "url(#orbGlow)")
    if phase == "night":
        scene += circle(orb_x, orb_y, 38, "#e9f1ff", extra='opacity="0.88"')
        scene += circle(orb_x - 10, orb_y - 8, 9, "#b9cce8", extra='opacity="0.35"')
        scene += circle(orb_x + 12, orb_y + 10, 6, "#b9cce8", extra='opacity="0.28"')
    elif phase in ("dawn", "sunset"):
        scene += circle(orb_x, orb_y, 56, orb_c, extra='opacity="0.78"')
    scene += box(0, 0, 1200, 596, "url(#blueMist)") + box(0, 0, 1200, 596, "url(#redMist)")

    # Drifting atmospheric clouds
    clouds = ""
    for i, (cx, cy, sc, dur) in enumerate([(120, 150, 1.1, 34), (560, 118, 0.9, 42), (910, 175, 1.2, 38)]):
        cpath = path("M0 0 Q42 -18 86 -6 Q128 -24 176 -6 Q216 -14 248 2 L0 6 Z",
                     "#ffd6b0" if is_warm else "#9ec6ff", extra='opacity="0.11"')
        clouds += group(motion(f"{cx-60} {cy};{cx+70} {cy-6};{cx-60} {cy}", dur, i * 7) + group(cpath, f"scale({sc})"))
    scene += clouds

    # Far Manhattan silhouette + Brooklyn Bridge hint + Avengers Tower
    bridge = (
        path("M0 448 Q95 390 190 448 M190 448 Q245 415 290 448", "none", far_c, 3.5) +
        box(76, 388, 22, 210, far_c) + box(178, 396, 20, 202, far_c) +
        path("M87 388 L40 445 M87 388 L138 445 M188 396 L142 448 M188 396 L236 448", "none", far_c, 1.4, 'opacity="0.85"')
    )
    far_towers = (
        bridge +
        box(0, 415, 72, 185, far_c) +
        box(64, 340, 58, 260, far_c) +
        box(126, 382, 66, 218, far_c) +
        box(205, 360, 60, 240, far_c) +
        # One World Trade Center
        path("M274 390 L288 236 L318 236 L332 390 L332 600 L274 600 Z", far_c) +
        box(301, 182, 3.5, 56, far_c) +
        box(344, 368, 70, 232, far_c) +
        box(420, 398, 86, 202, far_c) +
        # Empire State Building
        box(520, 305, 54, 295, far_c) +
        box(529, 272, 36, 36, far_c) +
        box(538, 248, 18, 26, far_c) +
        box(545, 204, 3.5, 46, far_c) +
        box(584, 376, 74, 224, far_c) +
        box(664, 342, 62, 258, far_c) +
        # Iconic Avengers Tower (Stark Tower) with landing pad & glowing "A"
        path("M770 596 V220 L808 168 L848 168 L848 242 L878 242 L878 264 L848 264 V596 Z", "#111e38", BLUE, 1.3, 'stroke-opacity="0.55"') +
        box(806, 134, 4, 36, BLUE, 'opacity="0.75"') +
        # Glowing Avengers 'A' insignia on Stark Tower
        group(
            pulse("0.55;1;0.55", 3.2) +
            circle(814, 212, 16, BLUE, extra='opacity="0.22"') +
            path("M806 223 L814 200 L822 223 M808 216 H824", "none", CYAN, 2.6, 'stroke-linecap="round" stroke-linejoin="round"')
        ) +
        box(888, 364, 78, 236, far_c) +
        # Chrysler crown
        box(975, 315, 60, 285, far_c) +
        path("M982 315 L1005 268 L1028 315 Z", far_c) +
        box(1003, 238, 3.5, 32, far_c) +
        box(1045, 378, 72, 222, far_c) +
        box(1122, 346, 78, 254, far_c)
    )
    scene += far_towers

    # Moving glass reflection beam clipped strictly to skyscrapers
    sweep = group(
        motion("-240 0;1320 0", 12, 0) +
        path("M0 160 L150 160 L60 600 L-90 600 Z", "url(#sweepB)"),
        extra='clip-path="url(#towerClip)"'
    )
    scene += sweep

    # Pulsing red aviation beacons + crisp lit skyscraper windows
    beacons = (
        group(pulse("0.2;1;0.2", 3.2, 0) + circle(303, 182, 3, RED_BRIGHT)) +
        group(pulse("0.2;1;0.2", 3.2, 1.1) + circle(547, 204, 3, RED_BRIGHT)) +
        group(pulse("0.2;1;0.2", 3.2, 2.0) + circle(808, 134, 3.2, CYAN)) +
        group(pulse("0.2;1;0.2", 3.2, 2.7) + circle(1005, 238, 2.6, RED_BRIGHT))
    )
    scene += beacons

    win_b = "".join(
        box(x, y, w, 2.5, CYAN, 'opacity="0.38"')
        for x, y, w in [(80, 374, 14), (84, 398, 10), (294, 290, 16), (298, 316, 12), (534, 338, 16),
                        (538, 362, 12), (788, 295, 24), (792, 324, 18), (788, 356, 26), (992, 348, 14), (1142, 382, 16)]
    )
    win_g = "".join(
        box(x, y, w, 2.5, GOLD, 'opacity="0.36"')
        for x, y, w in [(144, 408, 12), (304, 346, 10), (366, 398, 14), (542, 392, 12),
                        (682, 376, 12), (912, 394, 14), (998, 382, 10), (1064, 410, 14)]
    )
    scene += win_b + win_g

    # Near foreground dark rooftop silhouettes
    near = (
        box(0, 462, 118, 134, near_c) +
        box(108, 434, 78, 162, near_c) +
        box(212, 468, 96, 128, near_c) +
        box(378, 452, 86, 144, near_c) +
        box(608, 460, 92, 136, near_c) +
        box(912, 444, 96, 152, near_c) +
        box(1082, 430, 118, 166, near_c)
    )
    scene += near
    return scene, defs


def dossier_bg():
    """Stark Industries / S.H.I.E.L.D. blueprint backdrop + iconic Spider-Man mask graphic on left third."""
    grid = ""
    for x in range(0, 1200, 40):
        grid += f'<line x1="{x}" y1="0" x2="{x}" y2="363" stroke="#168bff" stroke-opacity="0.06" stroke-width="1"/>'
    for y in range(0, 363, 40):
        grid += f'<line x1="0" y1="{y}" x2="1200" y2="{y}" stroke="#168bff" stroke-opacity="0.06" stroke-width="1"/>'

    # Stylized Spider-Man Mask + rotating Stark HUD target rings on the left (x=156, y=182)
    hud_ring1 = group(motion("0;360", 26, 0, "rotate") + circle(0, 0, 118, "none", BLUE, 1.8, 'stroke-dasharray="28 10 8 10" opacity="0.55"'))
    hud_ring2 = group(motion("360;0", 18, 0, "rotate") + circle(0, 0, 102, "none", RED_BRIGHT, 1.6, 'stroke-dasharray="16 8" opacity="0.65"'))

    mask = (
        # Mask head silhouette
        path("M0 -84 C54 -84 78 -44 74 12 C70 58 34 92 0 96 C-34 92 -70 58 -74 12 C-78 -44 -54 -84 0 -84 Z",
             "url(#spideyMask)", "#ff6b72", 2) +
        # Crisp web lines radiating from bridge of nose (0, -6)
        '<g stroke="#2a0a0e" stroke-width="1.6" fill="none" opacity="0.68">'
        '<line x1="0" y1="-84" x2="0" y2="96"/>'
        '<line x1="0" y1="-6" x2="-58" y2="-62"/><line x1="0" y1="-6" x2="58" y2="-62"/>'
        '<line x1="0" y1="-6" x2="-74" y2="-8"/><line x1="0" y1="-6" x2="74" y2="-8"/>'
        '<line x1="0" y1="-6" x2="-62" y2="54"/><line x1="0" y1="-6" x2="62" y2="54"/>'
        '<path d="M-36 -56 Q0 -44 36 -56 M-54 -28 Q0 -16 54 -28 M-52 34 Q0 24 52 34 M-36 66 Q0 58 36 66"/>'
        '</g>' +
        # Iconic bold expressive Spider-Man lenses (black frame + luminous white inner lens)
        path("M-12 -14 C-26 -38 -60 -36 -64 -10 C-66 12 -42 26 -14 14 C-8 10 -8 -4 -12 -14 Z", "#090d16", "#05070c", 2) +
        path("M-18 -10 C-29 -28 -52 -26 -55 -8 C-56 6 -38 17 -19 8 Z", "#f4f8ff") +
        path("M12 -14 C26 -38 60 -36 64 -10 C66 12 42 26 14 14 C8 10 8 -4 12 -14 Z", "#090d16", "#05070c", 2) +
        path("M18 -10 C29 -28 52 -26 55 -8 C56 6 38 17 19 8 Z", "#f4f8ff") +
        # Subtle pulsing white eye gleam
        group(pulse("0.35;0.9;0.35", 3.4) +
              path("M-46 -12 L-30 -16 L-36 -4 Z", CYAN, extra='opacity="0.45"') +
              path("M46 -12 L30 -16 L36 -4 Z", CYAN, extra='opacity="0.45"'))
    )

    defs = (
        '<radialGradient id="spideyMask" cx="42%" cy="35%" r="65%">'
        '<stop offset="0" stop-color="#f23036"/><stop offset="0.65" stop-color="#b8161c"/><stop offset="1" stop-color="#5c0b10"/>'
        '</radialGradient>'
        '<radialGradient id="leftGlow" cx="13%" cy="50%" r="28%">'
        '<stop offset="0" stop-color="#e62429" stop-opacity="0.28"/><stop offset="1" stop-color="#080d18" stop-opacity="0"/>'
        '</radialGradient>'
        '<radialGradient id="rightGlow" cx="86%" cy="50%" r="28%">'
        '<stop offset="0" stop-color="#168bff" stop-opacity="0.22"/><stop offset="1" stop-color="#080d18" stop-opacity="0"/>'
        '</radialGradient>'
    )
    body = (
        box(0, 0, 1200, 363, BG) +
        box(0, 0, 1200, 363, "url(#leftGlow)") +
        box(0, 0, 1200, 363, "url(#rightGlow)") +
        grid +
        group(hud_ring1 + hud_ring2 + mask, "translate(156 182)")
    )
    return body, defs


def squad_art(key):
    """Four custom animated Marvel-inspired tech hero emblems (270x262)."""
    if key == "ally_iron":
        # Iron Tech Crimson-Gold Helmet + Spinning Arc Reactor Halo
        ring = group(motion("0;360", 14, 0, "rotate") + circle(0, 0, 88, "none", CYAN, 2.4, 'stroke-dasharray="22 8 6 8" opacity="0.72"'))
        helm = (
            circle(0, 0, 96, "#e62429", extra='opacity="0.14"') + ring +
            path("M0 -72 L48 -54 L56 10 L36 62 L0 74 L-36 62 L-56 10 L-48 -54 Z", "#b5181e", "#ff6b72", 2) +
            # Gold faceplate
            path("M-32 -46 L-18 -54 L-12 -32 H12 L18 -54 L32 -46 L38 6 L22 50 L0 58 L-22 50 L-38 6 Z", "#f5c542", "#ffe68a", 1.5) +
            path("M-26 30 H26 L18 46 H-18 Z", "#b5181e") +
            # Glowing cyan eye slits
            group(pulse("0.65;1;0.65", 2.4) +
                  path("M-30 -6 L-8 -2 L-12 6 L-28 4 Z", "#b5f3ff") +
                  path("M30 -6 L8 -2 L12 6 L28 4 Z", "#b5f3ff"))
        )
        return box(0, 0, 270, 262, "#0c1122") + group(helm, "translate(135 131)")

    if key == "ally_mystic":
        # Doctor Strange Emerald-Gold Eldritch Mandala (counter-rotating sacred geometry!)
        outer = group(
            motion("0;360", 20, 0, "rotate") +
            circle(0, 0, 86, "none", "#3ddc97", 2.4, 'stroke-dasharray="16 6"') +
            path("M-58 -58 H58 V58 H-58 Z", "none", "#3ddc97", 2, 'opacity="0.82"')
        )
        mid = group(
            motion("360;0", 15, 0, "rotate") +
            path("M-58 -58 H58 V58 H-58 Z", "none", GOLD, 2, 'transform="rotate(45)" opacity="0.88"') +
            circle(0, 0, 56, "none", CYAN, 2, 'stroke-dasharray="10 5"')
        )
        core = (
            group(pulse("0.55;1;0.55", 2.6) + circle(0, 0, 32, "#3ddc97", extra='opacity="0.28"')) +
            path("M0 -28 L24 16 L-24 16 Z M0 28 L24 -16 L-24 -16 Z", "none", "#7effc6", 2.2) +
            circle(0, 0, 8, "#ffffff")
        )
        return box(0, 0, 270, 262, "#07181d") + group(outer + mid + core, "translate(135 131)")

    if key == "ally_vibranium":
        # Black Panther Vibranium Mask + pulsing neon-violet kinetic energy veins
        halo = group(pulse("0.2;0.55;0.2", 3.0) + circle(0, 0, 92, "#c77dff"))
        ring = group(motion("0;360", 24, 0, "rotate") + circle(0, 0, 86, "none", "#c77dff", 2, 'stroke-dasharray="30 12" opacity="0.7"'))
        mask = (
            halo + ring +
            path("M-48 -68 L-24 -44 H24 L48 -68 L54 -14 L42 46 L0 74 L-42 46 L-54 -14 Z", "#111022", "#c77dff", 2.2) +
            # Kinetic vibranium lines
            group(pulse("0.45;1;0.45", 2.8) +
                  path("M0 -42 V48 M-36 -22 L-12 -8 L-28 24 M36 -22 L12 -8 L28 24 M-22 46 L0 32 L22 46",
                       "none", "#c77dff", 2, 'stroke-linecap="round"')) +
            # Sharp silver eye slits
            path("M-34 -8 L-10 -2 L-16 7 L-34 2 Z", "#e5ecf5") +
            path("M34 -8 L10 -2 L16 7 L34 2 Z", "#e5ecf5")
        )
        return box(0, 0, 270, 262, "#0e0a1e") + group(mask, "translate(135 134)")

    # ally_spidey: Miles Morales / Spider-Verse Dark Crimson Mask + Bio-Venom Electric Lightning
    sparks = group(
        pulse("0.35;1;0.35", 1.8) +
        path("M-86 -40 L-62 -22 L-72 -10 L-48 8 M86 -30 L64 -14 L74 0 L50 18 M-74 52 L-48 38 L-56 54 L-32 46 M74 48 L48 36 L58 52 L32 44",
             "none", CYAN, 2.2, 'stroke-linecap="round" stroke-linejoin="round"')
    )
    ring = group(motion("360;0", 16, 0, "rotate") + circle(0, 0, 88, "none", BLUE, 2, 'stroke-dasharray="20 8 8 8" opacity="0.72"'))
    mask = (
        circle(0, 0, 92, BLUE, extra='opacity="0.14"') + ring + sparks +
        path("M0 -68 C44 -68 62 -36 58 10 C54 46 28 74 0 78 C-28 74 -54 46 -58 10 C-62 -36 -44 -68 0 -68 Z",
             "#0b101f", RED_BRIGHT, 2.4) +
        path("M0 -68 V78 M-44 -48 L44 42 M44 -48 L-44 42 M-58 -6 H58", "none", RED, 1.3, 'opacity="0.58"') +
        path("M-10 -10 C-22 -30 -48 -28 -50 -6 C-52 10 -32 22 -12 10 Z", RED_BRIGHT) +
        path("M-14 -7 C-23 -22 -42 -20 -44 -5 C-45 6 -30 14 -16 6 Z", "#ffffff") +
        path("M10 -10 C22 -30 48 -28 50 -6 C52 10 32 22 12 10 Z", RED_BRIGHT) +
        path("M14 -7 C23 -22 42 -20 44 -5 C45 6 30 14 16 6 Z", "#ffffff")
    )
    return box(0, 0, 270, 262, "#070c18") + group(mask, "translate(135 131)")


def board_bg():
    """Avengers Command Center dark tactical HUD backdrop with slowly sweeping radar rings."""
    grid = ""
    for x in range(0, 1200, 48):
        grid += f'<line x1="{x}" y1="0" x2="{x}" y2="398" stroke="#168bff" stroke-opacity="0.07" stroke-width="1"/>'
    for y in range(0, 398, 48):
        grid += f'<line x1="0" y1="{y}" x2="1200" y2="{y}" stroke="#168bff" stroke-opacity="0.07" stroke-width="1"/>'
    radar = group(
        group(motion("0;360", 30, 0, "rotate") +
        circle(0, 0, 160, "none", BLUE, 1.5, 'stroke-dasharray="40 16" opacity="0.24"') +
        circle(0, 0, 110, "none", RED_BRIGHT, 1.4, 'stroke-dasharray="22 14" opacity="0.22"') +
        path("M0 0 L155 -35 A160 160 0 0 1 155 35 Z", BLUE, extra='opacity="0.08"')),
        "translate(600 226)"
    )
    return box(0, 0, 1200, 398, BG) + grid + radar


def nyc_sky_bg():
    """Atmospheric midnight Manhattan sky backdrop for the 52-week contribution skyline."""
    defs = (
        '<linearGradient id="manSky" x2="0" y2="1">'
        '<stop offset="0" stop-color="#03060f"/><stop offset="0.58" stop-color="#080f21"/><stop offset="1" stop-color="#111d38"/>'
        '</linearGradient>'
        '<radialGradient id="moonHalo" cx="50%" cy="50%" r="50%">'
        '<stop offset="0" stop-color="#9cc9ff" stop-opacity="0.30"/><stop offset="1" stop-color="#080d18" stop-opacity="0"/>'
        '</radialGradient>'
    )
    # Distant Avengers Tower silhouette on right horizon
    distant_tower = (
        path("M980 395 V178 L1012 132 L1044 132 L1044 196 L1068 196 L1068 214 L1044 214 V395 Z",
             "#0c162b", BLUE, 1.1, 'stroke-opacity="0.4"') +
        group(pulse("0.5;1;0.5", 3.4) +
              path("M1006 176 L1012 158 L1018 176 M1008 170 H1020", "none", CYAN, 2.2))
    )
    body = (
        box(0, 0, 1200, 395, "url(#manSky)") +
        circle(1095, 92, 140, "url(#moonHalo)") +
        circle(1095, 92, 34, "#e6f0ff", extra='opacity="0.88"') +
        circle(1086, 86, 8, "#b7cae8", extra='opacity="0.35"') +
        distant_tower
    )
    return body, defs

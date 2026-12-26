"""Map 52 GitHub contribution weeks to Manhattan skyscrapers at night, with Spider-Man swinging across the rooftops."""
from datetime import date
from math import sin

from avengers_art import nyc_sky_bg
from avengers_kit import (BG, BLUE, CYAN, GOLD, MONO, MUTED, PANEL, RED, RED_BRIGHT, SANS,
                          SILVER, box, chapter, circle, group, motion, number, path, picture,
                          pulse, spiderman_swing_sprite, svg, text)

LIGHTS = {
    "NONE": "#1b2740",
    "FIRST_QUARTILE": "#1358a8",
    "SECOND_QUARTILE": "#168bff",
    "THIRD_QUARTILE": "#ff9e3d",
    "FOURTH_QUARTILE": "#ff3b47",
}


def skyscraper(x, y, w, week, index):
    wall = ("#0d1527", "#111c33", "#14213b", "#0e182c")[index % 4]
    body = box(x, y, w + 0.5, 531 - y, wall)
    body += box(x, y, 2, 531 - y, "#060b16")
    # Manhattan rooftop crown / spire on every 5th building
    body += box(x - 1, y, w + 2, 4, "#24375a")
    if index % 5 == 2:
        body += box(x + w // 2 - 1, y - 16, 2, 16, "#3a5482")
        body += group(pulse("0.25;1;0.25", 3.6, index * 0.4) + circle(x + w // 2, y - 17, 2.2, RED_BRIGHT))
    for day in week["contributionDays"]:
        weekday = (date.fromisoformat(day["date"]).weekday() + 1) % 7
        py = y + 16 + weekday * 13
        light = LIGHTS[day["contributionLevel"]]
        body += (
            f'<g data-date="{day["date"]}"><title>{day["date"]} · {day["contributionCount"]}</title>'
            + box(x + 4, py, w - 8, 9, light, 'rx="1"')
            + box(x + w // 2 - 0.8, py, 1.5, 9, wall, 'opacity="0.55"')
            + '</g>'
        )
    return body


def spidey_rooftop_swing(roofs, step, aura):
    """Parabolic web-swinging path across the Manhattan contribution skyline."""
    points = []
    for i, (a, b) in enumerate(zip(roofs, roofs[1:])):
        for frame in range(10):
            t = frame / 10
            x = 24 + (i - 1 + t) * step * 4
            y = a + (b - a) * t - 4 * (46 + abs(b - a) * 0.25) * t * (1 - t) - 24
            points.append(f"{x:.1f} {y:.1f}")
    points.append(f"{24 + (len(roofs) - 2) * step * 4:.1f} {roofs[-1] - 24}")
    glow = group(pulse(".2;.75;.2", 1.8) + circle(0, 0, 46, "url(#bioAura)")) if aura else ""
    pendulum = motion("22 0 -220;-20 0 -220;22 0 -220", 3.2, 0, "rotate")
    return group(motion(";".join(points), 17, 4) + glow + group(pendulum + spiderman_swing_sprite(0.95)))


def manhattan(d):
    weeks = d.weeks
    title = f"Manhattan về đêm · {number(d.total_year)} đóng góp trong 12 tháng qua"
    sky_body, sky_defs = nyc_sky_bg()
    scene = (
        box(0, 0, 1200, 627, BG) +
        sky_body +
        chapter("MANHATTAN AFTER DARK", 28, 58, end=710) +
        text(29, 114, f"{number(d.total_year)} đóng góp  ·  12 tháng qua", 23, SILVER, MONO, weight=700)
    )
    # Twinkling stars over Manhattan
    for x, y in ((639, 92), (1030, 36), (355, 134), (753, 146), (119, 166), (965, 182), (840, 62)):
        scene += group(pulse("0.15;1;0.15", 3.8, x / 100) +
                       path(f"M{x} {y-6}l1 5 5 1 -5 1 -1 5 -1 -5 -5 -1 5 -1Z", SILVER))

    step = 1166 // len(weeks)
    offset = (1200 - len(weeks) * step) // 2
    heights = [355 + round(22 * sin(i * 0.48) + 14 * sin(i * 1.27)) for i in range(len(weeks))]
    for i, week in enumerate(weeks):
        scene += skyscraper(offset + step * i, heights[i], step, week, i)

    roofs = [h - 8 for h in heights[::4]]
    scene += spidey_rooftop_swing([roofs[0]] + roofs + [roofs[-1], roofs[-1]], step, d.longest >= 5)
    scene += chapter("MANHATTAN AFTER DARK", 28, 58, end=710)
    scene += text(29, 114, f"{number(d.total_year)} đóng góp  ·  12 tháng qua", 23, SILVER, MONO, weight=700)

    scene += box(0, 487, 1200, 48, "url(#toDark)")
    scene += text(30, 554, "Mỗi tòa nhà một tuần  ·  Mỗi ô cửa sáng là một ngày code", 21, SILVER, SANS, weight=600)
    scene += text(880, 553, "Ít", 19, MUTED, SANS, weight=700)
    for i, color in enumerate(LIGHTS.values()):
        scene += box(916 + i * 33, 534, 24, 21, color, 'rx="3"')
    scene += text(1097, 553, "Nhiều", 19, MUTED, SANS, weight=700)
    scene += text(600, 606, "With great code comes great responsibility.   —   Bình An", 24, GOLD, SANS, "middle", 700,
                  extra='font-style="italic"')

    defs = (
        '<radialGradient id="bioAura"><stop stop-color="#38c6ff"/><stop offset="0.55" stop-color="#e62429" stop-opacity="0.45"/>'
        '<stop offset="1" stop-color="#080d18" stop-opacity="0"/></radialGradient>'
        '<linearGradient id="toDark" x2="0" y2="1"><stop stop-color="#080d18" stop-opacity="0"/>'
        '<stop offset="1" stop-color="#080d18"/></linearGradient>'
    )
    return svg(title, 627, scene, sky_defs + defs)

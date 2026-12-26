"""Generate the Spider-Man x Avengers GitHub profile from live public GitHub profile data."""
import json
import os
import xml.etree.ElementTree as ET
from html import escape
from pathlib import Path
from types import SimpleNamespace
from urllib.parse import quote

import profile_data
from avengers_banner import write_banner
from avengers_cards import (DISPLAY_NAME, ROLE_LINE, allies, assignment, board, dossier,
                            powers, rank, record)
from avengers_kit import OUT, THEME
from avengers_nyc import manhattan


def projects(d):
    owned = {p["name"]: p for p in d.repos if not p["isFork"] and not p["isPrivate"]
             and p["name"].casefold() != d.login.casefold()}
    pins = [p["name"] for p in d.pinned if not p["isPrivate"] and not p["isFork"]]
    result = []
    for name in dict.fromkeys(pins + list(owned)):
        if name not in owned:
            continue
        p = owned[name]
        result.append(dict(name=name, language=(p["primaryLanguage"] or {}).get("name", "README"),
                           commits=p["commits"], stars=p["stargazerCount"], pinned=name in pins))
        if len(result) == 5:
            break
    return result


def profile():
    cache = os.environ.get("AVENGERS_SNAPSHOT")
    if cache and Path(cache).is_file():
        return SimpleNamespace(**json.loads(Path(cache).read_text(encoding="utf-8")))
    data = profile_data.load()
    fields = ("login", "total_all", "total_year", "streak", "longest", "active30", "weeks")
    snapshot = {name: getattr(data, name) for name in fields}
    snapshot["projects"] = projects(data)
    if cache:
        Path(cache).write_text(json.dumps(snapshot, ensure_ascii=False), encoding="utf-8")
    return SimpleNamespace(**snapshot)


def generate(d):
    write_banner()
    markup = []
    url = "https://github.com/" + d.login
    files = set()

    def image(name, body, alt, link="", width=100, compact=None):
        if body is not None:
            ET.fromstring(body)
            (OUT / f"{name}.svg").write_text(body + "\n", encoding="utf-8", newline="\n")
        files.add(name)
        tag = f'<img src="assets/avengers/{name}.svg" alt="{escape(alt)}" width="{width}%" />'
        if compact:
            ET.fromstring(compact)
            (OUT / f"{name}-small.svg").write_text(compact + "\n", encoding="utf-8", newline="\n")
            tag = (f'<picture><source media="(max-width: 640px)" srcset="assets/avengers/{name}-small.svg" />'
                   f'{tag}</picture>')
        return f'<a href="{escape(link)}">{tag}</a>' if link else tag

    def row(*images):
        markup.extend(['<p align="center">', *("  " + tag for tag in images), "</p>", ""])

    row(image("banner", None, f"{DISPLAY_NAME} · Spider-Man × Avengers · New York Skyline"))
    _, title, _ = rank(d.total_all)[0]
    row(image("file", dossier(d), f"{DISPLAY_NAME} · @{d.login} · {title} · {d.total_all} đóng góp · {ROLE_LINE}", url))
    row(image("record", record(d), f"Chuỗi hiện tại {d.streak} ngày, kỷ lục {d.longest} ngày. Hoạt động {d.active30}/30 ngày.",
              compact=record(d, compact=True)))
    row(image("powers", powers(), "Infinity Stack · JS, TypeScript, Vue 3, React, NestJS, Laravel, Kotlin, Android, MySQL, Redis, Docker, Figma",
              compact=powers(compact=True)))
    row(image("allies", allies(), "Avengers Squad · Gemini, ChatGPT, Claude, Antigravity"))

    cards = []
    for i, repo in enumerate(d.projects):
        link = url + "/" + quote(repo["name"], safe="")
        label = f"{repo['name']} · {repo['language']} · {repo['commits']} commits"
        if i == 0:
            row(image("board", board(repo), "Avengers Mission Board · " + label, link))
        else:
            cards.append(image(f"mission-{i}", assignment(repo), label, link, 49))
    for start in range(0, len(cards), 2):
        row(*cards[start:start + 2])

    row(image("nyc", manhattan(d), f"Manhattan về đêm · {d.total_year} đóng góp trong 12 tháng qua.",
              url + "?tab=overview#year-list-container"))
    markup.extend([
        '<p align="center">',
        '  <sub>🕸️ Kỹ sư Công nghệ thông tin · Đại học Kiến trúc Đà Nẵng · Web · Backend · Mobile (Kotlin) · IoT</sub>',
        '</p>',
        '',
    ])
    for item in OUT.glob("mission-*.svg"):
        if item.stem not in files:
            item.unlink()
    if "board" not in files:
        (OUT / "board.svg").unlink(missing_ok=True)
    (THEME / "README.md").write_text("\n".join(markup), encoding="utf-8", newline="\n")
    print(f"Avengers / {title} / {d.total_all} contributions / {len(d.projects)} missions")


if __name__ == "__main__":
    generate(profile())

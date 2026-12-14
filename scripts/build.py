#!/usr/bin/env python3
"""Builds the animated SVG cards for the profile README.

Run from the repo root:  python3 scripts/build.py
With GITHUB_TOKEN set, it also pulls live numbers (contributions, public repos)
into data/stats.json. Without a token it reuses the last saved numbers.
Standard library only, so the weekly workflow needs no installs.
"""
import datetime as dt
import json
import math
import os
import pathlib
import random
import urllib.request
from xml.sax.saxutils import escape

LOGIN = "mithunscodes"
ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "assets"
STATS = ROOT / "data" / "stats.json"

BG = "#000000"
ACCENT = "#e8b04a"  # warm gold, taken from the halo in the profile picture
SILVER = "#c9d1d9"
DIM = "#8b949e"
FAINT = "#30363d"
RED = "#ff4d4d"
BLUE = "#58a6ff"
GREEN = "#3fb950"
FONT = "'JetBrains Mono','SFMono-Regular',Consolas,'Liberation Mono',Menlo,monospace"


# ---------------------------------------------------------------- helpers
def svg(w, h, body, title, frame=True):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
        f'viewBox="0 0 {w} {h}" role="img" aria-label="{escape(title)}">'
        f"<title>{escape(title)}</title>"
        f"<style>text{{font-family:{FONT};white-space:pre}}"
        "@keyframes blink{0%,49%{opacity:1}50%,100%{opacity:0}}.cur{animation:blink 1s steps(1) infinite}"
        "@keyframes pulse{0%,100%{opacity:1}50%{opacity:.25}}.pulse{animation:pulse 1.6s ease-in-out infinite}"
        "@keyframes up{from{opacity:0;transform:translateY(6px)}to{opacity:1;transform:none}}"
        ".up{opacity:0;animation:up .5s ease-out forwards}"
        "</style>"
        f'<rect width="{w}" height="{h}" rx="12" fill="{BG}"/>'
        + (
            f'<rect x=".5" y=".5" width="{w-1}" height="{h-1}" rx="12" fill="none" stroke="{FAINT}"/>'
            f'<rect x="14" y="0" width="40" height="3" rx="1.5" fill="{ACCENT}"/>'
            if frame else ""
        )
        + f"{body}</svg>"
    )


def t(x, y, s, fill=SILVER, size=12, weight=400, extra=""):
    return (
        f'<text x="{x}" y="{y}" fill="{fill}" font-size="{size}" '
        f'font-weight="{weight}" xml:space="preserve" {extra}>{escape(s)}</text>'
    )


def label(s, right=None, w=300):
    out = t(14, 24, s, DIM, 10, 400, 'letter-spacing="1.8"')
    if right:
        out += t(w - 14, 24, right, DIM, 10, 400, 'letter-spacing="1.8" text-anchor="end"')
    return out


def up(delay, inner):
    return f'<g class="up" style="animation-delay:{delay:.2f}s">{inner}</g>'


def write(name, content):
    OUT.mkdir(exist_ok=True)
    (OUT / name).write_text(content, encoding="utf-8")


# ---------------------------------------------------------------- live data
def gh(url, payload=None):
    token = os.environ.get("GITHUB_TOKEN")
    if not token:
        raise RuntimeError("no GITHUB_TOKEN")
    req = urllib.request.Request(
        url,
        data=json.dumps(payload).encode() if payload else None,
        headers={"Authorization": f"Bearer {token}", "User-Agent": "profile-readme-build"},
    )
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def load_stats():
    saved = json.loads(STATS.read_text()) if STATS.exists() else {}
    try:
        q = (
            "query($l:String!){user(login:$l){repositories(privacy:PUBLIC,ownerAffiliations:OWNER){totalCount}"
            "contributionsCollection{contributionCalendar{totalContributions weeks{contributionDays{date contributionCount}}}}}}"
        )
        u = gh("https://api.github.com/graphql", {"query": q, "variables": {"l": LOGIN}})["data"]["user"]
        cal = u["contributionsCollection"]["contributionCalendar"]
        days = [d for w in cal["weeks"] for d in w["contributionDays"]]
        saved = {
            "last30": [d["contributionCount"] for d in days[-30:]],
            "year": cal["totalContributions"],
            "repos": u["repositories"]["totalCount"],
            "updated": dt.date.today().isoformat(),
        }
        STATS.parent.mkdir(exist_ok=True)
        STATS.write_text(json.dumps(saved, indent=2) + "\n")
    except Exception as e:  # keep the last good numbers
        print(f"live stats skipped: {e}")
    return saved


# ---------------------------------------------------------------- hero
def grid_text(ox, oy, cw, ch, grid, pick, fill, weight, size, extra=""):
    """One <text> per row; textLength pins every character to its cell."""
    out = []
    cols = len(grid[0])
    for r in range(len(grid)):
        line = "".join(pick(r, c) or " " for c in range(cols))
        if line.strip():
            out.append(
                f'<text x="{ox:.1f}" y="{oy + r * ch + ch * 0.82:.1f}" textLength="{cols * cw:.1f}" '
                f'lengthAdjust="spacing" fill="{fill}" font-size="{size}" font-weight="{weight}" '
                f'xml:space="preserve" {extra}>{escape(line)}</text>'
            )
    return "".join(out)


def ripples(cx, cy, reach, begins, width=12):
    out = []
    for begin in begins:
        a = f'dur="4.2s" begin="{begin}s" repeatCount="indefinite"'
        out.append(
            f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="0" fill="none" stroke="#fff" stroke-width="{width}">'
            f'<animate attributeName="r" values="0;{reach}" {a}/>'
            f'<animate attributeName="stroke-width" values="{width};{width * 3}" {a}/>'
            f'<animate attributeName="stroke-opacity" values="1;1;0" keyTimes="0;.55;1" {a}/></circle>'
        )
    return "".join(out)


def portrait(ox, oy, box):
    """The profile picture as ASCII: a halo that glows, ripples and a glint."""
    data = json.loads((ROOT / "data" / "portrait.json").read_text())
    ramp, grid = data["ramp"], data["cells"]
    rows, cols = len(grid), len(grid[0])
    cw, ch = box / cols, box / rows
    greys = ["", "#29313b", "#36404b", "#47515d", "#5c6773", "#76818c", "#929ca6", "#b0b9c1", "#d0d7de", "#f0f3f6"]
    rnd = random.Random(5)
    flick = {(r, c) for r in range(rows) for c in range(cols) if grid[r][c][0] and not grid[r][c][1] and rnd.random() < 0.05}
    b = []
    for lvl in range(1, len(ramp)):
        b.append(grid_text(ox, oy, cw, ch, grid,
                           lambda r, c, l=lvl: ramp[l] if grid[r][c] == [l, ""] and (r, c) not in flick else "",
                           greys[lvl], 700 if lvl > 6 else 400, 6.2))
    b.append(grid_text(ox, oy, cw, ch, grid,
                       lambda r, c: ramp[max(grid[r][c][0], 4)] if grid[r][c][1] == "s" else "", "#d99a7c", 400, 6.2))
    # flickering cells cycle through neighbouring ramp characters
    for k in range(3):
        def pick(r, c, k=k):
            if (r, c) not in flick:
                return ""
            l = grid[r][c][0]
            return ramp[max(1, min(len(ramp) - 1, l + (k - 1)))]
        vals = ";".join("1" if i == k else "0" for i in range(3))
        b.append(f'<g>{grid_text(ox, oy, cw, ch, grid, pick, greys[5], 400, 6.2)}'
                 f'<animate attributeName="opacity" values="{vals}" calcMode="discrete" dur="{0.9 + k * 0.1:.1f}s" repeatCount="indefinite"/></g>')
    halo = [(r, c) for r in range(rows) for c in range(cols) if grid[r][c][1] == "g"]
    hx = ox + (sum(c for _, c in halo) / len(halo) + 0.5) * cw
    hy = oy + (sum(r for r, _ in halo) / len(halo) + 0.5) * ch
    gold = grid_text(ox, oy, cw, ch, grid, lambda r, c: "o" if grid[r][c][1] == "g" else "", "#f5b942", 700, 6.6)
    glow = grid_text(ox, oy, cw, ch, grid, lambda r, c: ramp[max(grid[r][c][0], 2)] if grid[r][c][0] or grid[r][c][1] else "", ACCENT, 700, 6.2)
    return b, gold, glow, (hx, hy), (cw, ch)


def hero():
    """One sequence: the hands fade in, hold, drift apart and fade, then the
    portrait rises from the dark and the name appears beside it."""
    W, H = 900, 300
    HANDS_OUT, PFP_IN, TEXT_IN = 5.2, 6.4, 8.0
    P = 264  # portrait box
    px, py = 14, 18
    base, gold, glow_p, (hx, hy), (pcw, pch) = portrait(px, py, P)

    cells = json.loads((ROOT / "data" / "hands.json").read_text())
    rows, cols = len(cells), len(cells[0])
    cw, ch = 5.0, 8.8
    ox, oy = (W - cols * cw) / 2, (H - rows * ch) / 2
    split = 83  # the column between the two fingertips
    rnd = random.Random(11)
    digit = [[rnd.choice("01") for _ in range(cols)] for _ in range(rows)]
    flip = {(r, c): rnd.randrange(3) for r in range(rows) for c in range(cols) if cells[r][c] and rnd.random() < 0.06}
    dimc, brightc = "#4a525c", "#c9d1d9"

    def side(left):
        def lvl(level, swap=None, g=None):
            def pick(r, c):
                if (c < split) != left or cells[r][c] != level:
                    return ""
                if g is None:
                    return "" if (r, c) in flip else digit[r][c]
                if flip.get((r, c)) != g:
                    return ""
                d = digit[r][c]
                return ("1" if d == "0" else "0") if swap else d
            return pick
        out = [grid_text(ox, oy, cw, ch, cells, lvl(1), dimc, 400, 7.5),
               grid_text(ox, oy, cw, ch, cells, lvl(2), brightc, 700, 8.5)]
        for g in range(3):
            d = 1.1 + g * 0.43
            for swap in (False, True):
                vals = "0;1" if swap else "1;0"
                body = (grid_text(ox, oy, cw, ch, cells, lvl(1, swap, g), dimc, 400, 7.5)
                        + grid_text(ox, oy, cw, ch, cells, lvl(2, swap, g), brightc, 700, 8.5))
                out.append(f'<g opacity="{0 if swap else 1}">{body}<animate attributeName="opacity" values="{vals}" '
                           f'calcMode="discrete" dur="{d:.2f}s" repeatCount="indefinite"/></g>')
        drift = -70 if left else 70
        return (f'<g>{"".join(out)}'
                f'<animateTransform attributeName="transform" type="translate" values="0 0;{drift} 0" '
                f'dur="1.4s" begin="{HANDS_OUT}s" fill="freeze" calcMode="spline" keySplines=".4 0 .6 1"/></g>')

    b = ["<defs>"]
    b.append(f'<clipPath id="pr"><circle cx="{hx:.1f}" cy="{hy:.1f}" r="0"><animate attributeName="r" values="0;420" dur="2.4s" '
             f'begin="{PFP_IN}s" fill="freeze" calcMode="spline" keySplines=".3 0 .7 1"/></circle></clipPath>')
    b.append('<radialGradient id="halo"><stop offset="0" stop-color="#f5b942" stop-opacity=".45"/><stop offset="1" stop-color="#f5b942" stop-opacity="0"/></radialGradient>')
    b.append(f'<mask id="pm" maskUnits="userSpaceOnUse" x="0" y="0" width="{W}" height="{H}">'
             f'{ripples(hx, hy, 300, (PFP_IN + 2.5, PFP_IN + 6.5), 8)}</mask>')
    b.append("</defs>")

    # act one: the hands
    b.append(
        f'<g opacity="0"><animate attributeName="opacity" values="0;1" dur="2s" begin=".2s" fill="freeze"/>'
        f'<animate attributeName="opacity" values="1;0" dur="1.3s" begin="{HANDS_OUT}s" fill="freeze"/>'
        f'{side(True)}{side(False)}</g>'
    )

    # act two: the portrait and its halo
    b.append(f'<g clip-path="url(#pr)">{"".join(base)}<g mask="url(#pm)" opacity=".7">{glow_p}</g></g>')
    rx, ry = 80 / 436 * P, 18 / 436 * P
    b.append(
        f'<g opacity="0"><animate attributeName="opacity" values="0;1" dur="1.6s" begin="{PFP_IN + 0.4}s" fill="freeze"/>'
        f'<ellipse cx="{hx:.1f}" cy="{hy:.1f}" rx="{rx * 1.5:.1f}" ry="{ry * 3:.1f}" fill="url(#halo)">'
        '<animate attributeName="opacity" values=".4;.9;.4" dur="4s" repeatCount="indefinite"/></ellipse>'
        f'<g>{gold}<animate attributeName="opacity" values=".75;1;.75" dur="4s" repeatCount="indefinite"/></g>'
        f'<circle r="2.2" fill="#fff6dd" opacity=".9"><animateMotion dur="5s" repeatCount="indefinite" '
        f'path="M{hx - rx:.1f},{hy:.1f} a{rx:.1f},{ry:.1f} 0 1,0 {2 * rx:.1f},0 a{rx:.1f},{ry:.1f} 0 1,0 {-2 * rx:.1f},0"/></circle></g>'
    )

    # the name, beside the portrait
    serif = "Georgia,'Times New Roman',serif"
    tx = 316
    txt = [
        f'<text x="{tx}" y="128" fill="#e6edf3" font-size="40" style="font-family:{serif}">Mithun Savio</text>',
        f'<text x="{tx + 2}" y="156" fill="{DIM}" font-size="13" letter-spacing="2.5">KAGERNIST  ·  CHENNAI / PUNE</text>',
        f'<line x1="{tx + 2}" y1="174" x2="{tx + 60}" y2="174" stroke="{ACCENT}" stroke-width="1.5"/>',
    ]
    lines = [
        "teaching cameras to find faults on a car assembly line",
        "porting python prototypes to esp32 firmware",
        "building onchain vaults that only do what you typed",
    ]
    slot = 4.5
    total = len(lines) * slot
    y = 204
    for i, s in enumerate(lines):
        a, typed, gone = i * slot / total, (i * slot + 1.8) / total, ((i + 1) * slot - 0.4) / total
        tw = (len(s) + 2) * 7.3 + 8
        kt = f"0;{a:.4f};{typed:.4f};{gone:.4f};{min(gone + .0001, 1):.4f};1"
        txt.append(f'<clipPath id="ty{i}"><rect x="{tx}" y="{y - 13}" height="18" width="0">'
                   f'<animate attributeName="width" values="0;0;{tw:.0f};{tw:.0f};0;0" keyTimes="{kt}" dur="{total}s" '
                   f'begin="{TEXT_IN}s" repeatCount="indefinite"/></rect></clipPath>'
                   f'<g clip-path="url(#ty{i})">{t(tx, y, "> " + s, SILVER, 12)}</g>')
    b.append(f'<g opacity="0"><animate attributeName="opacity" values="0;1" dur="1.4s" begin="{TEXT_IN - 0.8}s" fill="freeze"/>{"".join(txt)}</g>')
    write("hero.svg", svg(W, H, "".join(b), "Mithun Savio", frame=False))


# ---------------------------------------------------------------- cards

def horn_card():
    b = [label("HORN CLASSIFIER", "ESP32")]
    rnd = random.Random(7)
    for i in range(34):
        x = 14 + i * 6
        hs = [rnd.randint(3, 34) for _ in range(4)]
        vals = ";".join(str(v) for v in hs + hs[:1])
        ys = ";".join(str(88 - v / 2) for v in hs + hs[:1])
        d = 0.9 + rnd.random() * 0.9
        b.append(
            f'<rect x="{x}" width="3" rx="1.5" fill="{ACCENT}" opacity=".85" y="80" height="16">'
            f'<animate attributeName="height" values="{vals}" dur="{d:.2f}s" repeatCount="indefinite"/>'
            f'<animate attributeName="y" values="{ys}" dur="{d:.2f}s" repeatCount="indefinite"/></rect>'
        )
    # result LED flips between single tone (blue) and dual tone (green)
    b.append(
        f'<circle cx="256" cy="88" r="11" fill="{BLUE}"><animate attributeName="fill" '
        f'values="{BLUE};{GREEN}" calcMode="discrete" dur="5s" repeatCount="indefinite"/></circle>'
        f'<circle cx="256" cy="88" r="17" fill="none" stroke="{FAINT}"/>'
    )
    b.append(
        t(14, 134, "result:", DIM, 11)
        + f'<g>{t(72, 134, "SINGLE TONE", BLUE, 11, 700)}<animate attributeName="opacity" values="1;0" calcMode="discrete" dur="5s" repeatCount="indefinite"/></g>'
        + f'<g opacity="0">{t(72, 134, "DUAL TONE", GREEN, 11, 700)}<animate attributeName="opacity" values="0;1" calcMode="discrete" dur="5s" repeatCount="indefinite"/></g>'
    )
    b.append(t(14, 155, "python prototype → c/c++ on the line", DIM, 10))
    write("horn.svg", svg(300, 170, "".join(b), "Horn tone classifier"))


def vision_card():
    b = [label("WHEEL VISION", "YOLO")]
    cx, cy = 74, 98
    b.append(f'<circle cx="{cx}" cy="{cy}" r="46" fill="#111111" stroke="{DIM}" stroke-width="2"/>')
    b.append(f'<circle cx="{cx}" cy="{cy}" r="34" fill="none" stroke="{FAINT}" stroke-width="6"/>')
    for k in range(5):
        a = math.radians(k * 72 - 90)
        b.append(f'<circle cx="{cx + 22 * math.cos(a):.1f}" cy="{cy + 22 * math.sin(a):.1f}" r="3.2" fill="{SILVER}"/>')
    b.append(f'<circle cx="{cx}" cy="{cy}" r="10" fill="{SILVER}"/>')
    b.append(f'<circle cx="{cx}" cy="{cy}" r="6" fill="none" stroke="{BG}" stroke-width="1.5"/>')
    # detection box hops logo -> bolt -> whole cap
    boxes = [(cx - 15, cy - 15, 30), (cx - 8, cy - 30, 16), (cx - 48, cy - 48, 96)]
    seq = boxes + boxes[:1]
    xs = ";".join(str(bx[0]) for bx in seq)
    ys = ";".join(str(bx[1]) for bx in seq)
    ws = ";".join(str(bx[2]) for bx in seq)
    b.append(
        f'<rect fill="none" stroke="{ACCENT}" stroke-width="1.6" stroke-dasharray="5 3" x="{boxes[0][0]}" y="{boxes[0][1]}" width="30" height="30">'
        f'<animate attributeName="x" values="{xs}" dur="4.5s" repeatCount="indefinite"/>'
        f'<animate attributeName="y" values="{ys}" dur="4.5s" repeatCount="indefinite"/>'
        f'<animate attributeName="width" values="{ws}" dur="4.5s" repeatCount="indefinite"/>'
        f'<animate attributeName="height" values="{ws}" dur="4.5s" repeatCount="indefinite"/></rect>'
    )
    b.append(
        f'<line x1="24" x2="124" stroke="{ACCENT}" stroke-opacity=".5"><animate attributeName="y1" values="50;146;50" dur="3s" repeatCount="indefinite"/>'
        f'<animate attributeName="y2" values="50;146;50" dur="3s" repeatCount="indefinite"/></line>'
    )
    for i, s in enumerate(["logo", "anti-theft bolt", "wheel cap"]):
        b.append(up(0.4 + i * 0.3, t(146, 62 + i * 20, "OK", GREEN, 11, 700) + t(168, 62 + i * 20, s, SILVER, 11)))
    b.append(t(146, 138, "500+ labelled images", DIM, 10))
    b.append(t(146, 154, "built for new rims", DIM, 10))
    write("vision.svg", svg(300, 170, "".join(b), "Wheel vision inspection"))


def laps_card():
    laps = [
        ("IV", "Agentic Markets '26", "Glow-Up"),
        ("III", "ETHGlobal Mumbai '26", "Verbatim"),
        ("II", "Unite DeFi '25", "cross-chain"),
        ("I", "ETHOnline", "CircuitChain"),
    ]
    b = [label("HACKATHONS", "ETHGLOBAL")]
    for i, (p, ev, proj) in enumerate(laps):
        y = 54 + i * 25
        row = (
            t(30, y, p, ACCENT if i == 0 else DIM, 11, 400, 'text-anchor="end" style="font-family:Georgia,serif"')
            + t(48, y, ev, SILVER, 11)
            + t(286, y, proj, ACCENT, 11, 600, 'text-anchor="end"')
        )
        b.append(up(0.2 + i * 0.2, row))
    b.append(t(14, 157, "newest first", DIM, 9))
    write("laps.svg", svg(300, 170, "".join(b), "Hackathons"))


def activity_card(stats):
    days = stats.get("last30") or []
    b = [label("LAST 30 DAYS", "COMMITS")]
    if days:
        top = max(days) or 1
        for i, v in enumerate(days):
            hgt = max(2, 60 * v / top)
            x = 14 + i * 9.1
            b.append(
                f'<rect x="{x:.1f}" y="{110 - hgt:.1f}" width="6" height="{hgt:.1f}" rx="1.5" fill="{ACCENT if v else FAINT}">'
                f'<animate attributeName="height" from="0" to="{hgt:.1f}" dur=".6s" begin="{i * 0.03:.2f}s" fill="freeze"/>'
                f'<animate attributeName="y" from="110" to="{110 - hgt:.1f}" dur=".6s" begin="{i * 0.03:.2f}s" fill="freeze"/></rect>'
            )
        b.append(t(14, 134, f"{sum(days)} in 30 days · {stats.get('year', 0)} this year", SILVER, 11))
        b.append(t(14, 155, f"{stats.get('repos', 0)} public repos · {stats.get('updated', '')}", DIM, 10))
    else:
        b.append(t(14, 84, "waiting for the first refresh", DIM, 12))
        b.append(f'<text x="236" y="84" fill="{ACCENT}" font-size="12" class="cur">_</text>')
        b.append(t(14, 155, "numbers land on the next refresh", DIM, 10))
    write("activity.svg", svg(300, 170, "".join(b), "Recent activity"))


def main():
    stats = load_stats()
    hero()
    horn_card()
    vision_card()
    laps_card()
    activity_card(stats)
    print("built", sorted(p.name for p in OUT.glob("*.svg")))


if __name__ == "__main__":
    main()

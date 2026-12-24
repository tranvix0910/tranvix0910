"""Generate the pixel-art Christmas SVGs for the profile README. Run: python3 gen_assets.py"""
import random
from pathlib import Path

OUT = Path(__file__).parent / "assets"

# 5x7 bitmap font, only the glyphs the assets use.
FONT = {
    "A": ".###.#...##...#######...##...##...#",
    "B": "####.#...##...#####.#...##...#####.",
    "C": ".###.#...##....#....#....#...#.###.",
    "D": "####.#...##...##...##...##...#####.",
    "E": "######....#....####.#....#....#####",
    "F": "######....#....####.#....#....#....",
    "G": ".###.#...##....#.####...##...#.###.",
    "H": "#...##...##...#######...##...##...#",
    "I": ".###...#....#....#....#....#...###.",
    "K": "#...##..#.#.#..##...#.#..#..#.#...#",
    "L": "#....#....#....#....#....#....#####",
    "M": "#...###.###.#.##.#.##...##...##...#",
    "N": "#...###..##.#.##..###...##...##...#",
    "O": ".###.#...##...##...##...##...#.###.",
    "P": "####.#...##...#####.#....#....#....",
    "R": "####.#...##...#####.#.#..#..#.#...#",
    "S": ".#####....#.....###.....#....#####.",
    "T": "#####..#....#....#....#....#....#..",
    "U": "#...##...##...##...##...##...#.###.",
    "V": "#...##...##...##...##...#.#.#...#..",
    "W": "#...##...##...##.#.##.#.###.###...#",
    "Y": "#...##...#.#.#...#....#....#....#..",
    "&": ".##..#..#.#.#...#...#.#.##..#..##.#",
    "-": "...............#####...............",
    "·": "......................#............",
    " ": "." * 35,
}
FONT.update({k: "".join(rows) for k, rows in {
    "J": ["..###", "...#.", "...#.", "...#.", "...#.", "#..#.", ".##.."],
    "Q": [".###.", "#...#", "#...#", "#...#", "#.#.#", "#..#.", ".##.#"],
    "X": ["#...#", "#...#", ".#.#.", "..#..", ".#.#.", "#...#", "#...#"],
    "Z": ["#####", "....#", "...#.", "..#..", ".#...", "#....", "#####"],
    "0": [".###.", "#...#", "#..##", "#.#.#", "##..#", "#...#", ".###."],
    "1": ["..#..", ".##..", "..#..", "..#..", "..#..", "..#..", ".###."],
    "2": [".###.", "#...#", "....#", "...#.", "..#..", ".#...", "#####"],
    "3": ["#####", "...#.", "..#..", "...#.", "....#", "#...#", ".###."],
    "4": ["...#.", "..##.", ".#.#.", "#..#.", "#####", "...#.", "...#."],
    "5": ["#####", "#....", "####.", "....#", "....#", "#...#", ".###."],
    "6": ["..##.", ".#...", "#....", "####.", "#...#", "#...#", ".###."],
    "7": ["#####", "....#", "...#.", "..#..", ".#...", ".#...", ".#..."],
    "8": [".###.", "#...#", "#...#", ".###.", "#...#", "#...#", ".###."],
    "9": [".###.", "#...#", "#...#", ".####", "....#", "...#.", ".##.."],
    "%": ["##...", "##..#", "...#.", "..#..", ".#...", "#..##", "...##"],
    ".": [".....", ".....", ".....", ".....", ".....", ".##..", ".##.."],
    "+": [".....", "..#..", "..#..", "#####", "..#..", "..#..", "....."],
    "#": [".#.#.", ".#.#.", "#####", ".#.#.", "#####", ".#.#.", ".#.#."],
    "/": ["....#", "...#.", "...#.", "..#..", ".#...", ".#...", "#...."],
    ":": [".....", ".##..", ".##..", ".....", ".##..", ".##..", "....."],
}.items()})


def text(s, x, y, px, fill, anchor="start"):
    """Pixel text as one <path>; returns (svg, width_px). anchor="end" right-aligns at x."""
    s = s.upper()
    if anchor == "end":
        x -= len(s) * 6 * px - px
    d = []
    for i, ch in enumerate(s):
        g = FONT.get(ch, FONT[" "])
        for r in range(7):
            for c in range(5):
                if g[r * 5 + c] == "#":
                    d.append(f"M{x + (i * 6 + c) * px} {y + r * px}h{px}v{px}h-{px}z")
    return f'<path fill="{fill}" d="{"".join(d)}"/>', len(s) * 6 * px - px


def snow(w, h, n, rnd):
    out = []
    for _ in range(n):
        s = rnd.choice([3, 4, 4, 6])
        x = rnd.randrange(0, w)
        dur = rnd.uniform(7, 16)
        out.append(
            f'<rect class="sn" x="{x}" y="-10" width="{s}" height="{s}" '
            f'style="animation-duration:{dur:.1f}s;animation-delay:-{rnd.uniform(0, dur):.1f}s"/>'
        )
    return "".join(out)


STYLE = """<style>
.sn{fill:#e6edf3;opacity:.85;animation:fall linear infinite}
.tw{animation:tw 2.4s steps(2) infinite}
.bl{animation:bl 1.6s steps(1) infinite}
@keyframes fall{to{transform:translateY(%dpx)}}
@keyframes tw{50%%{opacity:.2}}
@keyframes bl{50%%{opacity:.25}}
@media (prefers-reduced-motion:reduce){.sn,.tw,.bl{animation:none}}
</style>"""


def tree(cx, base, u, rnd):
    """Stepped pixel tree centred on cx, bottom of foliage at `base`."""
    out, lights = [], []
    rows = [(1, 0), (2, 0), (3, 0), (2, 1), (3, 1), (4, 1), (5, 1),
            (3, 2), (4, 2), (5, 2), (6, 2), (7, 2), (4, 3), (5, 3), (6, 3), (7, 3), (8, 3), (9, 3)]
    top = base - len(rows) * u
    for i, (half, _) in enumerate(rows):
        y = top + i * u
        shade = "#1f7a3a" if i % 2 else "#238443"
        out.append(f'<rect x="{cx - half * u}" y="{y}" width="{half * 2 * u}" height="{u}" fill="{shade}"/>')
        out.append(f'<rect x="{cx + (half - 1) * u}" y="{y}" width="{u}" height="{u}" fill="#16602d"/>')
        if i > 1 and i % 2 == 0:
            for _ in range(2):
                lx = cx + rnd.randrange(-half + 1, half) * u
                col = rnd.choice(["#ff4d4d", "#ffd33d", "#58a6ff", "#ff7b72"])
                lights.append(f'<rect class="bl" x="{lx}" y="{y}" width="{u}" height="{u}" fill="{col}" '
                              f'style="animation-delay:-{rnd.uniform(0, 1.6):.1f}s"/>')
    star = "".join(f'<rect x="{cx + dx * u}" y="{top - u * 2 + dy * u}" width="{u}" height="{u}" fill="#ffd33d"/>'
                   for dx, dy in [(0, -1), (-1, 0), (0, 0), (1, 0), (0, 1)])
    trunk = f'<rect x="{cx - u}" y="{base}" width="{u * 2}" height="{u * 2}" fill="#6e4b2a"/>'
    return "".join(out) + trunk + "".join(lights) + f'<g class="tw">{star}</g>'


def gift(x, y, u, box, ribbon):
    return (f'<rect x="{x}" y="{y}" width="{u * 4}" height="{u * 3}" fill="{box}"/>'
            f'<rect x="{x + u * 1.5}" y="{y}" width="{u}" height="{u * 3}" fill="{ribbon}"/>'
            f'<rect x="{x}" y="{y + u}" width="{u * 4}" height="{u * 0.5}" fill="{ribbon}"/>'
            f'<rect x="{x + u}" y="{y - u}" width="{u}" height="{u}" fill="{ribbon}"/>'
            f'<rect x="{x + u * 2}" y="{y - u}" width="{u}" height="{u}" fill="{ribbon}"/>')


def ground(w, h, u):
    hill = [0, 0, 1, 1, 2, 2, 2, 1, 1, 0, 0, 0, 1, 2, 3, 3, 2, 1, 1, 0]
    step = w // len(hill)
    out = [f'<rect x="0" y="{h - u * 2}" width="{w}" height="{u * 2}" fill="#e6edf3"/>']
    for i, k in enumerate(hill):
        if k:
            out.append(f'<rect x="{i * step}" y="{h - u * (2 + k)}" width="{step}" height="{u * k}" fill="#cdd9e5"/>')
    return "".join(out)


def svg(w, h, body, label):
    label = label.replace("&", "&amp;")
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
            f'shape-rendering="crispEdges" role="img" aria-label="{label}">'
            f'<title>{label}</title>{STYLE % (h + 20)}{body}</svg>')


def banner():
    rnd = random.Random(24)
    w, h, u = 1200, 360, 8
    stars = "".join(
        f'<rect class="tw" x="{rnd.randrange(0, w)}" y="{rnd.randrange(0, 200)}" width="3" height="3" fill="#8b949e" '
        f'style="animation-delay:-{rnd.uniform(0, 2.4):.1f}s"/>' for _ in range(45))
    moon = (f'<rect x="760" y="40" width="40" height="40" fill="#f0e6c8"/>'
            f'<rect x="752" y="48" width="8" height="24" fill="#f0e6c8"/><rect x="800" y="48" width="8" height="24" fill="#f0e6c8"/>'
            f'<rect x="768" y="32" width="24" height="8" fill="#f0e6c8"/><rect x="768" y="80" width="24" height="8" fill="#f0e6c8"/>'
            f'<rect x="776" y="56" width="8" height="8" fill="#d8cca8"/>')
    t1, _ = text("TRAN VI", 64, 80, 12, "#e6edf3")
    t2, _ = text("DEVOPS & CLOUD ENGINEER", 64, 190, 4, "#3fb950")
    t3, _ = text("AWS · KUBERNETES · TERRAFORM", 64, 230, 3, "#8b949e")
    accent = '<rect x="64" y="172" width="96" height="6" fill="#ff4d4d"/><rect x="160" y="172" width="48" height="6" fill="#3fb950"/>'
    scene = tree(1010, 290, u, rnd) + gift(920, 306, u, "#da3633", "#ffd33d") + gift(1060, 306, u, "#1f6feb", "#e6edf3")
    body = (f'<rect width="{w}" height="{h}" fill="#0d1117"/>{stars}{moon}{t1}{accent}{t2}{t3}'
            f'{ground(w, h, u)}{scene}{snow(w, h, 70, rnd)}')
    return svg(w, h, body, "Tran Vi, DevOps and Cloud Engineer")


def header(label):
    rnd = random.Random(label)
    w, h = 1200, 64
    t, tw = text(label, 40, 18, 4, "#e6edf3")
    bullet = '<rect x="16" y="26" width="12" height="12" fill="#ff4d4d"/>'
    line = f'<rect x="{40 + tw + 24}" y="30" width="{w - (40 + tw + 24) - 16}" height="4" fill="#30363d"/>'
    dots = "".join(f'<rect class="bl" x="{x}" y="28" width="8" height="8" fill="{c}" style="animation-delay:-{i * 0.4:.1f}s"/>'
                   for i, (x, c) in enumerate([(w - 88, "#ff4d4d"), (w - 64, "#ffd33d"), (w - 40, "#3fb950")]))
    return svg(w, h, f'{bullet}{t}{line}{dots}{snow(w, h, 12, rnd)}', label.title())


def footer():
    rnd = random.Random(1225)
    w, h, u = 1200, 140, 8
    msg = "MERRY CHRISTMAS & HAPPY NEW YEAR"
    width = len(msg) * 6 * 5 - 5
    x0 = (w - width) // 2
    parts = []
    for i, ch in enumerate(msg):
        p, _ = text(ch, x0 + i * 30, 30, 5, "#ff4d4d" if i % 2 else "#3fb950")
        parts.append(p)
    return svg(w, h, f'<rect width="{w}" height="{h}" fill="#0d1117"/>{"".join(parts)}{ground(w, h, u)}{snow(w, h, 30, rnd)}',
               "Merry Christmas and Happy New Year")


HEADERS = {"tools": "TOOLS", "platform": "CLOUD PLATFORM", "labs": "LABS & WORKSHOPS", "stack": "TECH STACK",
           "stats": "GITHUB STATS", "orgs": "ORGANIZATIONS"}

# ---- Pixel-dot charts from stats.json (written by fetch_stats.py) ----
CW = 900  # chart viewBox width; ~1:1 with the README column so pixel text stays legible
INK, MUTED, FAINT, CARD, LINE = "#e6edf3", "#8b949e", "#21262d", "#161b22", "#30363d"
# Bottom-to-top ramp for the activity columns: pine green -> gold -> berry red.
RAMP = ["#1a7f37", "#1f883d", "#2da44e", "#3fb950", "#56d364", "#9be9a8", "#e3b341", "#d29922",
        "#f0883e", "#ff7b72", "#f85149", "#da3633"]


def card(h, title, sub, body):
    t, _ = text(title, 32, 30, 3, INK)
    s, _ = text(sub, 32, 62, 2, MUTED)
    dot = '<rect x="16" y="33" width="9" height="9" fill="#f85149"/>'
    frame = f'<rect x="1" y="1" width="{CW - 2}" height="{h - 2}" fill="{CARD}" stroke="{LINE}" stroke-width="2"/>'
    return svg(CW, h, frame + dot + t + s + body, title.title())


def stat_row(y, items):
    """Label over value, evenly spaced, with a divider line above."""
    out = [f'<rect x="32" y="{y - 20}" width="{CW - 64}" height="2" fill="{LINE}"/>']
    step = (CW - 64) // len(items)
    for i, (label, value, color) in enumerate(items):
        x = 32 + i * step
        out.append(text(label, x, y, 2, MUTED)[0])
        out.append(text(str(value), x, y + 24, 4, color)[0])
    return "".join(out)


def activity(st):
    from datetime import date
    days = st["days"]
    weeks = [sum(c for _, c in days[i:i + 7]) for i in range(0, len(days), 7)]
    rows, cell, dot = 12, 15, 11
    x0, y0 = 70, 100
    peak = max(weeks) or 1
    out = []
    for i, v in enumerate(weeks):
        # sqrt scale: one burst week would otherwise flatten every other week
        n = 0 if v == 0 else max(1, round((v / peak) ** 0.5 * rows))
        for r in range(rows):
            col = RAMP[r] if r < n else FAINT
            out.append(f'<rect x="{x0 + i * cell}" y="{y0 + (rows - 1 - r) * cell}" width="{dot}" height="{dot}" fill="{col}"/>')
    # y axis
    out.append(text(str(peak), x0 - 12, y0, 2, MUTED, "end")[0])
    out.append(text("0", x0 - 12, y0 + (rows - 1) * cell, 2, MUTED, "end")[0])
    # month labels at the first week of each month
    last = last_i = None
    for i in range(len(weeks)):
        m = date.fromisoformat(days[i * 7][0]).strftime("%b")
        if m != last and i < len(weeks) - 2 and (last_i is None or i - last_i >= 3):
            out.append(text(m, x0 + i * cell, y0 + rows * cell + 12, 2, MUTED)[0])
            last, last_i = m, i
        elif m != last:
            last = m
    avg = sum(weeks) / len(weeks)
    streak = best = run = 0
    for _, c in days:
        run = run + 1 if c else 0
        streak = max(streak, run)
        best = max(best, c)
    row = stat_row(y0 + rows * cell + 72, [
        ("Total", st["total"], INK), ("Commits", st["commits"], "#3fb950"), ("PRs", st["prs"], "#e3b341"),
        ("Issues", st["issues"], "#ff7b72"), ("Streak", f"{streak}D", INK), ("Best day", best, INK)])
    h = y0 + rows * cell + 144
    return card(h, "Contributions", f"{st['total']} in the last 12 months · avg {avg:.0f} per week", "".join(out) + row)


def languages(st, top=9):
    import math
    langs = st["languages"]
    total = sum(n for _, n, _ in langs)
    shown = langs[:top] + ([["Other", sum(n for _, n, _ in langs[top:]), "#6e7681"]] if len(langs) > top else [])
    cx, cy, r1, r2, cell = 200, 230, 86, 150, 12
    bounds, acc = [], 0
    for name, n, color in shown:
        acc += n / total
        bounds.append((acc, color))
    out = []
    for gx in range(cx - r2, cx + r2 + 1, cell):
        for gy in range(cy - r2, cy + r2 + 1, cell):
            d = math.hypot(gx - cx, gy - cy)
            if r1 <= d <= r2:
                a = (math.atan2(gx - cx, cy - gy) / (2 * math.pi)) % 1
                col = next(c for b, c in bounds if a <= b + 1e-9)
                out.append(f'<rect x="{gx - 4}" y="{gy - 4}" width="9" height="9" fill="{col}"/>')
    out.append(text(str(total), cx - (len(str(total)) * 36 - 6) // 2, cy - 30, 6, INK)[0])
    out.append(text("repos", cx - 29, cy + 30, 2, MUTED)[0])
    lx, ly = 420, 104
    for i, (name, n, color) in enumerate(shown):
        y = ly + i * 30
        out.append(f'<rect x="{lx}" y="{y + 2}" width="12" height="12" fill="{color}"/>')
        out.append(text(name, lx + 28, y, 2, INK)[0])
        out.append(text(str(n), CW - 120, y, 2, MUTED, "end")[0])
        out.append(text(f"{n / total * 100:.0f}%", CW - 40, y, 2, INK, "end")[0])
    return card(420, "Languages", "primary language of each repo I own", "".join(out))


def journey(st):
    years = sorted(st["years"].items())
    peak = max(v for _, v in years) or 1
    cell, x0, y0 = 15, 120, 104
    cols = (CW - x0 - 140) // cell
    out = []
    for i, (y, v) in enumerate(years):
        yy = y0 + i * 32
        out.append(text(str(y), 32, yy, 3, MUTED)[0])
        n = 0 if v == 0 else max(1, round(v / peak * cols))
        for c in range(cols):
            col = RAMP[min(len(RAMP) - 1, c * len(RAMP) // cols)] if c < n else FAINT
            out.append(f'<rect x="{x0 + c * cell}" y="{yy + 3}" width="11" height="11" fill="{col}"/>')
        out.append(text(str(v), CW - 32, yy, 3, INK, "end")[0])
    y = y0 + len(years) * 32 + 64
    out.append(stat_row(y, [("Repos", st["repos"], INK), ("Public", st["public_repos"], INK),
                            ("Stars", st["stars"], "#e3b341"), ("Orgs", len(st["orgs"]), "#3fb950"),
                            ("Followers", st["followers"], INK)]))
    return card(y + 60, "Journey", f"contributions per year since {st['since']}", "".join(out))


if __name__ == "__main__":
    import json
    for s in ["TRAN VI", "MERRY CHRISTMAS & HAPPY NEW YEAR", *HEADERS.values(), "DEVOPS & CLOUD ENGINEER",
              "AWS · KUBERNETES · TERRAFORM"]:
        assert all(c in FONT for c in s), s
    assert all(len(g) == 35 for g in FONT.values())
    OUT.mkdir(exist_ok=True)
    (OUT / "banner.svg").write_text(banner())
    (OUT / "footer.svg").write_text(footer())
    for name, label in HEADERS.items():
        (OUT / f"h-{name}.svg").write_text(header(label))
    stats_file = Path(__file__).with_name("stats.json")
    if stats_file.exists():
        st = json.loads(stats_file.read_text())
        (OUT / "activity.svg").write_text(activity(st))
        (OUT / "languages.svg").write_text(languages(st))
        (OUT / "journey.svg").write_text(journey(st))
    print("wrote", sorted(p.name for p in OUT.iterdir()))

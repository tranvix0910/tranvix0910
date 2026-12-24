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
# Dots are pixel-style; labels use the viewer's system font so they stay small and sharp.
INK, MUTED, FAINT, CARD, LINE = "#e6edf3", "#8b949e", "#21262d", "#161b22", "#30363d"
SANS = "-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"
# Bottom-to-top ramp: pine green -> gold -> berry red.
RAMP = ["#1a7f37", "#2da44e", "#3fb950", "#56d364", "#e3b341", "#f0883e", "#f85149", "#da3633"]


def lbl(x, y, s, size=11, fill=MUTED, weight=400, anchor="start"):
    s = str(s).replace("&", "&amp;").replace("<", "&lt;")
    return (f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" fill="{fill}" '
            f'text-anchor="{anchor}">{s}</text>')


def card(w, h, title, sub, body):
    frame = (f'<rect x=".5" y=".5" width="{w - 1}" height="{h - 1}" rx="6" fill="{CARD}" stroke="{LINE}"/>'
             f'<rect x="16" y="18" width="6" height="6" fill="#f85149"/>')
    head = lbl(28, 25, title, 14, INK, 600) + lbl(16, 44, sub, 11)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" '
            f'aria-label="{title}"><title>{title}</title><g font-family="{SANS}">{frame}{head}{body}</g></svg>')


def dot(x, y, s, fill):
    return f'<rect x="{x}" y="{y}" width="{s}" height="{s}" fill="{fill}"/>'


def stat_row(x0, y, width, items):
    out = [f'<rect x="{x0}" y="{y - 16}" width="{width}" height="1" fill="{LINE}"/>']
    step = width / len(items)
    for i, (label, value, color) in enumerate(items):
        x = x0 + i * step
        out.append(lbl(x, y, label, 10))
        out.append(lbl(x, y + 20, value, 16, color, 600))
    return "".join(out)


def activity(st):
    from datetime import date
    w, rows, cell, sz = 880, 8, 15, 11
    days = st["days"]
    weeks = [sum(c for _, c in days[i:i + 7]) for i in range(0, len(days), 7)]
    x0, y0 = 44, 60
    peak = max(weeks) or 1
    out = []
    for i, v in enumerate(weeks):
        # sqrt scale: one burst week would otherwise flatten every other week
        n = 0 if v == 0 else max(1, round((v / peak) ** 0.5 * rows))
        for r in range(rows):
            out.append(dot(x0 + i * cell, y0 + (rows - 1 - r) * cell, sz, RAMP[r] if r < n else FAINT))
    out.append(lbl(x0 - 8, y0 + 9, peak, 10, anchor="end") + lbl(x0 - 8, y0 + (rows - 1) * cell + 9, 0, 10, anchor="end"))
    last = last_i = None
    for i in range(len(weeks)):
        m = date.fromisoformat(days[i * 7][0]).strftime("%b")
        if m != last:
            if i < len(weeks) - 2 and (last_i is None or i - last_i >= 3):
                out.append(lbl(x0 + i * cell, y0 + rows * cell + 12, m, 10))
                last_i = i
            last = m
    streak = best = run = 0
    for _, c in days:
        run = run + 1 if c else 0
        streak, best = max(streak, run), max(best, c)
    avg = sum(weeks) / len(weeks)
    y = y0 + rows * cell + 46
    out.append(stat_row(16, y, w - 32, [
        ("Total", st["total"], INK), ("Commits", st["commits"], "#3fb950"), ("Pull requests", st["prs"], "#e3b341"),
        ("Issues", st["issues"], "#ff7b72"), ("Longest streak", f"{streak} days", INK), ("Best day", best, INK)]))
    return card(w, y + 34, "Contributions", f"{st['total']} in the last 12 months · avg {avg:.0f} per week · one column per week",
                "".join(out))


HALF = 434  # two cards side by side fill ~880 with a small gap


def languages(st, top=6):
    import math
    langs = st["languages"]
    total = sum(n for _, n, _ in langs)
    shown = langs[:top] + ([["Other", sum(n for _, n, _ in langs[top:]), "#6e7681"]] if len(langs) > top else [])
    cx, cy, r1, r2, cell = 92, 140, 46, 76, 8
    bounds, acc = [], 0
    for _, n, color in shown:
        acc += n / total
        bounds.append((acc, color))
    out = []
    for gx in range(cx - r2, cx + r2 + 1, cell):
        for gy in range(cy - r2, cy + r2 + 1, cell):
            if r1 <= math.hypot(gx - cx, gy - cy) <= r2:
                a = (math.atan2(gx - cx, cy - gy) / (2 * math.pi)) % 1
                out.append(dot(gx - 3, gy - 3, 6, next(c for b, c in bounds if a <= b + 1e-9)))
    out.append(lbl(cx, cy + 4, total, 20, INK, 600, "middle") + lbl(cx, cy + 20, "repos", 10, anchor="middle"))
    lx, ly = 196, 78
    for i, (name, n, color) in enumerate(shown):
        y = ly + i * 21
        out.append(dot(lx, y - 8, 8, color) + lbl(lx + 16, y, name, 11, INK)
                   + lbl(HALF - 58, y, n, 11, anchor="end") + lbl(HALF - 16, y, f"{n / total * 100:.0f}%", 11, INK, 600, "end"))
    return card(HALF, 236, "Languages", "Primary language of each repo I own", "".join(out))


def journey(st):
    years = sorted(st["years"].items())
    peak = max(v for _, v in years) or 1
    cell, sz, x0, y0 = 9, 6, 56, 72
    cols = (HALF - x0 - 64) // cell
    out = []
    for i, (y, v) in enumerate(years):
        yy = y0 + i * 22
        out.append(lbl(16, yy + 6, y, 11))
        n = 0 if v == 0 else max(1, round(v / peak * cols))
        for c in range(cols):
            out.append(dot(x0 + c * cell, yy - 2, sz, RAMP[c * len(RAMP) // cols] if c < n else FAINT))
        out.append(lbl(HALF - 16, yy + 6, v, 11, INK, 600, "end"))
    out.append(stat_row(16, 194, HALF - 32, [("Repos", st["repos"], INK), ("Public", st["public_repos"], INK),
                                            ("Stars", st["stars"], "#e3b341"), ("Orgs", len(st["orgs"]), "#3fb950"),
                                            ("Followers", st["followers"], INK)]))
    return card(HALF, 236, "Journey", f"Contributions per year since {st['since']}", "".join(out))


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

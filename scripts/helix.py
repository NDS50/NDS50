"""A year of contributions wound into a pixel DNA helix: one rung per week, 13 weeks per turn.
Usage: python helix.py calendar.json out_dir"""
import json, math, sys, os, datetime as dt
sys.path.insert(0, os.path.dirname(__file__))
from px import PAL as P, text, text_w, svg

RAMP = ["#2E3550", "#3F6B45", "#5E9A55", "#7FB069", "#C8E29A"]  # none + four quartiles

def weeks(path):
    cal = json.load(open(path))["data"]["user"]["contributionsCollection"]["contributionCalendar"]
    ws = [(w["contributionDays"][0]["date"], sum(d["contributionCount"] for d in w["contributionDays"])) for w in cal["weeks"]]
    return ws[-52:], cal["totalContributions"]

def level(v, qs):
    if v == 0: return 0
    return 1 + sum(v > q for q in qs)

def draw(ws, total):
    W, H, u = 1200, 380, 5
    x0, x1, cy, R = 70, 1130, 180, 70
    nz = sorted(v for _, v in ws if v)
    qs = [nz[int(len(nz) * f)] for f in (0.25, 0.5, 0.75)] if nz else [1, 2, 3]
    items = []
    for i, (date, v) in enumerate(ws):
        th = i * 2 * math.pi / 13
        x = x0 + (x1 - x0) * i / (len(ws) - 1)
        for strand, off in ((0, 0), (1, math.pi)):
            a = th + off
            y = cy + R * math.sin(a) * 0.9
            z = math.cos(a)
            items.append((z, "bead", x, y, strand, i, v))
        # rung: from strand 0 to strand 1, drawn as pixels; depth = mid (0)
        items.append((0.0 - 0.001, "rung", x, th, None, i, v))
    items.sort(key=lambda t: t[0])
    g = [f'<rect width="{W}" height="{H}" fill="{P["night2"]}"/>']
    for z, kind, x, a, strand, i, v in items:
        lv = level(v, qs)
        delay = f'style="animation-delay:{i*0.03:.2f}s"'
        if kind == "rung":
            y0 = cy + R * math.sin(a) * 0.9; y1 = cy + R * math.sin(a + math.pi) * 0.9
            top, bot = sorted((y0, y1))
            col = RAMP[lv]
            for yy in range(int(top // u) * u + u, int(bot), u):
                g.append(f'<rect x="{int(x//u)*u}" y="{yy}" width="{u}" height="{u}" fill="{col}" class="w" {delay}/>')
        else:
            shade = 1 if z > 0 else 0.45
            size = u * (3 if z > 0.3 else 2)
            col = P["ink"] if strand == 0 else P["pink"]
            g.append(f'<rect x="{int(x//u)*u - size//2}" y="{int(a//u)*u - size//2}" width="{size}" height="{size}" fill="{col}" opacity="{shade}" class="w" {delay}/>')
    # month labels at the start of each turn (quarter)
    for k in range(0, 52, 13):
        d = dt.date.fromisoformat(ws[k][0])
        x = x0 + (x1 - x0) * k / (len(ws) - 1)
        g.append(text(d.strftime("%b %y"), int(x), 300, 2, P["dim"]))
    bi = max(range(len(ws)), key=lambda i: ws[i][1])
    bx = x0 + (x1 - x0) * bi / (len(ws) - 1)
    g.append(f'<rect x="{int(bx//u)*u}" y="60" width="{u}" height="30" fill="{P["amber"]}"/>')
    lab = f"BUSIEST WEEK: {ws[bi][1]}"
    g.append(text(lab, int(min(max(bx - text_w(lab, 2) / 2, 20), W - 20 - text_w(lab, 2))), 44, 2, P["amber"]))
    g.append(text(f"{total} CONTRIBUTIONS, ONE RUNG PER WEEK, ONE TURN PER QUARTER", 70, 335, 2, P["dim"]))
    for k, c in enumerate(RAMP):
        g.append(f'<rect x="{1040 + k*16}" y="333" width="12" height="12" fill="{c}"/>')
    style = ".w{animation:w .5s steps(2) backwards}@keyframes w{from{opacity:0}}"
    return svg(W, H, "".join(g), f"{total} contributions in the past year, drawn as a DNA helix with one rung per week.", style)

if __name__ == "__main__":
    ws, total = weeks(sys.argv[1])
    open(os.path.join(sys.argv[2], "helix.svg"), "w").write(draw(ws, total))

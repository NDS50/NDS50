"""Pixel banner: a night desk scene. The potted plant grows with the last 30 days of contributions
and wilts after a week without any. Usage: python banner.py calendar.json out_dir"""
import json, sys, os, datetime as dt
sys.path.insert(0, os.path.dirname(__file__))
from px import PAL as P, text, text_w, sprite, svg

def activity(path):
    if not path or not os.path.exists(path):
        return 0, 0
    cal = json.load(open(path))["data"]["user"]["contributionsCollection"]["contributionCalendar"]
    days = sorted((d["date"], d["contributionCount"]) for w in cal["weeks"] for d in w["contributionDays"])
    last30 = sum(c for _, c in days[-30:]); last7 = sum(c for _, c in days[-7:])
    return last30, last7

def stage_of(last30):
    return 0 if last30 == 0 else 1 if last30 <= 5 else 2 if last30 <= 15 else 3 if last30 <= 30 else 4 if last30 <= 60 else 5

def plant(stage, wilted, base_x, base_y, u):
    """Stem rises from (base_x, base_y). u = pixel size."""
    leaf, leaf2 = (("#9A8A55", "#6F6238") if wilted else (P["leaf"], P["leaf2"]))
    g = []
    h = [1, 4, 7, 10, 13, 16][stage]
    for k in range(h):
        dx = (1 if (wilted and k > h * 0.6) else 0) * (k - int(h * 0.6))
        g.append(f'<rect x="{base_x + dx*u}" y="{base_y - (k+1)*u}" width="{u}" height="{u}" fill="{leaf2}"/>')
    L = ["11.", "111", ".11"] if not wilted else ["1..", "11.", ".11"]
    R = [".11", "111", "11."] if not wilted else ["..1", ".11", "11."]
    for k in range(2, h - 1, 3):
        side = (k // 3) % 2
        y = base_y - (k + 2) * u
        if side == 0:
            g.append(sprite([r.replace("1", "a") for r in L], base_x - 3*u, y + (u if wilted else 0), u, {"a": leaf}))
        else:
            g.append(sprite([r.replace("1", "a") for r in R], base_x + u, y + (u if wilted else 0), u, {"a": leaf}))
    if stage == 5 and not wilted:
        fl = [".p.", "pyp", ".p."]
        g.append(sprite(fl, base_x - u, base_y - (h + 3) * u, u, {"p": P["pink"], "y": P["amber"]}))
    return "".join(g)

def banner(last30, last7, today):
    W, H, u = 1200, 400, 5
    st = stage_of(last30); wilted = st > 1 and last7 == 0
    b = [f'<rect width="{W}" height="{H}" fill="{P["night2"]}"/>']
    # wall texture: sparse darker pixels
    for i in range(0, 240, 7):
        for j in range(0, 64, 5):
            if (i * 7 + j * 13) % 11 == 0:
                b.append(f'<rect x="{i*u}" y="{j*u}" width="{u}" height="{u}" fill="{P["night"]}"/>')
    # window
    wx, wy, ww, wh = 905, 30, 240, 190
    b.append(f'<rect x="{wx-10}" y="{wy-10}" width="{ww+20}" height="{wh+20}" fill="{P["wood"]}"/>')
    b.append(f'<rect x="{wx}" y="{wy}" width="{ww}" height="{wh}" fill="{P["night"]}"/>')
    stars = [(925, 55), (990, 80), (1060, 50), (1110, 120), (945, 150), (1030, 170), (1095, 185), (965, 105)]
    for k, (sx, sy) in enumerate(stars):
        b.append(f'<rect x="{sx}" y="{sy}" width="{u}" height="{u}" fill="{P["ink"]}" class="tw" style="animation-delay:{k*0.37:.2f}s"/>')
    moon = ["..mmm.", ".mmmm.", "mmm...", "mmm...", ".mmmm.", "..mmm."]
    b.append(sprite(moon, 1060, 70, u, {"m": P["amber"]}))
    b.append(f'<rect x="{wx + ww//2 - 5}" y="{wy}" width="10" height="{wh}" fill="{P["wood"]}"/><rect x="{wx}" y="{wy + wh//2 - 5}" width="{ww}" height="10" fill="{P["wood"]}"/>')
    # desk
    b.append(f'<rect x="0" y="330" width="{W}" height="15" fill="{P["wood"]}"/><rect x="0" y="345" width="{W}" height="55" fill="{P["wood2"]}"/>')
    # laptop
    lx, ly = 470, 238
    b.append(f'<rect x="{lx}" y="{ly}" width="220" height="92" fill="#3A3F55"/><rect x="{lx+10}" y="{ly+10}" width="200" height="72" fill="{P["screen"]}"/>')
    code = [(0, 70), (10, 110), (10, 60), (20, 90), (0, 40), (10, 120)]
    for k, (ind, ln) in enumerate(code):
        col = P["glow"] if k % 3 else P["amber"]
        b.append(f'<rect x="{lx+20+ind}" y="{ly+18+k*10}" width="{ln}" height="5" fill="{col}" opacity=".85"/>')
    b.append(f'<rect x="{lx+20+130}" y="{ly+68}" width="10" height="5" fill="{P["ink"]}" class="cur"/>')
    b.append(f'<rect x="{lx-20}" y="{ly+92}" width="260" height="10" fill="#4A5068"/>')
    # mug with steam
    mug = [".wwww.", ".wwwwww", ".wwww.w", ".wwwwww", ".wwww.", "..ww.."]
    b.append(sprite(mug, 760, 300, u, {"w": P["ink"]}))
    b.append(f'<g class="steam"><rect x="775" y="280" width="5" height="5" fill="{P["dim"]}"/><rect x="785" y="270" width="5" height="5" fill="{P["dim"]}"/><rect x="780" y="260" width="5" height="5" fill="{P["dim"]}"/></g>')
    # plant pot
    pot = ["sssssssss", "ppppppppp", ".ppppppp.", ".ppppppp.", "..ppppp.."]
    U = 8
    px0, py0 = 990, 330 - 5 * U
    b.append(sprite(pot, px0, py0, U, {"s": P["soil"], "p": P["pot"]}))
    b.append(f'<g class="sway" style="transform-origin:{px0+4*U}px {py0}px">{plant(st, wilted, px0 + 4 * U, py0, U)}</g>')
    # second monitor with a terminal
    mx, my = 80, 200
    b.append(f'<rect x="{mx}" y="{my}" width="250" height="120" fill="#3A3F55"/><rect x="{mx+10}" y="{my+10}" width="230" height="100" fill="{P["night"]}"/>')
    b.append(f'<rect x="{mx+110}" y="{my+120}" width="30" height="10" fill="#3A3F55"/><rect x="{mx+80}" y="{my+125}" width="90" height="5" fill="#4A5068"/>')
    b.append(text("$ WHOAMI", mx + 22, my + 24, 2, P["glow"]))
    b.append(text("NDS50", mx + 22, my + 46, 2, P["dim"]))
    b.append(text("$ GIT PUSH", mx + 22, my + 68, 2, P["glow"]))
    b.append(text("MAIN UPDATED", mx + 22, my + 90, 2, P["dim"]))
    b.append(f'<rect x="{mx+22+text_w("MAIN UPDATED", 2)+8}" y="{my+90}" width="10" height="14" fill="{P["ink"]}" class="cur"/>')
    # name and tagline
    b.append(text("NAUSHAD SIDDIQUI", 60, 70, 7, P["ink"]))
    b.append(text("SOFTWARE DEVELOPER. ML, VISION, FULL STACK.", 62, 145, 3, P["dim"]))
    # desk-front caption, honest live data
    state = "WILTING - NO COMMITS THIS WEEK" if wilted else f"LAST 30 DAYS: {last30} CONTRIBUTIONS"
    cap = f"THIS PLANT GROWS WITH MY COMMITS. {state}"
    b.append(text(cap, 60, 365, 2, P["dim"]))
    b.append(text(today.strftime("%d %b %Y"), W - 60 - text_w(today.strftime("%d %b %Y"), 2), 365, 2, P["dim"]))
    style = (".tw{animation:tw 3s steps(1) infinite}@keyframes tw{50%{opacity:.2}}"
             ".cur{animation:cur 1s steps(1) infinite}@keyframes cur{50%{opacity:0}}"
             ".sway{animation:sw 4s ease-in-out infinite}@keyframes sw{0%,100%{transform:rotate(-1.5deg)}50%{transform:rotate(1.5deg)}}"
             ".steam{animation:st 2.4s steps(3) infinite}@keyframes st{0%{transform:translateY(0);opacity:1}100%{transform:translateY(-15px);opacity:0}}")
    return svg(W, H, "".join(b), f"Pixel-art desk at night. Naushad Siddiqui, software developer. A potted plant that grows with GitHub activity: {last30} contributions in the last 30 days.", style)

if __name__ == "__main__":
    cal = sys.argv[1] if len(sys.argv) > 2 else None
    out = sys.argv[-1]
    l30, l7 = activity(cal)
    open(os.path.join(out, "banner.svg"), "w").write(banner(l30, l7, dt.date.today()))

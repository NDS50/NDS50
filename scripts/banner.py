"""Pixel banner: a desk where six of the objects are the six projects. Night for dark mode, day for light.
The potted plant grows with the last 30 days of contributions. Usage: python banner.py calendar.json out_dir"""
import json, math, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from px import PAL as P, SCREEN_INK, bold, rect, save, sprite, svg, text, variants
from things import SQUAT, SQUAT_CSS, STAND, carton, helix_v, id_card, knee_angle, pair, plant, pot, squatter

def last_30_days(path):
    cal = json.load(open(path))["data"]["user"]["contributionsCollection"]["contributionCalendar"]
    days = sorted((d["date"], d["contributionCount"]) for w in cal["weeks"] for d in w["contributionDays"])
    return sum(c for _, c in days[-30:])

def stage_of(n):
    return sum(n > limit for limit in (0, 5, 15, 30, 60))

def window(x, y, w, h):
    u, day = 4, P["sky"] != P["night"]
    b = [rect(x - 8, y - 8, w + 16, h + 16, P["wood"]), rect(x, y, w, h, P["sky"])]
    if day:
        b.append(sprite(["..sss..", ".sssss.", "sssssss", "sssssss", "sssssss", ".sssss.", "..sss.."], x + w - 48, y + 14, u, {"s": P["sun"]}))
        cloud = ["...ccc.....", ".cccccccc..", "ccccccccccc"]
        b.append(sprite(cloud, x + 16, y + 20, u, {"c": P["white"]}))
        for k in range(w // 6):   # hills
            hh = 6 * round((30 + 14 * math.sin(k / 4 + 0.6)) / 6)
            b.append(rect(x + k * 6, y + h - hh, 6, hh, P["leaf"]))
    else:
        for k, (sx, sy) in enumerate(((14, 18), (52, 40), (30, 78), (58, 14), (112, 62), (140, 96), (62, 104), (156, 20))):
            if sx < w - 6 and sy < h - 6:
                b.append(rect(x + sx, y + sy, 3, 3, P["ink"], f' class="tw" style="animation-delay:{k * 0.6:.1f}s"'))
        b.append(sprite(["..mmm.", ".mmm..", "mmm...", "mmm...", ".mmm..", "..mmm."], x + w - 44, y + 16, u, {"m": P["sun"]}))
    b += [rect(x + w // 2 - 3, y, 6, h, P["wood"]), rect(x, y + h // 2 - 3, w, 6, P["wood"])]
    return "".join(b)

def monitor(x, y, w, h):
    """FitPoseAI at work. x, y is the bottom left of the foot."""
    top = y - h - 14
    b = [rect(x, top, w, h, P["case"]), rect(x + 6, top + 6, w - 12, h - 12, "#1B1F2E"),
         rect(x + w // 2 - 9, y - 14, 18, 10, P["case"]), rect(x + w // 2 - 30, y - 4, 60, 4, P["case2"])]
    b.append(squatter(x + 28, y - 30, 2, SCREEN_INK, "#F2C14E"))
    for cls, knee in (("up", STAND), ("down", SQUAT)):
        b.append(f'<g class="{cls}">{text("KNEE", x + 80, top + 24, 2, "#A7A3BA")}{text(str(knee_angle(knee)), x + 80, top + 46, 2, SCREEN_INK)}</g>')
    return "".join(b)

def mug(x, y, u=4):
    steam = "".join(rect(x + dx * u, y - dy * u, u, u, P["line"]) for dx, dy in ((2, 10), (3, 12), (2, 14)))
    return sprite(["mmmmmm..", "mmmmmmm.", "mmmmm.m.", "mmmmmmm.", "mmmmmm..", ".mmmm..."], x, y - 6 * u, u, {"m": P["pink"]}) + f'<g class="steam">{steam}</g>'

def banner(n, phone):
    W, H, desk = (340, 354, 298) if phone else (846, 330, 262)
    b = [rect(0, 0, W, H, P["night2"])]
    for i in range(3, W // 4 - 2, 9):   # a few darker pixels so the wall is not flat
        for j in range(3, desk // 4 - 2, 6):
            if (i * 7 + j * 13) % 11 == 0:
                b.append(rect(i * 4, j * 4, 4, 4, P["wall"]))
    if phone:
        b += [bold("NAUSHAD", 20, 22, 5, P["ink"]), bold("SIDDIQUI", 20, 76, 5, P["ink"]),
              text("MACHINE LEARNING", 20, 134, 2, P["dim"]), text("AND COMPUTER VISION", 20, 154, 2, P["dim"])]
    else:
        b += [window(660, 34, 150, 124), bold("NAUSHAD SIDDIQUI", 36, 34, 5, P["ink"]),
              text("MACHINE LEARNING, COMPUTER VISION, FULL STACK", 36, 94, 2, P["dim"])]
    b += [rect(0, desk, W, 8, P["wood"]), rect(0, desk + 8, W, H - desk - 8, P["wood2"])]
    if phone:
        b += [monitor(18, desk, 144, 98), helix_v(196, desk, 3, rows=27)]
        px, u = 246, 6
    else:
        b += [monitor(36, desk, 152, 104), id_card(212, desk - 68, 4), helix_v(360, desk, 4, rows=27), pair(416, desk - 60, 4), carton(572, desk, 4), carton(578, desk - 32, 3), mug(638, desk)]
        px, u = 704, 7
    b += [pot(px, desk, u), f'<g class="sway" style="transform-origin:{px + 4.5 * u}px {desk - 5 * u}px">{plant(stage_of(n), px + 4 * u, desk - 5 * u, u)}</g>']
    if phone:
        b.append(text("THE PLANT RUNS ON COMMITS", 20, desk + 26, 2, P["desk_ink"]))
    else:
        b += [text("SIX THINGS ON THIS DESK ARE PROJECTS. THE MUG IS COFFEE.", 36, desk + 20, 2, P["desk_ink"]),
              text(f"THE PLANT GROWS WITH MY COMMITS. LAST 30 DAYS: {n}", 36, desk + 42, 2, P["desk_ink"])]
    css = (SQUAT_CSS + ".tw{animation:tw 5s steps(1) infinite}@keyframes tw{0%{opacity:1}60%{opacity:.3}75%{opacity:1}}"
           ".sway{animation:sw 5s ease-in-out infinite}@keyframes sw{0%,100%{transform:rotate(-1.2deg)}50%{transform:rotate(1.2deg)}}"
           ".steam{animation:st 3s steps(4) infinite}@keyframes st{0%{transform:translateY(3px);opacity:.9}100%{transform:translateY(-6px);opacity:.1}}")
    return svg(W, H, "".join(b), f"Naushad Siddiqui. A pixel-art desk with one object per project and a plant that grows with GitHub activity: {n} contributions in the last 30 days.", css)

if __name__ == "__main__":
    n = last_30_days(sys.argv[1])
    for suffix, phone in variants():
        save(sys.argv[2], "banner" + suffix, banner(n, phone))

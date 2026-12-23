"""The six projects as objects. The banner puts them on the desk and the tiles show them close up.
Each function draws from its bottom-left or centre and takes u, the size of one pixel."""
import math, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from px import PAL as P, rect, sprite

# A person seen from the side, feet at (0, 0), y up. Joints as a pose estimator finds them.
STAND = {"toe": (5, 0), "ankle": (0, 0), "knee": (0, 9), "hip": (0, 18), "shoulder": (0, 29), "elbow": (3, 23), "wrist": (8, 20), "head": (1, 35)}
SQUAT = {"toe": (5, 0), "ankle": (0, 0), "knee": (3, 9), "hip": (-6, 12), "shoulder": (0, 22), "elbow": (6, 21), "wrist": (12, 22), "head": (3, 28)}
BONES = [("toe", "ankle"), ("ankle", "knee"), ("knee", "hip"), ("hip", "shoulder"), ("shoulder", "elbow"), ("elbow", "wrist")]

def knee_angle(pose):
    """The angle the picture really shows, by the cosine rule FitPoseAI uses."""
    (hx, hy), (kx, ky), (ax, ay) = pose["hip"], pose["knee"], pose["ankle"]
    a, b = (hx - kx, hy - ky), (ax - kx, ay - ky)
    return round(math.degrees(math.acos((a[0] * b[0] + a[1] * b[1]) / (math.hypot(*a) * math.hypot(*b)))))

def body(pose, x, y, u, limb, joint):
    """Limbs as pixel lines, joints as brighter squares on top."""
    cells = set()
    for a, b in BONES:
        (x0, y0), (x1, y1) = pose[a], pose[b]
        n = max(abs(x1 - x0), abs(y1 - y0))
        for k in range(n + 1):
            cx, cy = round(x0 + (x1 - x0) * k / n), round(y0 + (y1 - y0) * k / n)
            cells |= {(cx, cy), (cx + 1, cy), (cx, cy + 1), (cx + 1, cy + 1)}
    out = [rect(x + cx * u, y - (cy + 1) * u, u, u, limb) for cx, cy in sorted(cells)]
    hx, hy = pose["head"]
    out.append(sprite([".aaa.", "aaaaa", "aaaaa", "aaaaa", ".aaa."], x + (hx - 2) * u, y - (hy + 3) * u, u, {"a": limb}))
    out += [rect(x + jx * u, y - (jy + 2) * u, 2 * u, 2 * u, joint) for n, (jx, jy) in pose.items() if n not in ("head", "toe")]
    return "".join(out)

def squatter(x, y, u, limb, joint):
    """Stands, then squats. Both poses are in the file and CSS swaps them; still, it shows the squat."""
    return f'<g class="up">{body(STAND, x, y, u, limb, joint)}</g><g class="down">{body(SQUAT, x, y, u, limb, joint)}</g>'

SQUAT_CSS = (".up{opacity:0;animation:up 3.2s steps(1) infinite}.down{animation:dn 3.2s steps(1) infinite}"
             "@keyframes up{0%{opacity:1}50%,100%{opacity:0}}@keyframes dn{0%{opacity:0}50%,100%{opacity:1}}")

def id_card(x, y, u):
    """An identity card, 26 x 17 pixels, with its fields boxed as found."""
    b = [rect(x, y, 26 * u, 17 * u, P["line"]), rect(x + u, y + u, 24 * u, 15 * u, P["card"])]
    b.append(sprite(["..aaa..", ".aaaaa.", ".aaaaa.", "..aaa..", ".......", ".aaaaa.", "aaaaaaa", "aaaaaaa"], x + 2 * u, y + 5 * u, u, {"a": P["line"]}))
    b.append(rect(x + 2 * u, y + 2 * u, 22 * u, 2 * u, P["blue"]))
    for k, w in enumerate((12, 9, 11)):
        yy = y + (6 + k * 3) * u
        b.append(rect(x + 11 * u, yy, w * u, u, "#4A5068"))
        b.append(f'<rect x="{x + 10.5*u}" y="{yy - 0.75*u}" width="{(w + 1)*u}" height="{2.5*u}" fill="none" stroke="#2C9A5B" stroke-width="{max(1, u // 2)}"/>')
    return "".join(b)

def helix_v(x, y, u, rows=26, r=6):
    """A double helix standing on a base. x is the centre, y the bottom."""
    b = [rect(x - 8 * u, y - 2 * u, 17 * u, 2 * u, P["wood"]), rect(x - 6 * u, y - 3 * u, 13 * u, u, P["wood"])]
    front = []
    for k in range(rows):
        a = k * 2 * math.pi / 17
        yy = y - (5 + k) * u
        p, q = round(r * math.sin(a)), round(-r * math.sin(a))
        if k % 3 == 1 and abs(p - q) > 4:
            b.append(rect(x + (min(p, q) + 1) * u, yy, (abs(p - q) - 1) * u, u, P["leaf"]))
        near, far = (p, q) if math.cos(a) > 0 else (q, p)
        near_c, far_c = (P["ink"], P["pink"]) if math.cos(a) > 0 else (P["pink"], P["ink"])
        b.append(rect(x + far * u, yy, 2 * u, u, far_c, ' opacity=".6"'))
        front.append(rect(x + near * u, yy, 2 * u, u, near_c))
    return "".join(b + front)

def globe(x, y, u, up=True):
    """A qubit as a snow globe, 13 x 15 pixels: a sphere with its state as an arrow. x, y is the top left."""
    ring = ["....bbbbb....", "..bb.....bb..", ".b.........b.", ".b.........b.", "b...........b", "b...........b", "b.ddddddddd.b",
            "b...........b", "b...........b", ".b.........b.", ".b.........b.", "..bb.....bb..", "....bbbbb...."]
    arrow = ["..a..", ".aaa.", "a.a.a", "..a..", "..a.."]
    b = sprite(ring, x, y, u, {"b": P["blue"], "d": P["line"]})
    b += sprite(arrow if up else arrow[::-1], x + 4 * u, y + (1.5 if up else 6.5) * u, u, {"a": P["amber"]})
    return b + rect(x + 3 * u, y + 13 * u, 7 * u, u, P["wood"]) + rect(x + 2 * u, y + 14 * u, 9 * u, u, P["wood"])

def pair(x, y, u, gap=8):
    """Two globes joined by a dotted line, pointing the same way."""
    step = (13 + gap) * u
    dots = "".join(rect(x + (13 + k) * u, y + 6 * u, u, u, P["line"]) for k in range(1, gap - 1, 2))
    return globe(x, y, u) + dots + globe(x + step, y, u)

def carton(x, y, u):
    """A cardboard box, 10 x 8 pixels. x, y is the bottom left."""
    rows = ["bbbbttbbbb", "bbbbttbbbb", "bbbbttbbbb", "bbbbbbbbbb", "bwwwbbbbbb", "bwwwbbbbbb", "bbbbbbbbbb", "dddddddddd"]
    return sprite(rows, x, y - 8 * u, u, {"b": "#C08A52", "t": "#E8CFA0", "w": "#F5EEDF", "d": "#8E6236"})

def pot(x, y, u):
    """9 x 5 pixels. x, y is the bottom left."""
    return sprite(["sssssssss", "ppppppppp", ".ppppppp.", ".ppppppp.", "..ppppp.."], x, y - 5 * u, u, {"s": P["soil"], "p": P["pot"]})

def plant(stage, x, y, u):
    """stage 0 to 5: a taller stem with more leaves, and a flower at 5. x, y is where the stem leaves the soil."""
    h = (1, 4, 7, 10, 13, 16)[stage]
    b = [rect(x, y - h * u, u, h * u, P["leaf2"])]
    for k in range(2, h - 1, 3):
        left = (k // 3) % 2 == 0
        rows = ["aa..", "aaa.", ".aaa"] if left else [".aa", "aaa", "aa."]
        b.append(sprite(rows, x - 4 * u if left else x + u, y - (k + 2) * u, u, {"a": P["leaf"]}))
    if stage == 5:
        b.append(sprite([".p.p.", "ppppp", ".pyp.", "ppppp", ".p.p."], x - 2 * u, y - (h + 4) * u, u, {"p": P["pink"], "y": P["sun"]}))
    elif stage:
        b.append(sprite([".a.", "aaa"], x - u, y - (h + 2) * u, u, {"a": P["leaf"]}))
    return "".join(b)

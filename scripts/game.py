"""DNA chain, pixel edition. Each visitor's sequence is aligned (Needleman-Wunsch) against the previous visitor's.
Run by .github/workflows/align.yml. Untrusted input arrives only through env vars TITLE and LOGIN.
Writes game/state.json, assets/game*.svg and /tmp/comment.md."""
import json, math, os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
from px import PAL as P, rect, save, svg, text, text_w, variants

ROOT = os.path.join(os.path.dirname(__file__), "..")
STATE = os.path.join(ROOT, "game", "state.json")

def nw(a, b):
    n, m = len(a), len(b)
    s = [[0] * (m + 1) for _ in range(n + 1)]
    for i in range(n + 1): s[i][0] = -i
    for j in range(m + 1): s[0][j] = -j
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            s[i][j] = max(s[i-1][j-1] + (1 if a[i-1] == b[j-1] else -1), s[i-1][j] - 1, s[i][j-1] - 1)
    i, j, A, B = n, m, "", ""
    while i > 0 or j > 0:
        if i > 0 and j > 0 and s[i][j] == s[i-1][j-1] + (1 if a[i-1] == b[j-1] else -1):
            A, B, i, j = a[i-1] + A, b[j-1] + B, i - 1, j - 1
        elif i > 0 and s[i][j] == s[i-1][j] - 1:
            A, B, i = a[i-1] + A, "-" + B, i - 1
        else:
            A, B, j = "-" + A, b[j-1] + B, j - 1
    return A, B, s[n][m]

def strands(x0, x1, cy, r, turn=128):
    """A plain double helix between two x positions, for the ends of the board."""
    g, front, u = [], [], 4
    for k, x in enumerate(range(int(x0), int(x1), 2 * u)):
        a = (x - x0) * 2 * math.pi / turn
        p, q = (round((cy + s * r * math.sin(a)) / u) * u for s in (1, -1))
        if k % 2 and abs(p - q) > 4 * u:
            g.append(rect(x + 2, min(p, q) + 2 * u, u, abs(p - q) - 2 * u, P["wall"]))
        near, far = (p, q) if math.cos(a) > 0 else (q, p)
        cn, cf = (P["ink"], P["pink"]) if math.cos(a) > 0 else (P["pink"], P["ink"])
        g.append(rect(x, far, 2 * u, 2 * u, cf, ' opacity=".45"'))
        front.append(rect(x, near, 2 * u, 2 * u, cn))
    return "".join(g + front)

def clip(name, n):
    return name if len(name) <= n else name[:n - 1] + "."

def draw(A, B, score, cur, prev, plays, phone):
    """The strand opens in the middle to show the letters. Long alignments shrink, then wrap."""
    W, pad = (340, 16) if phone else (846, 100)
    room = W - 2 * pad
    ps = next((p for p in (5, 4, 3, 2) if 7 * p * len(A) - 2 * p <= room), 2)
    step = 7 * ps
    per = min(len(A), (room + 2 * ps) // step)
    rows = [(A[k:k + per], B[k:k + per]) for k in range(0, len(A), per)]
    rung = 26 if len(rows) == 1 else 14
    row_h = 14 * ps + rung + 8
    top = 52
    H = top + len(rows) * (row_h + 14) + 34
    g = [rect(0, 0, W, H, P["night2"])]
    n = 10 if phone else 28
    head = f"{clip(prev, n)} VS {clip(cur, n)}" if plays else "THE FIRST MOVE IS OPEN"
    g.append(text(head, (W - text_w(head, 2)) // 2, 20, 2, P["dim"]))
    for r, (a, b) in enumerate(rows):
        x0, y = (W - (step * len(a) - 2 * ps)) // 2, top + r * (row_h + 14)
        for k, (p, q) in enumerate(zip(a, b)):
            x = x0 + k * step
            g.append(text(p, x, y, ps, P["ink"]) + text(q, x, y + 7 * ps + rung + 8, ps, P["ink"]))
            if p == q:
                g.append(rect(x + 2 * ps, y + 7 * ps + 4, ps, rung, P["pink"]))
    if not phone and len(rows) == 1:
        cy, edge = top + row_h // 2 - 4, (W - (step * len(A) - 2 * ps)) // 2 - 24
        g.append(strands(0, edge - edge % 8, cy, 40))
        g.append(f'<g transform="translate({W} 0) scale(-1 1)">{strands(0, edge - edge % 8, cy, 40)}</g>')
    foot = f"SCORE {score:+d}. " + (f"{plays} PLAYED" if plays else "YOUR TURN")
    g.append(text(foot, (W - text_w(foot, 2)) // 2, H - 32, 2, P["amber"]))
    return svg(W, H, "".join(g), f"Latest DNA chain move: {A} lined up with {B}, score {score}")

def redraw(A, B, score, cur, prev, plays):
    for suffix, phone in variants():
        save(os.path.join(ROOT, "assets"), "game" + suffix, draw(A, B, score, cur, prev, plays, phone))

def main():
    title, login = os.environ.get("TITLE", ""), os.environ.get("LOGIN", "")
    m = re.fullmatch(r"\s*align:\s*([ACGTacgt]{4,24})\s*", title)
    if not m or not re.fullmatch(r"[A-Za-z0-9-]{1,39}", login):
        open("/tmp/comment.md", "w").write("That didn't parse. Use a title like `align: GATTACA` (4 to 24 letters, only A, C, G, T).")
        return 1
    seq = m.group(1).upper()
    st = json.load(open(STATE)) if os.path.exists(STATE) else {"last": "GATTACA", "by": "NDS50", "plays": 0}
    A, B, score = nw(st["last"], seq)
    plays = 0 if os.environ.get("INIT") else st["plays"] + 1
    redraw(A, B, score, login, st["by"], plays)
    json.dump({"last": seq, "by": login, "plays": plays}, open(STATE, "w"), indent=2)
    open("/tmp/comment.md", "w").write(
        f"Aligned your `{seq}` against @{st['by']}'s `{st['last']}` (match +1, mismatch -1, gap -1):\n\n"
        f"```\n{A}\n{''.join('|' if p == q else ' ' for p, q in zip(A, B))}\n{B}\n```\n\nScore **{score:+d}**. "
        "You're on the profile now, and the next visitor gets aligned against you.")
    return 0

if __name__ == "__main__":
    sys.exit(main())

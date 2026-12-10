"""DNA chain, pixel edition. Each visitor's sequence is aligned (Needleman-Wunsch) against the previous visitor's.
Run by .github/workflows/align.yml. Untrusted input arrives only through env vars TITLE and LOGIN.
Writes game/state.json, assets/game.svg and /tmp/comment.md."""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
from px import PAL as P, text, text_w, svg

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

def draw(A, B, score, cur, prev, plays):
    W, H = 1200, 240
    g = [f'<rect width="{W}" height="{H}" fill="{P["night2"]}"/>']
    head = f"{prev} VS {cur}".upper()
    g.append(text(head, (W - text_w(head, 3)) // 2, 24, 3, P["dim"]))
    ps = 5 if len(A) <= 26 else 4
    step = (5 + 2) * ps
    x0 = (W - step * len(A)) // 2
    for k, (p, q) in enumerate(zip(A, B)):
        x = x0 + k * step
        g.append(text(p, x, 70, ps, P["ink"]) + text(q, x, 150, ps, P["ink"]))
        if p == q:
            g.append(f'<rect x="{x + 2*ps}" y="{116}" width="{ps}" height="26" fill="{P["pink"]}"/>')
    foot = f"SCORE {score:+d} - " + (f"{plays} PLAYS SO FAR" if plays else "NOBODY HAS PLAYED YET")
    g.append(text(foot, (W - text_w(foot, 2)) // 2, 205, 2, P["dim"]))
    return svg(W, H, "".join(g), f"Latest DNA chain move: {A} aligned over {B}, score {score}")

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
    open(os.path.join(ROOT, "assets", "game.svg"), "w").write(draw(A, B, score, login, st["by"], plays))
    json.dump({"last": seq, "by": login, "plays": plays}, open(STATE, "w"), indent=2)
    open("/tmp/comment.md", "w").write(
        f"Aligned your `{seq}` against @{st['by']}'s `{st['last']}` (match +1, mismatch -1, gap -1):\n\n"
        f"```\n{A}\n{''.join('|' if p == q else ' ' for p, q in zip(A, B))}\n{B}\n```\n\nScore **{score:+d}**. "
        "You're on the profile now, and the next visitor gets aligned against you.")
    return 0

if __name__ == "__main__":
    sys.exit(main())

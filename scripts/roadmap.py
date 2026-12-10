"""Roadmap board drawn from issues in the profile repo (idea from implot3d).
Issues labelled roadmap + one of status:idea / status:building / status:shipped become cards;
the number on each card is its thumbs-up count, so visitors vote by reacting.
Usage: python roadmap.py issues.json out_dir   (issues.json = gh api repos/OWNER/OWNER/issues?labels=roadmap&state=all)"""
import json, sys, os
sys.path.insert(0, os.path.dirname(__file__))
from px import PAL as P, text, text_w, svg

COLS = [("status:idea", "IDEAS", P["blue"]), ("status:building", "BUILDING", P["amber"]), ("status:shipped", "SHIPPED", P["leaf"])]

def wrap(s, n):
    words, lines, cur = s.upper().split(), [], ""
    for w in words:
        if len(cur) + len(w) + 1 > n and cur: lines.append(cur); cur = w
        else: cur = (cur + " " + w).strip()
    return lines + [cur]

def draw(issues):
    W, colw, gap = 1200, 370, 30
    cards = {k: [] for k, _, _ in COLS}
    for it in issues:
        labels = {l["name"] for l in it.get("labels", [])}
        for k, _, _ in COLS:
            if k in labels:
                cards[k].append((it["title"], it.get("reactions", {}).get("+1", 0)))
    for k in cards: cards[k].sort(key=lambda t: -t[1])
    rows = max(1, max(len(v) for v in cards.values()))
    H = 90 + rows * 96 + 20
    g = [f'<rect width="{W}" height="{H}" fill="{P["night2"]}"/>']
    for ci, (k, name, col) in enumerate(COLS):
        x = 15 + ci * (colw + gap)
        g.append(f'<rect x="{x}" y="30" width="{colw}" height="5" fill="{col}"/>')
        g.append(text(name, x, 50, 3, col))
        g.append(text(str(len(cards[k])), x + colw - text_w(str(len(cards[k])), 3), 50, 3, P["dim"]))
        for r, (title, votes) in enumerate(cards[k][:4]):
            y = 90 + r * 96
            g.append(f'<rect x="{x}" y="{y}" width="{colw}" height="86" fill="{P["night"]}"/><rect x="{x}" y="{y}" width="5" height="86" fill="{col}"/>')
            for li, line in enumerate(wrap(title, 26)[:3]):
                g.append(text(line, x + 20, y + 14 + li * 20, 2, P["ink"]))
            v = f"+{votes}"
            g.append(text(v, x + colw - 16 - text_w(v, 2), y + 68, 2, col))
    return svg(W, H, "".join(g), "Roadmap: " + "; ".join(f"{n}: " + ", ".join(t for t, _ in cards[k]) for k, n, _ in COLS))

if __name__ == "__main__":
    issues = json.load(open(sys.argv[1]))
    open(os.path.join(sys.argv[2], "roadmap.svg"), "w").write(draw(issues))

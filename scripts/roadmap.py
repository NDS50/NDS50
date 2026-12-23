"""Roadmap board drawn from issues in the profile repo (idea from implot3d).
Issues labelled roadmap + one of status:idea / status:building / status:shipped become cards.
Visitors vote by reacting; a card shows its thumbs-up count once it has one.
Usage: python roadmap.py issues.json out_dir   (issues.json = gh api repos/OWNER/OWNER/issues?labels=roadmap&state=all)"""
import json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from px import PAL as P, rect, save, svg, text, text_w, variants, wrap

COLS = [("status:building", "BUILDING", "amber"), ("status:idea", "IDEAS", "blue"), ("status:shipped", "SHIPPED", "done")]
MOST = 4   # cards per column

def sort_cards(issues):
    cards = {k: [] for k, _, _ in COLS}
    for it in issues:
        labels = {l["name"] for l in it.get("labels", [])}
        for k in cards:
            if k in labels:
                cards[k].append((it["title"], it.get("reactions", {}).get("+1", 0)))
    return {k: sorted(v, key=lambda t: -t[1])[:MOST] for k, v in cards.items()}

def column(x, y, w, name, colour, cards):
    """Returns the drawing and the y where it ends."""
    g = [rect(x, y, w, 4, colour), text(name, x, y + 14, 2, colour)]
    y += 38
    for title, votes in cards:
        per = (w - 28) // 12
        lines = wrap(title, per)
        if len(lines) > 4:
            lines = lines[:3] + [lines[3][:per - 3].rstrip() + "..."]
        lines = [line[:per] for line in lines]
        h = 20 + len(lines) * 20 + (18 if votes else 0)
        g += [rect(x, y, w, h, P["night"]), rect(x, y, 4, h, colour)]
        g += [text(line, x + 16, y + 13 + k * 20, 2, P["ink"]) for k, line in enumerate(lines)]
        if votes:
            v = f"+{votes}"
            g.append(text(v, x + w - 12 - text_w(v, 2), y + h - 22, 2, colour))
        y += h + 8
    return "".join(g), y

def draw(issues, phone):
    cards = sort_cards(issues)
    W, pad, gap = (340, 16, 14) if phone else (846, 20, 22)
    colw = W - 2 * pad if phone else (W - 2 * pad - 2 * gap) // 3
    g, y, bottom = [], 20, 0
    for k, (key, name, colour) in enumerate(COLS):
        art, end = column(pad if phone else pad + k * (colw + gap), y, colw, name, P[colour], cards[key])
        g.append(art); bottom = max(bottom, end)
        if phone: y = end + gap
    H = bottom + 12
    label = "Roadmap. " + ". ".join(f"{name.capitalize()}: " + ("; ".join(t for t, _ in cards[key]) or "nothing yet") for key, name, _ in COLS)
    return svg(W, H, rect(0, 0, W, H, P["night2"]) + "".join(g), label)

if __name__ == "__main__":
    issues = json.load(open(sys.argv[1]))
    for suffix, phone in variants():
        save(sys.argv[2], "roadmap" + suffix, draw(issues, phone))

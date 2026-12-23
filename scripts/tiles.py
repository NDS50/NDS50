"""Project tiles: three to a row on a desktop, a full-width strip each on a phone. Usage: python tiles.py out_dir"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from px import PAL as P, rect, save, sprite, svg, text, text_w, variants
from things import SQUAT, SQUAT_CSS, STAND, carton, id_card, knee_angle, pair, plant, pot, squatter

W, H, STRIP = 272, 176, 38      # desktop tile and its name strip
PW, PH, ART = 340, 84, 104      # phone strip and the art at its left

def fitpose(phone):
    if phone:
        return squatter(44, 78, 2, P["glow"], P["amber"]), SQUAT_CSS
    b = squatter(66, 126, 3, P["glow"], P["amber"])
    for cls, pose, word in (("up", STAND, "STAND"), ("down", SQUAT, "SQUAT")):
        b += f'<g class="{cls}">{text(f"KNEE {knee_angle(pose)}", 146, 48, 2, P["ink"])}{text(word, 146, 72, 2, P["dim"])}</g>'
    return b, SQUAT_CSS

def mosip(phone):
    if phone:
        return id_card(13, 16, 3), ""
    lock = [".aaa.", "a...a", "a...a", "aaaaa", "aa.aa", "aaaaa"]
    b = id_card(24, 28, 5) + rect(20, 28, 138, 3, P["pink"], ' class="scan"')
    b += sprite(lock, 196, 40, 6, {"a": P["amber"]}) + text("STAYS", 182, 88, 2, P["dim"]) + text("LOCAL", 182, 106, 2, P["dim"])
    return b, ".scan{animation:sc 4s steps(17) infinite}@keyframes sc{0%{transform:translateY(0)}60%,100%{transform:translateY(82px)}}"

def dna(phone):
    pairs, px = (("GAT", "GCT"), 4) if phone else (("G-ATTACA", "GCA-TGCA"), 4)
    step, x0, y0 = 7 * px, (14 if phone else 26), (9 if phone else 18)
    b = ""
    for k, (p, q) in enumerate(zip(*pairs)):
        x, d = x0 + k * step, 0 if phone else 28
        b += text(p, x, y0, px, P["ink"]) + text(q, x, y0 + 38 + d // 2, px, P["ink"])
        if p == q:
            b += rect(x + 2 * px, y0 + 7 * px + 2, px, 6 + d // 2, P["pink"])
    return b + ("" if phone else text("5 OF 8 MATCH", 26, 112, 2, P["dim"])), ""

def quantum(phone):
    if phone:
        return pair(10, 27, 2, gap=16), ""
    return pair(34, 18, 5, gap=14) + text("BOTH 0 OR BOTH 1", (W - text_w("BOTH 0 OR BOTH 1", 2)) // 2, 108, 2, P["dim"]), ""

def plantsense(phone):
    if phone:
        return pot(30, 78, 5) + plant(2, 50, 53, 5), ""
    cloud = ["...ccc....", ".ccccccc..", "cccccccccc", ".cccccccc."]
    b = pot(38, 128, 7) + plant(2, 66, 93, 7) + sprite(cloud, 164, 18, 7, {"c": P["line"]})
    b += "".join(rect(176 + k * 13, 52 + (k % 2) * 5, 3, 9, P["blue"], f' class="rain" style="animation-delay:-{k * 0.3:.1f}s"') for k in range(5))
    b += text("RAIN SOON", 146, 84, 2, P["ink"]) + text("SKIP", 146, 106, 2, P["amber"])
    return b, ".rain{animation:r 1.5s linear infinite}@keyframes r{0%{transform:translateY(-3px);opacity:1}100%{transform:translateY(14px);opacity:0}}"

def stock(phone):
    """Three stacks on a shelf, the last one nearly gone."""
    x, y, u, gap, stacks = (14, 70, 2, 28, (3, 2, 1)) if phone else (24, 112, 3, 40, (3, 2, 1))
    b = "".join(carton(x + k * gap, y - n * 8 * u, u) for k, tall in enumerate(stacks) for n in range(tall))
    b += rect(x - 4, y, 2 * gap + 10 * u + 8, 5, P["wood"])
    return b + ("" if phone else text("1 LEFT", 162, 62, 2, P["ink"]) + text("REORDER", 162, 84, 2, P["amber"])), ""

TILES = [  # file, name, what it does (phone strip), art, description
    ("fitpose", "FITPOSEAI", "CHECKS YOUR SQUAT", fitpose, "FitPoseAI: a figure squats while its knee angle is measured"),
    ("mosip", "MOSIP DECODE", "READS ID CARDS", mosip, "MOSIP Decode: an ID card is scanned and its fields are found, on the local machine"),
    ("dna", "DNA ALIGNER", "LINES UP STRANDS", dna, "DNA Sequence Aligner: GATTACA lined up with GCATGCA"),
    ("quantum", "QUANTUM", "TESTS QUBIT PAIRS", quantum, "Entanglement to VQE: two entangled qubits that point the same way"),
    ("plant", "PLANTSENSE", "WATERS ON TIME", plantsense, "PlantSense: rain is coming, so it skips watering"),
    ("stock", "INVENTORY", "FLAGS LOW STOCK", stock, "Inventory Manager: three stacks of boxes, and the shortest needs a reorder"),
]

def tile(name, does, art, label, phone):
    body, css = art(phone)
    if phone:
        b = [rect(0, 0, PW, PH, P["night2"]), rect(0, 0, ART, PH, P["night"]), body,
             text(name, ART + 16, 22, 2, P["ink"]), text(does, ART + 16, 48, 2, P["dim"])]
        return svg(PW, PH, "".join(b), label, css)
    go = "TRY >"
    b = [rect(0, 0, W, H, P["night2"]), body, rect(0, H - STRIP, W, STRIP, P["night"]),
         text(name, 14, H - 26, 2, P["ink"]), text(go, W - 14 - text_w(go, 2), H - 26, 2, P["amber"])]
    return svg(W, H, "".join(b), label, css)

if __name__ == "__main__":
    for suffix, phone in variants():
        for file, name, does, art, label in TILES:
            save(sys.argv[1], f"tile-{file}{suffix}", tile(name, does, art, label, phone))

"""Pixel tiles for each project, in the style of a demo-GIF gallery, but animated SVG."""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from px import PAL as P, text, text_w, sprite, svg

W, H, u = 400, 280, 5
def frame(name, status, body, label, style=""):
    b = [f'<rect width="{W}" height="{H}" fill="{P["night2"]}"/>', body,
         f'<rect y="{H-50}" width="{W}" height="50" fill="{P["night"]}"/>',
         text(name, 18, H - 36, 3, P["ink"]),
         text(status, W - 18 - text_w(status, 2), H - 32, 2, P["dim"])]
    return svg(W, H, "".join(b), label, style)

def fitpose():
    stand = ["..hh..", "..hh..", "bbbbbb", "..bb..", "..bb..", "..bb..", "..bb..", ".l..l.", ".l..l.", ".l..l.", ".l..l.", "ll..ll"]
    squat = ["......", "......", "......", "..hh..", "..hh..", "bbbbbb", "..bb..", "..bb..", ".lllll", ".l...l", ".l...l", "ll..ll"]
    c = {"h": P["ink"], "b": P["ink"], "l": P["ink"]}
    body = (f'<g class="f1">{sprite(stand, 90, 60, 12, c)}</g><g class="f2">{sprite(squat, 90, 60, 12, {"h": P["ink"], "b": P["ink"], "l": P["glow"]})}</g>'
            + f'<g class="f1">{text("KNEE 172", 230, 90, 3, P["dim"])}</g><g class="f2">{text("KNEE 88", 230, 90, 3, P["glow"])}</g>'
            + text("LSTM:", 230, 140, 3, P["dim"]) + f'<g class="f2">{text("FORM OK", 230, 165, 3, P["glow"])}</g><g class="f1">{text("...", 230, 165, 3, P["dim"])}</g>')
    st = ".f1{animation:a 2.4s steps(1) infinite}.f2{opacity:0;animation:b 2.4s steps(1) infinite}@keyframes a{50%{opacity:0}}@keyframes b{50%{opacity:1}}"
    return frame("FITPOSEAI", "81% UNSEEN", body, "FitPoseAI: a pixel figure squats; the model checks knee angle and form", st)

def mosip():
    card = ["kkkkkkkkkkkkkkkkkkkkkkkkkk"] + ["k" + "w" * 24 + "k"] * 14 + ["kkkkkkkkkkkkkkkkkkkkkkkkkk"]
    body = sprite(card, 60, 50, 8, {"k": P["dim"], "w": P["ink"]})
    body += f'<rect x="84" y="74" width="48" height="64" fill="{P["dim"]}"/>'
    for k, wdt in enumerate([96, 72, 110, 60]):
        body += f'<rect x="150" y="{78+k*18}" width="{wdt}" height="8" fill="{P["dim"]}"/>'
        body += f'<rect x="146" y="{74+k*18}" width="{wdt+8}" height="16" fill="none" stroke="{P["glow"]}" stroke-width="2" class="hit" style="animation-delay:{0.4+k*0.35:.2f}s"/>'
    body += f'<rect x="56" y="50" width="216" height="6" fill="{P["pink"]}" class="scan"/>'
    lock = [".aaa.", "a...a", "a...a", "aaaaa", "aa.aa", "aaaaa"]
    body += sprite(lock, 320, 90, 8, {"a": P["amber"]}) + text("NO NET", 300, 150, 2, P["amber"])
    st = (".scan{animation:sc 3s steps(16) infinite}@keyframes sc{to{transform:translateY(128px)}}"
          ".hit{opacity:0;animation:h 3s steps(1) infinite}@keyframes h{60%{opacity:1}}")
    return frame("MOSIP DECODE", "STABLE", body, "MOSIP Decode: an ID card is scanned and its fields are matched, offline", st)

def dna():
    A, B = "G-ATTACA", "GCA-TGCA"
    b = ""
    for k, (p, q) in enumerate(zip(A, B)):
        x = 60 + k * 36
        b += text(p, x, 60, 5, P["ink"]) + text(q, x, 150, 5, P["ink"])
        if p == q:
            b += f'<rect x="{x+10}" y="{104}" width="5" height="36" fill="{P["pink"]}" class="m" style="animation-delay:{k*0.25:.2f}s"/>'
    b += text("SCORE +2", 60, 205, 2, P["dim"])
    st = ".m{opacity:0;animation:m 4s steps(1) infinite}@keyframes m{20%,90%{opacity:1}}"
    return frame("DNA ALIGNER", "DONE", b, "DNA Sequence Aligner: GATTACA aligned with GCATGCA by Needleman-Wunsch", st)

def quantum():
    q = [".bbbb.", "b....b", "b....b", "b....b", "b....b", ".bbbb."]
    b = sprite(q, 70, 60, 10, {"b": P["blue"]}) + sprite(q, 270, 60, 10, {"b": P["blue"]})
    b += f'<g class="e"><rect x="95" y="85" width="10" height="10" fill="{P["amber"]}"/><rect x="295" y="85" width="10" height="10" fill="{P["amber"]}"/></g>'
    b += f'<g class="e2"><rect x="95" y="105" width="10" height="10" fill="{P["pink"]}"/><rect x="295" y="105" width="10" height="10" fill="{P["pink"]}"/></g>'
    for x in range(140, 265, 15):
        b += f'<rect x="{x}" y="88" width="8" height="4" fill="{P["dim"]}"/>'
    b += text("|00>+|11>", 110, 160, 4, P["ink"]) + text("ALWAYS MATCH. MOSTLY.", 76, 205, 2, P["dim"])
    st = ".e{animation:e 1.6s steps(1) infinite}.e2{opacity:0;animation:f 1.6s steps(1) infinite}@keyframes e{50%{opacity:0}}@keyframes f{50%{opacity:1}}"
    return frame("QUANTUM", "DONE", b, "Entangled qubits: both always measure the same, 00 or 11", st)

def plantsense():
    cloud = ["...ccc....", ".ccccccc..", "cccccccccc", ".cccccccc."]
    b = sprite(cloud, 220, 40, 10, {"c": P["dim"]})
    for k in range(5):
        b += f'<rect x="{235+k*16}" y="90" width="4" height="12" fill="{P["blue"]}" class="r" style="animation-delay:{k*0.2:.1f}s"/>'
    pot = ["sssssss", "ppppppp", ".ppppp.", ".ppppp.", "..ppp.."]
    b += sprite(pot, 70, 160, 10, {"s": P["soil"], "p": P["pot"]})
    leaves = ["..l..", ".lll.", "l.l.l", "..l..", "..l.."]
    b += sprite(leaves, 80, 110, 10, {"l": P["leaf"]})
    b += text("SKIP", 230, 150, 4, P["amber"]) + text("RAIN IN 2H", 230, 185, 2, P["dim"])
    st = ".r{animation:r 1s linear infinite}@keyframes r{from{transform:translateY(0);opacity:1}to{transform:translateY(40px);opacity:0}}"
    return frame("PLANTSENSE", "PROTOTYPE", b, "PlantSense: rain is forecast, so it skips watering", st)

if __name__ == "__main__":
    out = sys.argv[1]
    for n, f in (("fitpose", fitpose), ("mosip", mosip), ("dna", dna), ("quantum", quantum), ("plant", plantsense)):
        open(os.path.join(out, f"tile-{n}.svg"), "w").write(f())

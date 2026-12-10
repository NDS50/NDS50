"""Pixel footer: one exit."""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from px import PAL as P, text, text_w, svg
W, H = 1200, 150
a = "THANKS FOR READING."
b = "PRESS START TO SAY HI"
g = [f'<rect width="{W}" height="{H}" fill="{P["night2"]}"/>',
     text(a, (W - text_w(a, 4)) // 2, 34, 4, P["ink"]),
     f'<g class="bl">{text(">", (W - text_w(b, 3)) // 2 - 30, 94, 3, P["amber"])}</g>',
     text(b, (W - text_w(b, 3)) // 2, 94, 3, P["amber"])]
open(os.path.join(sys.argv[1], "footer.svg"), "w").write(svg(W, H, "".join(g), "Thanks for reading. Press start to say hi.", ".bl{animation:blink 1s steps(1) infinite}@keyframes blink{50%{opacity:0}}"))

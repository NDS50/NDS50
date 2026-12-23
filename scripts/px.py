"""Pixel kit: palettes, two hand-drawn fonts, sprite helpers. Everything is <rect>s, so no web fonts.
Art is drawn at the size GitHub shows it (846 px column, about 340 px on a phone) so pixels stay sharp."""
import html, os

NIGHT = {
    "night": "#1B1F2E", "night2": "#242A3D", "wall": "#2E3550", "ink": "#EDE6D3", "dim": "#A7A3BA",
    "leaf": "#7FB069", "leaf2": "#4F7F45", "soil": "#7A4B32", "pot": "#C0703F", "amber": "#F2C14E",
    "pink": "#E2708F", "blue": "#6C9BEF", "wood": "#5A3D2B", "wood2": "#432D20", "screen": "#16302A",
    "glow": "#9FE3B0", "red": "#E0574B", "white": "#FFFFFF",
    "sky": "#1B1F2E", "sun": "#F2C14E", "case": "#3A3F55", "case2": "#4A5068", "desk_ink": "#D9C7AE", "card": "#EDE6D3", "line": "#8E8AA0", "done": "#7FB069",
}
DAY = {
    "night": "#E9DEC6", "night2": "#F5EEDF", "wall": "#EADFC8", "ink": "#2B2F45", "dim": "#665F74",
    "leaf": "#5F9A48", "leaf2": "#3F6F36", "soil": "#6B4029", "pot": "#C0703F", "amber": "#855200",
    "pink": "#B93A60", "blue": "#2F62C4", "wood": "#A8754A", "wood2": "#7A5033", "screen": "#16302A",
    "glow": "#2C7148", "red": "#B93A2E", "white": "#FFFFFF",
    "sky": "#A9D6F2", "sun": "#F6B93B", "case": "#4A5068", "case2": "#6A708A", "desk_ink": "#FBF1DD", "card": "#FFFFFF", "line": "#9A93A6", "done": "#3F6F36",
}
PAL = dict(NIGHT)
SCREEN_INK = "#9FE3B0"   # text on the monitor, which stays dark in both themes

def variants():
    """Yield (suffix, phone) for the four files each picture needs, with PAL set to match.
    name.svg is night on a desktop, then -phone, -day and -day-phone."""
    for pal, day in ((NIGHT, ""), (DAY, "-day")):
        PAL.update(pal)
        for phone in (False, True):
            yield day + ("-phone" if phone else ""), phone
    PAL.update(NIGHT)

def save(out, name, content):
    with open(os.path.join(out, name + ".svg"), "w") as f:
        f.write(content)

# Heavy display letters, only the ones in the name.
BOLD = {
"N":"1100011 1110011 1111011 1111111 1101111 1100111 1100011 1100011 1100011",
"A":"0111110 1111111 1100011 1100011 1111111 1111111 1100011 1100011 1100011",
"U":"1100011 1100011 1100011 1100011 1100011 1100011 1100011 1111111 0111110",
"S":"0111111 1111111 1100000 1111110 0111111 0000011 0000011 1111111 1111110",
"H":"1100011 1100011 1100011 1111111 1111111 1100011 1100011 1100011 1100011",
"D":"1111100 1111110 1100111 1100011 1100011 1100011 1100111 1111110 1111100",
"I":"1111 1111 0110 0110 0110 0110 0110 1111 1111",
"Q":"0111110 1111111 1100011 1100011 1100011 1101011 1101111 1111110 0111011",
" ":"0000 0000 0000 0000 0000 0000 0000 0000 0000",
}
F = {
"A":"01110 10001 10001 11111 10001 10001 10001","B":"11110 10001 10001 11110 10001 10001 11110",
"C":"01111 10000 10000 10000 10000 10000 01111","D":"11110 10001 10001 10001 10001 10001 11110",
"E":"11111 10000 10000 11110 10000 10000 11111","F":"11111 10000 10000 11110 10000 10000 10000",
"G":"01111 10000 10000 10011 10001 10001 01111","H":"10001 10001 10001 11111 10001 10001 10001",
"I":"11111 00100 00100 00100 00100 00100 11111","J":"00111 00010 00010 00010 00010 10010 01100",
"K":"10001 10010 10100 11000 10100 10010 10001","L":"10000 10000 10000 10000 10000 10000 11111",
"M":"10001 11011 10101 10101 10001 10001 10001","N":"10001 11001 10101 10011 10001 10001 10001",
"O":"01110 10001 10001 10001 10001 10001 01110","P":"11110 10001 10001 11110 10000 10000 10000",
"Q":"01110 10001 10001 10001 10101 10010 01101","R":"11110 10001 10001 11110 10100 10010 10001",
"S":"01111 10000 10000 01110 00001 00001 11110","T":"11111 00100 00100 00100 00100 00100 00100",
"U":"10001 10001 10001 10001 10001 10001 01110","V":"10001 10001 10001 10001 10001 01010 00100",
"W":"10001 10001 10001 10101 10101 10101 01010","X":"10001 10001 01010 00100 01010 10001 10001",
"Y":"10001 10001 01010 00100 00100 00100 00100","Z":"11111 00001 00010 00100 01000 10000 11111",
"0":"01110 10011 10101 10101 11001 10001 01110","1":"00100 01100 00100 00100 00100 00100 01110",
"2":"01110 10001 00001 00110 01000 10000 11111","3":"11110 00001 00001 01110 00001 00001 11110",
"4":"00010 00110 01010 10010 11111 00010 00010","5":"11111 10000 11110 00001 00001 10001 01110",
"6":"00110 01000 10000 11110 10001 10001 01110","7":"11111 00001 00010 00100 01000 01000 01000",
"8":"01110 10001 10001 01110 10001 10001 01110","9":"01110 10001 10001 01111 00001 00010 01100",
" ":"00000 00000 00000 00000 00000 00000 00000",".":"00000 00000 00000 00000 00000 01100 01100",
",":"00000 00000 00000 00000 01100 00100 01000","-":"00000 00000 00000 01110 00000 00000 00000",
"/":"00001 00010 00010 00100 01000 01000 10000",":":"00000 01100 01100 00000 01100 01100 00000",
"!":"00100 00100 00100 00100 00100 00000 00100","?":"01110 10001 00001 00110 00100 00000 00100",
"'":"00100 00100 01000 00000 00000 00000 00000","%":"11001 11010 00010 00100 01000 01011 10011",
"+":"00000 00100 00100 11111 00100 00100 00000","(":"00010 00100 01000 01000 01000 00100 00010",
")":"01000 00100 00010 00010 00010 00100 01000",">":"01000 00100 00010 00001 00010 00100 01000",
"|":"00100 00100 00100 00100 00100 00100 00100","#":"01010 11111 01010 01010 11111 01010 00000",
"&":"01100 10010 10100 01000 10101 10010 01101","$":"00100 01111 10100 01110 00101 11110 00100","=":"00000 00000 11111 00000 11111 00000 00000",
"<":"00010 00100 01000 10000 01000 00100 00010",'"':"01010 01010 01010 00000 00000 00000 00000","_":"00000 00000 00000 00000 00000 00000 11111",
";":"00000 01100 01100 00000 01100 00100 01000","*":"00000 10101 01110 11111 01110 10101 00000","@":"01110 10001 10111 10101 10111 10000 01110",
}
def text_w(s, s_px=1, gap=1):
    return len(s) * (5 + gap) * s_px - gap * s_px

def text(s, x, y, px, color, gap=1, cls=""):
    """Pixel text; x,y = top-left; px = size of one font pixel."""
    out = []
    c = f' class="{cls}"' if cls else ""
    for k, ch in enumerate(s.upper().replace("\u2019", "'")):
        rows = F.get(ch, F["?"]).split()
        ox = x + k * (5 + gap) * px
        for r, row in enumerate(rows):
            run = None
            for col, bit in enumerate(row + "0"):
                if bit == "1" and run is None: run = col
                if bit != "1" and run is not None:
                    out.append(f'<rect x="{ox+run*px}" y="{y+r*px}" width="{(col-run)*px}" height="{px}"/>')
                    run = None
    return f'<g fill="{color}"{c}>' + "".join(out) + "</g>"

def bold(s, x, y, px, color):
    """The display face. Letters have their own widths, one empty column apart."""
    out = []
    for ch in s:
        rows = BOLD[ch].split()
        out.append(sprite([r.replace("0", ".") for r in rows], x, y, px, {"1": color}))
        x += (len(rows[0]) + 1) * px
    return "".join(out)

def rect(x, y, w, h, fill, extra=""):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}"{extra}/>'

def wrap(s, n):
    lines, cur = [], ""
    for w in s.split():
        if cur and len(cur) + len(w) + 1 > n:
            lines.append(cur); cur = w
        else:
            cur = (cur + " " + w).strip()
    return lines + [cur]

def sprite(rows, x, y, px, colors, extra=""):
    """rows: list of strings; each char maps to a colour key in `colors` ('.' = transparent)."""
    out = []
    for r, row in enumerate(rows):
        col = 0
        while col < len(row):
            ch = row[col]
            if ch == ".": col += 1; continue
            end = col
            while end < len(row) and row[end] == ch: end += 1
            out.append(f'<rect x="{x+col*px}" y="{y+r*px}" width="{(end-col)*px}" height="{px}" fill="{colors[ch]}"/>')
            col = end
    return f"<g{extra}>" + "".join(out) + "</g>"

def svg(w, h, body, label, style=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{html.escape(label)}" shape-rendering="crispEdges">'
            f'<style>@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}{style}</style>{body}</svg>')

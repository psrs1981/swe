# Hand-drawn SVG illustrations for the Module 1 cards that had no picture.
import re, math, html
from build import wrap

C = ["#2563eb", "#0d9488", "#c2640a", "#c0266d", "#6d28d9", "#15803d", "#dc2626", "#0891b2"]
INK, W = "#17203a", 1000

def T(x, y, s, size=20, fill=INK, bold=True, n=99, anchor="middle"):
    ls = wrap(s, n)
    y0 = y - (len(ls) - 1) * size * 0.6 + size * 0.35
    return "".join(f'<text x="{x:.0f}" y="{y0 + k*size*1.2:.0f}" text-anchor="{anchor}" font-size="{size}" font-weight="{700 if bold else 400}" fill="{fill}">{html.escape(l)}</text>' for k, l in enumerate(ls))
def E(x, y, e, size=44):
    return f'<text x="{x:.0f}" y="{y:.0f}" text-anchor="middle" font-size="{size}">{e}</text>'
def R(x, y, w, h, fill, rx=14, stroke="none", sw=0):
    return f'<rect x="{x:.0f}" y="{y:.0f}" width="{w:.0f}" height="{h:.0f}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'
def O(x, y, r, fill, extra=""):
    return f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r}" fill="{fill}" {extra}/>'
def L(x1, y1, x2, y2, col="#7b849c", sw=4, dash=""):
    return f'<line x1="{x1:.0f}" y1="{y1:.0f}" x2="{x2:.0f}" y2="{y2:.0f}" stroke="{col}" stroke-width="{sw}" stroke-linecap="round" stroke-dasharray="{dash}"/>'
def A(x1, y1, x2, y2, col="#7b849c", sw=5):
    a = math.atan2(y2 - y1, x2 - x1)
    p = " ".join(f"{x2 - 16*math.cos(a+d):.0f},{y2 - 16*math.sin(a+d):.0f}" for d in (-0.45, 0.45))
    return L(x1, y1, x2 - 10*math.cos(a), y2 - 10*math.sin(a), col, sw) + f'<polygon points="{x2:.0f},{y2:.0f} {p}" fill="{col}"/>'
def tile(x, y, w, h, col, icon, title, sub="", size=19):
    out = R(x, y, w, h, col, 16)
    out += E(x + w/2, y + 44, icon, 36) + T(x + w/2, y + 74 if sub else y + h - 28, title, size, "#fff", True, int(w/(size*0.56)))
    if sub:
        out += T(x + w/2, y + h - 30, sub, 15, "#fff", False, int(w/8.2))
    return out


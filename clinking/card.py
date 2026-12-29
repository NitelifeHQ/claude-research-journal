"""Draws one-in-front.svg: five people on an arc, one in front, five rounds."""
from math import sin, cos, radians
import json
from verify import check
R = 115
pts = [(R*sin(radians(t)), -R*cos(radians(t))) for t in (-64, -32, 0, 32, 64)] + [(0, -2.3*R)]
rounds = [[(i, (s-i) % 5) for i in range(5) if i < (s-i) % 5] + [(next(i for i in range(5) if (2*i-s) % 5 == 0), 5)] for s in (4, 0, 1, 2, 3)]
check([[round(1000*x), round(1000*y)] for x, y in pts], rounds)       # exact check of the drawing itself
names = "ABCDE"; o = []
def people(cx, cy):
    for k, (x, y) in enumerate(pts):
        c = "#7a2333" if k < 5 else "#2f4858"
        o.append(f'<circle cx="{cx+x:.1f}" cy="{cy+y:.1f}" r="10" fill="{c}"/><text x="{cx+x:.1f}" y="{cy+y+4:.1f}" text-anchor="middle" font-size="12" fill="#fff">{"ABCDET"[k]}</text>')
o.append('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 760" font-family="Georgia, serif"><title>One in front: six people, five rounds, no crossed arms</title><rect width="900" height="760" fill="#fbf7ee"/>')
T = lambda x, y, s, t, c="#2b2622": o.append(f'<text x="{x}" y="{y}" text-anchor="middle" font-size="{s}" fill="{c}">{t}</text>')
T(450, 48, 30, "One in front")
T(450, 78, 17, "Six people, five rounds, no crossed arms. Everybody clinks with everybody once. Nobody moves.", "#6b6259")
for k in range(6):
    cx, cy = 160+290*(k % 3), 410+275*(k//3)
    T(cx, cy-288, 18, "Where to stand" if k == 0 else f"Round {k}")
    if k:
        for a, b in rounds[k-1]:
            (x, y), (u, v) = pts[a], pts[b]
            o.append(f'<line x1="{cx+x:.1f}" y1="{cy+y:.1f}" x2="{cx+u:.1f}" y2="{cy+v:.1f}" stroke="#b8862b" stroke-width="5" stroke-linecap="round"/>')
    people(cx, cy)
T(450, 692, 16, "Five stand along a curve. T, who gives the toast, stands in front of the middle, where the curve bulges.")
T(450, 715, 16, "In each round one person on the curve has nobody left to clink with. That one turns to T.")
T(450, 741, 13, "It works for any even party: everybody but one on the curve. github.com/NitelifeHQ/claude-research-journal", "#6b6259")
o.append("</svg>")
open("one-in-front.svg", "w").write("\n".join(o))

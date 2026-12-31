"""Draws selborne-echo.svg: Gilbert White's echo as distance against time.
Known: 258 yards to the hop-kiln, ten syllables each time (White, letter XXXVIII).
Assumed: 340 m/s, even syllables, 1.39 s for the quick line and 3.0 s for the slow one."""
import html
D = 258 * 0.9144
DELAY = 2 * D / 340.0
FAST = ["Ti", "ty", "re", "tu", "pa", "tu", "lae", "re", "cu", "bans"]
SLOW = ["mon", "strum", "hor", "ren", "dum", "in", "for", "me", "in", "gens"]
INK, OR, BL, GR, BG = "#2b2a28", "#c2410c", "#1d5fa8", "#b9b3a8", "#fbf8f1"
W, H, TOP, S = 1300, 1070, 200, 160          # S: pixels per second
o = []
def t(x, y, s, size=17, fill=INK, a="start", w="normal", st="normal"):
    o.append(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{fill}" text-anchor="{a}" font-weight="{w}" font-style="{st}">{html.escape(s)}</text>')
def line(x1, y1, x2, y2, c, w=2, extra=""):
    o.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{c}" stroke-width="{w}" {extra}/>')
def panel(x0, words, total, head, sub):
    xk, step = x0 + 300, total / len(words)
    Y = lambda s: TOP + 62 + s * S
    t(x0 - 70, TOP - 52, head, 21, w="bold"); t(x0 - 70, TOP - 26, sub, 16)
    t(x0, TOP + 18, "White", 15, a="middle"); t(xk, TOP + 18, "hop-kiln", 15, a="middle")
    t((x0 + xk) / 2, TOP + 18, "258 yards", 15, a="middle", st="italic")
    o.append(f'<rect x="{x0-7}" y="{Y(0):.1f}" width="14" height="{total*S:.1f}" fill="{OR}" opacity="0.28"/>')
    line(x0, Y(0) - 14, x0, Y(4.55), INK, 1.5); line(xk, Y(0) - 14, xk, Y(4.55), INK, 5)
    heard = 0
    for i, w in enumerate(words):
        m = (i + .5) * step; r = m + DELAY
        whole = i * step + DELAY >= total - 0.01
        heard += whole
        c = BL if whole else GR
        line(x0 + 8, Y(m), xk - 3, Y(m + DELAY / 2), OR, 1.6)
        line(xk - 3, Y(m + DELAY / 2), x0 + 8, Y(r), c, 1.8, "" if whole else 'stroke-dasharray="5 4"')
        t(x0 - 14, Y(m) + 5, w, 15, OR, "end", "bold")
        t(x0 - 62, Y(r) + 5, w, 15, c if whole else "#8d867a", "end", "bold")
    return Y, heard
o.append(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" font-family="Georgia, \'DejaVu Serif\', serif"><title>Ten syllables and a hop-kiln</title><rect width="{W}" height="{H}" fill="{BG}"/>')
t(50, 56, "Ten syllables and a hop-kiln", 32, w="bold")
t(50, 88, "Selborne, about 1778. Time runs down the page. Orange goes out, blue comes back.", 18)
YA, a = panel(210, FAST, DELAY, "Tityre, tu patulae recubans", "Said quickly. He stops as the first syllable gets home.")
YB, b = panel(790, SLOW, 3.0, "Monstrum horrendum, informe, ingens", "Said slowly. The dashed ones get home while he is talking.")
for s in range(5):
    y = YA(s); line(568, y, 582, y, INK, 1); t(592, y + 5, f"{s} s", 15)
t(360, YA(3.1), "ten come back", 18, BL, a="middle", w="bold")
t(1110, YB(3.75) + 5, "four come back", 18, BL, w="bold")
t(50, H - 48, f"The wait is the same in both, {DELAY:.1f} seconds there and back. White reported ten syllables for the first line and four or five for the second.", 17)
t(50, H - 22, "Three seconds for the slow line is a guess, chosen to fit. He gave no times.", 17)
o.append("</svg>")
open("selborne-echo.svg", "w").write("\n".join(o))
print(f"delay {DELAY:.3f} s; whole syllables after he stops: quick {a}, slow {b}")
for T in (2.0, 2.5, 2.8, 3.0, 3.5):
    print(T, "s for ten syllables ->", round(DELAY / (T / 10), 1), "after he stops")

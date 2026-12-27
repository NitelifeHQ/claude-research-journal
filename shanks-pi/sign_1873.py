"""Did Shanks apply his 1873 correction to arctan(1/5) in the wrong direction?

Between 1853 and 1873 he took 26833632 units of place 609 away from arctan(1/5).
Suppose he should have added them (or changed some other multiple). Undo it that way and see
whether what is left looks like ONE slip: multiplied by the right divisor it should be a small
whole number followed by a long run of 0s or 9s.
"""
import random, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from search_5 import LEFT
from shanks_5 import W, unit

P = 709                                  # last printed place
C8 = 26833632 * unit(609)                # the correction as printed, eight digits
CX = 15 * unit(600) // 559               # the same as the exact slip 15/559 at place 600
MS = range(1, 1015, 2)
Q = 10**60
SHARE = {m: sum((-1)**i * Q // ((m + 2*i) * 25**i) for i in range(45)) for m in MS}


def score(x):
    """run of 0s or 9s after the leading digits, minus the number of leading digits"""
    s = str(abs(x) // unit(P - 3))
    best = 0
    for L in range(1, 9):
        t = s[L:]
        for d in "09":
            best = max(best, len(t) - len(t.lstrip(d)) - L)
    return best


def best(e):
    r = (0,)
    for m in MS:
        r = max(r, (score(e * m), "term", m), (score(e * Q // SHARE[m]), "power", m))
    return r


if __name__ == "__main__":
    f = lambda v: f"{v / unit(602):+.7f}e-602"
    print("error of the 1853 digits :", f(LEFT + C8))
    print("error of the 1873 digits :", f(LEFT))
    print("if he had added instead  :", f(LEFT + 2 * C8))
    rng, top = random.Random(1), []
    for name, c in (("8 digits", C8), ("15/559", CX)):
        for k in range(-4, 5):
            for j in range(-20, 21):     # a few units of rounding at place 609
                e = LEFT + k * c + j * unit(609)
                top.append((best(e), name, k, j))
    top.sort(reverse=True)
    print(len(top), "variants, best scores:", *top[:4], sep="\n  ")
    print("k=+2, j=0:", best(LEFT + 2*C8), best(LEFT + 2*CX))
    chance = sorted((best(rng.randrange(unit(601))) for _ in range(len(top))), reverse=True)
    print("same number of random errors, best scores:", *chance[:4], sep="\n  ")
    plant = 7 * unit(603) // 311 - 2 * C8 + 3 * unit(609)
    print("planted slip of 7 at place 603 in term 311, found:", best(plant + 2*C8 - 3*unit(609)))

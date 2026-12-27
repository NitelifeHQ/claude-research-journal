"""As pair_1873.py, but slips in TWO powers + a correction of any whole number of units at place 614."""
import math, random
from fpylll import IntegerMatrix, LLL
from sign_1873 import LEFT, MS, SHARE, Q, C8
from shanks_5 import unit

K, END, H = 614, 660, 10**13
Y = {m: SHARE[m] * unit(K) // Q * H // unit(END) for m in MS}
U = unit(K) * H // unit(END)


def scan(e):
    x, best = e * H // unit(END), (99, None)
    for i, a in enumerate(MS):
        for b in MS[i + 1:]:
            M = IntegerMatrix.from_matrix([[x, H, 0, 0, 0], [Y[a], 0, 1, 0, 0], [Y[b], 0, 0, 1, 0], [U, 0, 0, 0, 1]])
            LLL.reduction(M)
            for r in M:
                if r[1]:
                    n = math.log10(math.sqrt(sum(v * v for v in r)))
                    if n < best[0]:
                        best = (round(n, 2), (a, b), *list(r)[1:])
    return best


if __name__ == "__main__":
    rng = random.Random(3)
    plant = 9 * unit(604) * SHARE[333] // Q + 7 * unit(606) * SHARE[511] // Q - 2 * C8 + 5 * unit(665)
    for name, e in (("Shanks", LEFT), ("planted", plant), ("random", rng.randrange(unit(601)))):
        print(name, scan(e), flush=True)

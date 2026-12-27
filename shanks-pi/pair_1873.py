"""One slip in a power + anything wrong in one term + a correction of any whole number of units.

LEFT = c1*S(m1)*10^-614 + c2/m2*10^-614 + (nothing more before about place 650).
c2 is free, so any change made in whole units at or before place 614, including the 1873
correction in either direction, is swallowed by it. 257,049 pairs, one small lattice each.
"""
import math, random, sys, time
from fpylll import IntegerMatrix, LLL
from sign_1873 import LEFT, MS, SHARE, Q, C8
from shanks_5 import unit

K, END = 614, 650
H = 10**16
Y = {m: SHARE[m] * unit(K) // Q * H // unit(END) for m in MS}
Z = {m: unit(K) // m * H // unit(END) for m in MS}


def scan(e, only=None):
    x, best = e * H // unit(END), (99, None)
    for m1 in MS:
        for m2 in MS:
            M = IntegerMatrix.from_matrix([[x, H, 0, 0], [Y[m1], 0, 1000, 0], [Z[m2], 0, 0, 1]])
            LLL.reduction(M)
            for r in M:
                if r[1]:                 # uses the error itself
                    n = math.log10(math.sqrt(sum(v * v for v in r)))
                    if n < best[0]:
                        best = (round(n, 2), (m1, m2), r[1] // H, r[2] // 1000, r[3])
    return best


if __name__ == "__main__":
    t = time.time()
    rng = random.Random(2)
    plant = 9 * unit(604) * SHARE[333] // Q + 7 * unit(606) // 311 - 2 * C8 + 5 * unit(655)
    for name, e in (("Shanks", LEFT), ("planted", plant), ("random", rng.randrange(unit(601))), ("random", rng.randrange(unit(601)))):
        print(name, scan(e), f"{time.time()-t:.0f}s", flush=True)

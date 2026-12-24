"""Is the correction Shanks made to arctan(1/5) between 1853 and 1873 one simple slip?

In 1873 he wrote that the 1853 value had an error, which he had "detected quite recently" and corrected.
Only places 602 to 609 changed. This looks for one slip of the kind
    c units at some place, while dividing a power 1/5^m by m      ("term")
    c units at some place, in the power 1/5^m, passed on to later ones ("power")
with m up to 1013 and c up to 99, that gives the change to within 1 unit of place 609.
The same is then done for random 8-digit numbers, to see how often chance does as well.
"""
import numpy as np

OLD, NEW = 47839296, 21005664          # places 602 to 609 in 1853 and 1873

kinds, values = [], []
for m in range(1, 1015, 2):
    share = sum((-1) ** i / ((m + 2 * i) * 25.0**i) for i in range(12))
    for c in range(1, 100):
        if c % 10:
            for kind, v in (("term", c / m), ("power", c * share)):
                kinds.append((kind, m, c))
                values.append(v)
mantissa = np.log10(np.array(values)) % 1
v = 10 ** (mantissa + 7)               # every size, written as an 8-digit number
order = np.argsort(v)
v = v[order]


def hits(d, cmax=99):
    lo, hi = np.searchsorted(v, [d - 1, d + 1])
    return [kinds[i] for i in order[lo:hi] if kinds[i][2] <= cmax]


if __name__ == "__main__":
    d = OLD - NEW
    print("change:", d, " slips that fit:", hits(d), " 15/559 =", round(15 / 559 * 1e9, 2))
    rng = np.random.default_rng(1)
    r = rng.integers(10**7, 10**8, 100_000)
    near = rng.integers(d // 2, d * 2, 100_000)
    for cmax in (15, 99):
        print(f"chance of a fit with c up to {cmax}:",
              *(f"{np.mean([bool(hits(x, cmax)) for x in q]):.4f}" for q in (r, near)))

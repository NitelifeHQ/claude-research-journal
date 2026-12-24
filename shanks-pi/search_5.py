"""Searches for the cause of the last error in Shanks's arctan(1/5), from place 602 on.

None of them finds it. Each search also runs on a planted error, which it does find.
  python3 search_5.py copying    a copying slip in any running total, term or power (about 1 minute)
  python3 search_5.py groups     groups of terms left out, doubled or given the wrong sign (needs fpylll, cysignals)
"""
import random
import sys
from shanks_5 import A, W, arctan_inv, cut, skip, unit
from fractions import Fraction as F

big = lambda f: f.numerator * 10**W // f.denominator
T = lambda m: 10**W // (m * 5**m)
sign = lambda m: 1 if m % 4 == 1 else -1
CUT29, ZERO497 = big(cut(F(1, 29 * 5**29), 568)), big(skip(F(1, 497 * 5**497), 530, 1))
TRUE = arctan_inv(5)
SHANKS = int((str(TRUE).zfill(W)[:529] + A[529:]).ljust(W, "0"))
LEFT = SHANKS - TRUE - CUT29 - ZERO497 - unit(533)


def slips(v):
    """Digits skipped, repeated, or zeros put in, near place 602 of v."""
    v = abs(v)
    for k in range(596, 610):
        u = unit(k)
        hi, lo = divmod(v, u)
        for n in range(1, 11):
            yield ("skip", k, n), hi * u + lo * 10**n % u - v
            yield ("repeat", k, n), hi * u + hi % 10**n * (u // 10**n) + lo // 10**n - v
            yield ("zeros", k, n), hi * u + lo // 10**n - v


def matching(e, target):
    gap = abs(abs(e) - abs(target))
    return len(str(abs(target))) - len(str(gap)) if gap else 999


def candidates():
    ms = range(1, 1015, 2)
    term = {m: sign(m) * T(m) for m in ms}
    term[29] += CUT29
    term[497] += ZERO497
    for order in (list(ms), list(ms)[::-1]):
        for kind in ("all", "plus", "minus"):
            total = unit(533) if order[0] == 1 else 0
            for m in order:
                if kind == "all" or (kind == "plus") == (sign(m) == 1):
                    total += term[m]
                    for key, e in slips(total):
                        yield (f"{kind} terms from {order[0]} to {m}", key), e
    for m in ms:
        for key, e in slips(T(m)):
            yield (f"term {m}", key), e
        for key, e in slips(10**W // 5**m):
            total, q, s, n = 0, abs(e), 1, m
            while q:
                total += s * (q // n)
                q, s, n = q // 25, -s, n + 2
            yield (f"power {m}", key), total


def copying():
    random.seed(1)
    half = sum(sign(m) * T(m) for m in range(1, 601, 2)) + CUT29 + ZERO497 + unit(533)
    targets = {"Shanks": LEFT, "random": random.randrange(unit(601)),
               "planted": dict(slips(half))["skip", 602, 1] + unit(707)}
    best, n = {k: (0, None) for k in targets}, 0
    for name, e in candidates():
        n += 1
        for k, t in targets.items():
            if (s := matching(e, t)) > best[k][0]:
                best[k] = (s, name)
    print(n, "slips tried; digits matched by the best one:")
    for k, b in best.items():
        print("  ", k, b)


def groups():
    from fpylll import BKZ, LLL, IntegerMatrix
    rng = random.Random(1)
    print("size of the best combination (small means found)")
    for lo, hi, k in [(849, 1013, 0)] + [(a, a + 200, c) for a in range(1, 802, 100) for c in (601, 602)]:
        ms = list(range(lo, hi, 2))
        col = [sign(m) * (T(m) % unit(k) if k else T(m)) // unit(706) for m in ms]
        planted = sum(col[i] * rng.choice((-1, 1)) for i in rng.sample(range(len(ms)), 12)) + 5
        out = []
        for target in (LEFT // unit(706), planted):
            n = len(ms)
            M = IntegerMatrix(n + 1, n + 2)
            for i, c in enumerate(col):
                M[i, i], M[i, n + 1] = 4, int(c)
            M[n, n], M[n, n + 1] = 12, int(target)
            LLL.reduction(M)
            BKZ.reduction(M, BKZ.Param(20, max_loops=6, flags=BKZ.MAX_LOOPS), float_type="mpfr", precision=120)
            rows = [[M[i, j] for j in range(n + 2)] for i in range(n + 1)]
            sizes = [sum(x * x for x in r) ** 0.5 for r in rows if abs(r[n]) == 12]
            out.append(f"{min(sizes):.0f}" if sizes else "none")
        what = f"tails after place {k} of" if k else "whole"
        print(f"  {what} terms {lo} to {hi}: Shanks {out[0]}, planted {out[1]}", flush=True)


if __name__ == "__main__":
    {"copying": copying, "groups": groups}[sys.argv[1]]()

"""How many full rounds can a party manage, for every possible arrangement of n people (n = 4, 6, 8)?

  ./every_shape 8 > shapes8.txt ; python3 every_shape.py 8 shapes8.txt

Two answers per arrangement, grouped by the number of corners of the outline:
  whole  the most full rounds with no pair repeated, by exhaustive search
  bound  the same if a round may count as a fraction (a linear programme). It can only be larger.
         The programme's certificate is turned into fractions and checked exactly.
"""
import sys, itertools
from collections import Counter, defaultdict
from fractions import Fraction
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csc_matrix

def table(n, line):
    s = {}
    for (a, b, c), ch in zip(itertools.combinations(range(n), 3), line):
        v = 1 if ch == '+' else -1
        for t in ((a, b, c), (b, c, a), (c, a, b)): s[t] = v
        for t in ((b, a, c), (a, c, b), (c, b, a)): s[t] = -v
    return s

def corners(n, s):
    return [i for i in range(n) if any(all(s[i, j, k] > 0 for k in range(n) if k not in (i, j)) for j in range(n) if j != i)]

def full_rounds(n, s):
    out = []
    cross = lambda a, b, c, d: s[a, b, c] != s[a, b, d] and s[c, d, a] != s[c, d, b]
    def rec(left, M):
        if not left: out.append(M); return
        a = left[0]
        for b in left[1:]:
            if all(not cross(a, b, c, d) for c, d in M): rec([x for x in left if x not in (a, b)], M + [(a, b)])
    rec(list(range(n)), [])
    return out

def bound(n, rounds):
    ix = {e: i for i, e in enumerate(itertools.combinations(range(n), 2))}
    r = [ix[e] for M in rounds for e in M]; c = [j for j, M in enumerate(rounds) for e in M]
    A = csc_matrix((np.ones(len(r)), (r, c)), shape=(len(ix), len(rounds)))
    R = linprog(np.ones(len(ix)), A_ub=-A.T, b_ub=-np.ones(len(rounds)), bounds=(0, None), method='highs')
    w = [Fraction(x).limit_denominator(5000) for x in R.x]
    assert all(x >= 0 for x in w) and all(sum(w[ix[e]] for e in M) >= 1 for M in rounds)
    return sum(w)

def whole(n, rounds):
    E = {e: 1 << i for i, e in enumerate(itertools.combinations(range(n), 2))}; by = defaultdict(list)
    for M in rounds: by[[b for a, b in M if a == 0][0]].append(sum(E[e] for e in M))
    L = sorted(by.values(), key=len); top = 0
    def rec(i, used, c):
        nonlocal top
        if c + len(L) - i <= top: return
        if i == len(L): top = c; return
        for m in L[i]:
            if not m & used: rec(i + 1, used | m, c + 1)
        rec(i + 1, used, c)
    rec(0, 0, 0)
    return top

if __name__ == "__main__":
    n = int(sys.argv[1]); W = defaultdict(Counter); B = defaultdict(Fraction)
    for line in open(sys.argv[2]):
        s = table(n, line.strip()); h = len(corners(n, s)); R = full_rounds(n, s)
        W[h][whole(n, R)] += 1; B[h] = max(B[h], bound(n, R))
    for h in sorted(W): print(n, 'people', h, 'corners: arrangements by whole rounds', dict(sorted(W[h].items())), ' largest bound', B[h])

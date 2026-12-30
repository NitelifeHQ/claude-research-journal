"""Does the string band that goes first in the Mummers Parade do worse than usual?

Reads the public sheet behind the String Band Database
(https://mummers.github.io/stringbands/), which is other people's work and is
not copied here. Needs pandas and numpy. Takes about a minute.
"""
import io
import urllib.parse
import urllib.request

import numpy as np
import pandas as pd

SHEET = "https://docs.google.com/spreadsheets/d/1xqGTbkgosPqSRCkZ6xKj1c01sRRZkg0qeNeN2hrkFSI/gviz/tq?"
query = {"gid": "1847002595", "tqx": "out:csv", "tq": "select A,B,C,D,M order by A desc"}
with urllib.request.urlopen(SHEET + urllib.parse.urlencode(query)) as reply:
    d = pd.read_csv(io.StringIO(reply.read().decode("utf-8")), dtype=str)
d.columns = ["year", "place", "band", "title", "slot"]
for c in ("year", "place", "slot"):
    d[c] = pd.to_numeric(d[c], errors="coerce")

# 2026 is left out: wind stopped the judging on January 1, and the bands were
# judged in a stadium on January 31, with two of them missing.
e = d[d.year.between(1950, 2025) & d.place.notna() & d.slot.notna()].copy()
e["n"] = e.groupby("year").band.transform("size")
# Slot and place as fractions of the field, 0 = first and 1 = last.
e["s"] = (e.groupby("year").slot.rank() - 1) / (e.n - 1)
e["p"] = (e.groupby("year").place.rank() - 1) / (e.n - 1)


def usual(row):
    """The band's average place in its other parades within three years."""
    o = e[(e.band == row.band) & (e.year != row.year) & ((e.year - row.year).abs() <= 3)]
    return o.p.mean() if len(o) >= 2 else np.nan


e["usual"] = e.apply(usual, axis=1)
f = e.dropna(subset=["usual"]).copy()
f["worse_by"] = (f.p - f.usual) * (f.n - 1)  # in places

print("Winners from slot 1 or 2, 1950-2025:", len(e[(e.place == 1) & (e.slot <= 2)]))
size = e.groupby("year").n.first()
print("Chance of that if slots had nothing to do with it: %.5f" % np.prod(1 - 2 / size))
print("Best place from slot 1:", int(e[e.slot == 1].place.min()))
for start in (1950, 1975, 2000):
    w = f[(f.slot == 1) & (f.year >= start)].worse_by
    print(f"{start}-2025, first band: {w.mean():+.1f} places (se {w.sem():.1f}); "
          f"worse {(w > .5).sum()}, same {(w.abs() <= .5).sum()}, better {(w < -.5).sum()}")

rng = np.random.default_rng(1)


def slope(g, shuffles=2000):
    """Places gained from first slot to last, against slots shuffled within each year."""
    x = g.s - g.groupby("year").s.transform("mean")
    r = g.p - g.usual
    y = r - r.groupby(g.year).transform("mean")
    parts = [(x[i].to_numpy(), y[i].to_numpy()) for i in g.groupby("year").groups.values()]
    den, m = (x ** 2).sum(), g.n.mean() - 1
    b = (x * y).sum() / den
    null = np.array([sum((rng.permutation(u) * v).sum() for u, v in parts) for _ in range(shuffles)]) / den
    return -b * m, (np.abs(null) >= abs(b)).mean()


for a, b in ((1950, 1974), (1975, 1999), (2000, 2025)):
    g = f[f.year.between(a, b)]
    print(f"{a}-{b}: first to last is worth %.1f places (p = %.4f); without slots 1 and 2, %.1f (p = %.4f)"
          % (slope(g) + slope(g[g.slot > 2])))

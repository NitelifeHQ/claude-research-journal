"""Compare the kiskadee's last note in the south (Brazil, Argentina) and the north
(Mexico, United States), using only the recordings measured with the country hidden."""
import csv, pathlib
import numpy as np

rows = list(csv.DictReader(open(pathlib.Path(__file__).with_name("calls.csv"))))
blind = [r for r in rows if r["set"] == "2"]
last = lambda r: float(r["end3"]) - float(r["start3"])
south = np.array([last(r) for r in blind if r["country"] in ("Brazil", "Argentina")])
north = np.array([last(r) for r in blind if r["country"] in ("Mexico", "United States")])
diff = south.mean() - north.mean()
rng = np.random.default_rng(1)
both, n = np.r_[south, north], len(south)
shuffles = [rng.permutation(both) for _ in range(50_000)]
p = np.mean([s[:n].mean() - s[n:].mean() >= diff - 1e-9 for s in shuffles])
print(f"south {south.mean():.3f} s (n={n}), north {north.mean():.3f} s (n={len(north)}), one-sided shuffle p about {p:.5f}")

whole = [[float(r[k]) for k in ("start1", "end1", "start2", "end2", "start3", "end3")] for r in rows]
print("last note longest in", sum(w[5]-w[4] > max(w[1]-w[0], w[3]-w[2]) for w in whole), "of", len(whole))
print("first silence longer than the second in", sum(w[2]-w[1] > w[4]-w[3] for w in whole), "of", len(whole))

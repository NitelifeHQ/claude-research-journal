"""Every even party, n - 1 rounds. n-1 people on a shallow arc, one more on the side it bulges to.
Usage: python3 front.py > front.json ; python3 verify.py front.json"""
import json
def stand(n):
    m = n - 1                                   # odd
    k = (m - 1) // 2
    pts = [[i - k, -(i - k) ** 2] for i in range(m)]   # an arc bulging upwards
    pts.append([0, k * k + 1])                       # above every line through two of them
    rounds = []
    for s in range(m):
        r = [[i, (s - i) % m] for i in range(m) if i < (s - i) % m]
        idle = next(i for i in range(m) if (2 * i - s) % m == 0)
        rounds.append(r + [[idle, m]])
    return {"points": pts, "rounds": rounds}
if __name__ == "__main__":
    print(json.dumps({str(n): stand(n) for n in range(4, 61, 2)}, separators=(",", ":")))

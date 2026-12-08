"""Extra precision for noise and rank agreement (raw values vs tracker 2-decimal values)."""
import math, io, contextlib
import aud
from aud import mean
S, extra, FR = aud.load_raw(); TR = aud.tracker_scores()
BUDS = (1, 3, 10); POOLS = "SFV"
def pooled2(SS, test, mode, b):
    vs = []
    for p in POOLS:
        for k in "234":
            if (test, mode, p + k, b) not in SS: continue
            d = [x - y for x, y in zip(SS[(test, mode, p + k, b)], SS[(test, mode, p + "1", b)])]; m = mean(d)
            vs.append(sum((x - m) ** 2 for x in d) / 2)
    return math.sqrt(mean(vs))
for test, mode in (("atr", "ft"), ("atr", "fr"), ("fair", "ft"), ("sd", "ft")):
    print(test, mode, "raw", [round(pooled2(S, test, mode, b), 4) for b in BUDS], ("tracker " + str([round(pooled2(TR, test, mode, b), 4) for b in BUDS])) if mode == "ft" else "")
def rank(a):
    o = sorted(range(len(a)), key=lambda i: a[i]); r = [0] * len(a); i = 0
    while i < len(o):
        j = i
        while j + 1 < len(o) and a[o[j + 1]] == a[o[i]]: j += 1
        for k in range(i, j + 1): r[o[k]] = (i + j) / 2 + 1
        i = j + 1
    return r
def pear(x, y):
    mx, my = mean(x), mean(y)
    return sum((a - mx) * (b - my) for a, b in zip(x, y)) / math.sqrt(sum((a - mx) ** 2 for a in x) * sum((b - my) ** 2 for b in y))
def spear(x, y): return pear(rank(x), rank(y))
M13 = ["base"] + [p + k for p in POOLS for k in "1234"]
for name, FT in (("raw ft", S), ("tracker ft", TR)):
    for t in ("atr", "sd", "fair"):
        print(name, t, " / ".join(f"{spear([mean(S[(t, 'fr', m, b)]) for m in M13], [mean(FT[(t, 'ft', m, b)]) for m in M13]):+.4f}" for b in BUDS))
    row = []
    for b in BUDS:
        x = []; y = []
        for p in "SF":
            for s in range(3):
                fx = [S[("atr", "fr", p + k, b)][s] for k in "1234"]; fy = [FT[("atr", "ft", p + k, b)][s] for k in "1234"]
                x += [v - mean(fx) for v in fx]; y += [v - mean(fy) for v in fy]
        row.append(f"{spear(x, y):+.4f}")
    print(name, "inside scene pools, pool-and-repeat mean removed:", " / ".join(row))
    # alternative: remove pool mean and repeat mean separately? (pool-and-repeat = one mean per pool x repeat, as done above)

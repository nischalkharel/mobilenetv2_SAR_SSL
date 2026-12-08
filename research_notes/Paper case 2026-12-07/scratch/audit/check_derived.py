"""Derived statistics stated in the stories, recomputed from RAW scores (aud.load_raw)."""
import math, itertools
import aud
from aud import r1, mean

S, extra, FR = aud.load_raw()
TR = aud.tracker_scores()
BUDS = (1, 3, 10)
POOLS = "SFV"

def diffs(test, mode, A, B, b):
    return [x - y for x, y in zip(S[(test, mode, A, b)], S[(test, mode, B, b)])]

print("== R5 (A) / C1 (B): 18 frozen paired differences, brightness vs random, scene pools, ATR test")
allv = []
for p in "SF":
    for b in BUDS:
        d = diffs("atr", "fr", p + "2", p + "1", b); allv += d
        print(p, b, [round(x, 2) for x in d])
print("positive:", sum(1 for x in allv if x > 0), "of", len(allv), "min %.2f max %.2f" % (min(allv), max(allv)))

print("\n== pooled SD of one paired difference (definition from 1_ledger.md sec 4: pooled over all finder-vs-random comparisons in a mode x test x label amount, each comparison's own mean removed)")
def pooled(test, mode, b):
    vs = []
    for p in POOLS:
        for k in "234":
            if (test, mode, p + k, b) not in S:
                continue
            d = diffs(test, mode, p + k, p + "1", b); m = mean(d)
            vs.append(sum((x - m) ** 2 for x in d) / 2)
    return math.sqrt(mean(vs)), len(vs)
NO = {}
for test, mode in (("atr", "ft"), ("atr", "fr"), ("sd", "ft"), ("sd", "fr"), ("fair", "ft"), ("fair", "fr"), ("det", "ft")):
    row = []
    for b in BUDS:
        sd, n = pooled(test, mode, b); NO[(test, mode, b)] = sd; row.append(f"{sd:.2f}")
    print(test, mode, " / ".join(row), f"(n comparisons {n})")
print("largest:", max(NO.items(), key=lambda kv: kv[1]))
print("ratios A:R5: 2.01/0.51 = %.1f ; 5.78/0.57 = %.1f ; smallest diff / its own noise: %.1f" % (2.01 / 0.51, 5.78 / 0.57, min(allv) / NO[("atr", "fr", 1)]))

print("\n== 6 SSL-model pairs (2 scene pools x 3 repeats), brightness - random averaged over the 3 label amounts, ATR test")
for mode in ("fr", "ft"):
    pv = []
    for p in "SF":
        for s in range(3):
            pv.append(mean([S[("atr", mode, p + "2", b)][s] - S[("atr", mode, p + "1", b)][s] for b in BUDS]))
    print(mode, [round(x, 2) for x in pv], "higher:", sum(1 for x in pv if x > 0), "of 6, mean %.2f" % mean(pv))
print("exact two-sided sign test 6 of 6: p =", 2 * 0.5 ** 6, "; two-sided 3 of 3: p =", 2 * 0.5 ** 3)
print("plain DINO vs no SSL, 6 pairs (fine-tuned), per test:")
for test in ("atr", "sd", "fair", "det"):
    pv = []
    for p in "SF":
        for s in range(3):
            pv.append(mean([S[(test, "ft", p + "1", b)][s] - S[(test, "ft", "base", b)][s] for b in BUDS]))
    print(" ", test, "higher in", sum(1 for x in pv if x > 0), "of 6", [round(x, 2) for x in pv])

print("\n== R6 (A) / C8 (B) / R9 (C): share of distance to own-chip SSL (random crops) closed by brightness rule, from unrounded means")
for mode in ("fr", "ft"):
    for p in "SF":
        row = []
        for b in BUDS:
            a2, a1, v1 = (mean(S[("atr", mode, m, b)]) for m in (p + "2", p + "1", "V1"))
            # also from rounded means
            ra2, ra1, rv1 = (r1(mean((TR if mode == "ft" else S)[("atr", mode, m, b)])) for m in (p + "2", p + "1", "V1"))
            row.append(f"{100 * (a2 - a1) / (v1 - a1):.1f}% (rounded means {100 * (ra2 - ra1) / (rv1 - ra1):.1f}%)")
        print(mode, p, " / ".join(row))

print("\n== R12 (A), I3 (C): frozen probe on the 800 validation chips, brightness vs random (val_accuracy column)")
val = {}
for (k, s), e in extra.items():
    if k[1] == "fr":
        val.setdefault(k, [None] * 3)[s - 1] = e["val"]
for p in "SFV":
    row = []
    for b in BUDS:
        A, B = val[("atr", "fr", p + "2", b)], val[("atr", "fr", p + "1", b)]
        up = sum(1 for x, y in zip(A, B) if x > y)
        row.append(f"{r1(mean(A)):.1f} vs {r1(mean(B)):.1f} ({up}/3) [{mean(A):.4f} vs {mean(B):.4f}]")
    print("SSL on", p, " ; ".join(row))
print("n_val values:", sorted({e["n_val"] for (k, s), e in extra.items() if k[1] == "fr" and k[0] == "atr"}))

print("\n== tallies")
def tally(pairs):
    u = sum(1 for d in pairs if all(x > 0 for x in d)); z = sum(1 for d in pairs if all(x <= 0 for x in d))
    c = {i: sum(1 for d in pairs if sum(1 for x in d if x > 0) == i) for i in range(4)}
    return len(pairs), c
for mode in ("fr", "ft"):
    for label, finders in (("brightness only", "2"), ("all three finders", "234")):
        for tests in (("sd",), ("fair",), ("sd", "fair")):
            P = [diffs(t, mode, p + k, p + "1", b) for t in tests for p in POOLS for k in finders for b in BUDS]
            print(f"chip tests {tests} {mode} {label}: n, counts by x/3 =", tally(P))
print("plain DINO vs no SSL:")
for mode in ("fr", "ft"):
    tests = ("atr", "sd", "fair") if mode == "fr" else ("atr", "sd", "fair", "det")
    P = []; per = {}
    for t in tests:
        for p in POOLS:
            if (t, mode, p + "1", 1) not in S: continue
            for b in BUDS:
                d = diffs(t, mode, p + "1", "base", b); P.append(d); per.setdefault(t, []).append(sum(1 for x in d if x > 0))
    print(" ", mode, tally(P), per)
print("detection S pool brightness vs random, 9 pairs up:", sum(1 for b in BUDS for x in diffs("det", "ft", "S2", "S1", b) if x > 0),
      [round(x, 2) for b in BUDS for x in diffs("det", "ft", "S2", "S1", b)])
print("brightness frozen ATR scene comparisons 3/3:", sum(1 for p in "SF" for b in BUDS if all(x > 0 for x in diffs("atr", "fr", p + "2", p + "1", b))), "of 6")

print("\n== E1 (B): fine-tuned higher than frozen for the same model/repeat")
n = w = 0
for (t, mode, m, b), v in S.items():
    if mode != "fr": continue
    for s in range(3):
        n += 1; w += S[(t, "ft", m, b)][s] > v[s]
print(w, "of", n)

print("\n== N9 (A): FAIR-CSAR chip test OVERALL accuracy, S2 vs S1")
for mode in ("ft", "fr"):
    row = []
    for b in BUDS:
        A = [extra[(("fair", mode, "S2", b), s)]["overall"] for s in (1, 2, 3)]
        B = [extra[(("fair", mode, "S1", b), s)]["overall"] for s in (1, 2, 3)]
        row.append(f"{r1(mean(A)):.1f} vs {r1(mean(B)):.1f} ({sum(1 for x, y in zip(A, B) if x > y)}/3)")
    print(mode, " ; ".join(row))

print("\n== M8 (A) / N9 (C): best frozen scene-archive score at 10 %")
best = max(((mean(S[("atr", "fr", p + k, 10)]), p + k) for p in "SF" for k in "1234"))
print("best", best, "; no SSL fine-tuned 10%:", r1(mean(S[("atr", "ft", "base", 10)])), "; S2 frozen", r1(mean(S[("atr", "fr", "S2", 10)])), "fine-tuned", r1(mean(S[("atr", "ft", "S2", 10)])))
print("all frozen scene 10%:", {p + k: round(mean(S[("atr", "fr", p + k, 10)]), 3) for p in "SF" for k in "1234"})

print("\n== R0 (A), G9 (B), C6 (B): arithmetic on rounded means")
def rm(t, mode, m, b):
    return r1(mean((TR if mode == "ft" else S)[(t, mode, m, b)]))
print("frozen S:", [round(rm("atr", "fr", "S2", b) - rm("atr", "fr", "S1", b), 1) for b in BUDS], "F:", [round(rm("atr", "fr", "F2", b) - rm("atr", "fr", "F1", b), 1) for b in BUDS])
print("ft 1%:", round(rm("atr", "ft", "S2", 1) - rm("atr", "ft", "S1", 1), 1), round(rm("atr", "ft", "F2", 1) - rm("atr", "ft", "F1", 1), 1))
print("det S:", [round(rm("det", "ft", "S2", b) - rm("det", "ft", "S1", b), 1) for b in BUDS], "unrounded:", [round(mean(diffs("det", "ft", "S2", "S1", b)), 2) for b in BUDS])
for t, pools in (("atr", "SF"), ("fair", "SFV"), ("det", "SF")):
    for p in pools:
        print(" G9", t, p, [round(rm(t, "ft", p + "1", b) - rm(t, "ft", "base", b), 1) for b in BUDS])
print("C:R4 DINOSAR ahead on S:", [round(rm("atr", "fr", "S4", b) - rm("atr", "fr", "S2", b), 1) for b in BUDS])
print("C:M6 F2 vs S2 frozen diffs:", [round(rm("atr", "fr", "F2", b) - rm("atr", "fr", "S2", b), 1) for b in BUDS])
print("ledger sec 9 quoted by C? S2-S4 per repeat:", {b: [round(x, 2) for x in diffs("atr", "fr", "S2", "S4", b)] for b in BUDS})
print("B: F4 vs F1 sd frozen 10% per repeat", [round(x, 2) for x in diffs("sd", "fr", "F4", "F1", 10)])

print("\n== A8 (B), M7 (A), M9 (C): labeled-set sizes (n_train in frozen_probe.csv, ATR rows) and weight updates")
nt = {}
for (k, s), e in extra.items():
    if k[1] == "fr" and k[0] == "atr":
        nt.setdefault((k[3], s), set()).add(e["n_train"])
print({k: sorted(v) for k, v in sorted(nt.items())})
for b in BUDS:
    ns = sorted({list(nt[(b, s)])[0] for s in (1, 2, 3)})
    print(b, "% n_train by split", [list(nt[(b, s)])[0] for s in (1, 2, 3)], "updates (30 epochs, batch 64, keep last batch):", [30 * math.ceil(n / 64) for n in ns], "drop last:", [30 * (n // 64) for n in ns])
print("n_test:", sorted({(k[0], e["n_test"]) for (k, s), e in extra.items() if k[1] == "fr"}))
print("ratio 6542/652 = %.2f" % (6542 / 652))

print("\n== E3 (B) / M8 (C): Spearman frozen vs fine-tuned")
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
for t in ("atr", "sd", "fair"):
    print(t, "13 model kinds (3-repeat means):", " / ".join(f"{spear([mean(S[(t, 'fr', m, b)]) for m in M13], [mean(S[(t, 'ft', m, b)]) for m in M13]):+.2f}" for b in BUDS))
row = []
for b in BUDS:
    x = []; y = []
    for p in "SF":
        for s in range(3):
            fx = [S[("atr", "fr", p + k, b)][s] for k in "1234"]; fy = [S[("atr", "ft", p + k, b)][s] for k in "1234"]
            x += [v - mean(fx) for v in fx]; y += [v - mean(fy) for v in fy]
    row.append(f"{spear(x, y):+.2f} (n={len(x)})")
print("inside scene pools, pool-and-repeat mean removed:", " / ".join(row))

print("\n== E5 (B): label equivalents by log-linear interpolation of the no-SSL fine-tuned means")
base = {b: mean(S[("atr", "ft", "base", b)]) for b in BUDS}
def equiv(score):
    pts = [(1, base[1]), (3, base[3]), (10, base[10])]
    for (l0, s0), (l1, s1) in zip(pts, pts[1:]):
        if s0 <= score <= s1:
            return math.exp(math.log(l0) + (score - s0) / (s1 - s0) * (math.log(l1) - math.log(l0)))
    return None
for m, b in (("V1", 1), ("V1", 3), ("S1", 1), ("F1", 1), ("S2", 1), ("F2", 1)):
    sc = mean(S[("atr", "ft", m, b)]); print(m, b, "pct labels: score %.2f -> no-SSL at %.2f pct labels" % (sc, equiv(sc)))

print("\n== C: M5 gain per point of plain-background removed is in check_measure.py")

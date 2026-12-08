"""Read-only extras for story B. Run from the repo root."""
import sys, math, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import io, contextlib
import study
with contextlib.redirect_stdout(io.StringIO()):
    ft, extra = study.load_ft(); fr = study.load_fr()
D = {}; D.update(ft); D.update(fr)
B = study.B; S = study.S
def m(mode, test, n, b): 
    xs = [D[(mode, test, n, b, s)] for s in S]; return sum(xs) / 3
print("== share of the gap to SSL on ATRNet-STAR (random crops) closed by placement, ATRNet-STAR test, unrounded means")
for mode in ("fr", "ft"):
    for p in "SF":
        for k, nm in ((2, "brightness"), (4, "DINOSAR map")):
            out = []
            for b in B:
                r, pl, own = m(mode, "atr", p + "1", b), m(mode, "atr", f"{p}{k}", b), m(mode, "atr", "V1", b)
                out.append(f"{100 * (pl - r) / (own - r):.0f} %")
            print(f"  {mode} pool {study.POOLS[p]} {nm}: " + " / ".join(out))
def spearman(x, y):
    def rk(v):
        o = sorted(range(len(v)), key=lambda i: v[i]); r = [0] * len(v); i = 0
        while i < len(o):
            j = i
            while j + 1 < len(o) and v[o[j + 1]] == v[o[i]]: j += 1
            for t in range(i, j + 1): r[o[t]] = (i + j) / 2 + 1
            i = j + 1
        return r
    a, b_ = rk(x), rk(y); n = len(x); ma, mb = sum(a) / n, sum(b_) / n
    return sum((p - ma) * (q - mb) for p, q in zip(a, b_)) / math.sqrt(sum((p - ma) ** 2 for p in a) * sum((q - mb) ** 2 for q in b_))
print("== within-pool rank agreement frozen vs fine-tuned (24 scene-pool models, each pool-and-repeat mean removed)")
for test in ("atr", "sardet_chips", "fair_chips"):
    res = []
    for b in B:
        x, y = [], []
        for p in "SF":
            for s in S:
                f_ = [D[("fr", test, f"{p}{k}", b, s)] for k in (1, 2, 3, 4)]
                t_ = [D[("ft", test, f"{p}{k}", b, s)] for k in (1, 2, 3, 4)]
                x += [v - sum(f_) / 4 for v in f_]; y += [v - sum(t_) / 4 for v in t_]
        res.append(f"{spearman(x, y):+.2f}")
    print("  ", test, res)
print("== frozen minus fine-tuned SSL gain over no SSL, plain DINO, means (unrounded)")
for test in ("atr", "sardet_chips", "fair_chips"):
    for p in "SFV":
        out = []
        for b in B:
            gf = m("fr", test, p + "1", b) - m("fr", test, "none", b)
            gt = m("ft", test, p + "1", b) - m("ft", test, "none", b)
            out.append(f"frozen {gf:+.1f} / fine-tuned {gt:+.1f}")
        print(f"   {test} pool {study.POOLS[p]}: " + " | ".join(out))
print("== finder vs random: count of 3/3 and 0/3 by mode and test group")
for mode in ("fr", "ft"):
    for test in ("atr", "sardet_chips", "fair_chips", "det"):
        if mode == "fr" and test == "det": continue
        up = dn = tot = 0
        for p in "SFV":
            for k in (2, 3, 4):
                for b in B:
                    try:
                        d = [round(D[(mode, test, f"{p}{k}", b, s)], 2) - round(D[(mode, test, p + "1", b, s)], 2) for s in S]
                    except KeyError:
                        continue
                    tot += 1; w = sum(z > 0 for z in d); up += w == 3; dn += w == 0
        print(f"   {mode} {test}: {tot} comparisons, 3/3 up {up}, 0/3 {dn}")

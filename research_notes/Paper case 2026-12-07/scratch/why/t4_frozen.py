import sys, csv, numpy as np
sys.path.insert(0, "C:/Users/nisch/Documents/SHREC/2026_2027/mobilenetv2_SAR_SSL/research_notes/Paper case 2026-12-07/scratch/why")
from load import *
from scipy.stats import spearmanr, pearsonr
fz, fzo, ex = frozen(); ft, cells = finetuned()
r1 = lambda v: round(float(np.mean(v)) + 1e-9, 1)
g = lambda d, t, p, f, b: [d[(t, p, f, s, b)] for s in (1, 2, 3)]
print("### 1. Frozen probe, ATRNet-STAR test: share of the scene-pool to in-domain gap that placement closes")
for b in BUD:
    ind = g(fz, "atrnet", "V", 1, b); base = g(fz, "atrnet", "-", 0, b)
    for p in "SF":
        rnd = g(fz, "atrnet", p, 1, b)
        for f in (2, 3, 4):
            v = g(fz, "atrnet", p, f, b)
            per = [(a - r) / (i - r) for a, r, i in zip(v, rnd, ind)]
            print(f" {b:5s} SSL on {POOLN[p]:11s} {FN[f][:10]:10s}: random {r1(rnd)} -> placed {r1(v)}; in-domain random {r1(ind)}; no SSL {r1(base)}; gap closed {100*(np.mean(v)-np.mean(rnd))/(np.mean(ind)-np.mean(rnd)):.0f} % (per repeat {[round(100*x) for x in per]}); ratio placed/random {np.mean(v)/np.mean(rnd):.3f}; SSL-gain ratio (placed-noSSL)/(random-noSSL) {(np.mean(v)-np.mean(base))/(np.mean(rnd)-np.mean(base)):.2f}")
print("\n### 2. Label-equivalent: at what label amount would random crops reach the placed score? (log-linear interpolation between measured 1/3/10 % points; INFERRED)")
for p in "SF":
    rnd = [np.mean(g(fz, "atrnet", p, 1, b)) for b in BUD]
    for f in (2, 4):
        for bi, b in enumerate(BUD[:2]):
            v = np.mean(g(fz, "atrnet", p, f, b))
            x = np.interp(v, rnd, np.log([1, 3, 10]))
            print(f" SSL on {POOLN[p]:11s} {FN[f][:10]}: placed at {b} labels = {v:.1f}; random-crop curve {['%.1f'%x_ for x_ in rnd]} reaches that at about {np.exp(x):.1f} % labels")
print("\n### 3. Frozen vs fine-tuned: rank agreement over the SSL models (Spearman), per test and label amount")
for t in ("atrnet", "sardet_chips", "fair_chips"):
    for b in BUD:
        keys = [(t, p, f, s, b) for p in "SFV" for f in (1, 2, 3, 4) for s in (1, 2, 3)]
        a = [fz[k] for k in keys]; c = [ft[k] for k in keys]
        line = f" {t:12s} {b:5s} all 36 models rho {spearmanr(a, c)[0]:+.2f}"
        for p in "SFV":
            kk = [k for k in keys if k[1] == p]
            line += f" | SSL on {POOLN[p]} (12 models) rho {spearmanr([fz[k] for k in kk],[ft[k] for k in kk])[0]:+.2f}"
        # split-removed: subtract split mean within pool to remove labeled-set effects
        kk = [k for k in keys if k[1] in "SF"]
        da = [fz[k] - np.mean([fz[(t, k[1], f, k[3], b)] for f in (1,2,3,4)]) for k in kk]
        dc = [ft[k] - np.mean([ft[(t, k[1], f, k[3], b)] for f in (1,2,3,4)]) for k in kk]
        line += f" | scene pools, pool-and-repeat mean removed (24 models) rho {spearmanr(da, dc)[0]:+.2f}"
        print(line)
print("\n### 4. Frozen vs fine-tuned level (same models): how much fine-tuning adds; ATRNet-STAR test")
for b in BUD:
    for p, f in (("-", 0), ("S", 1), ("S", 2), ("F", 1), ("F", 2), ("V", 1), ("V", 2)):
        print(f" {b:5s} {('no SSL' if p=='-' else 'SSL on '+POOLN[p]+', '+FN[f]):45s} frozen {r1(g(fz,'atrnet',p,f,b)):5.1f}  fine-tuned {r1(g(ft,'atrnet',p,f,b)):5.1f}")
print("\n### 5. Frozen probe settings actually chosen")
from collections import Counter
for t in ("atrnet", "sardet_chips", "fair_chips"):
    c = Counter((k[4], ex[k]["chosen_l2"]) for k in ex if k[0] == t)
    print(" ", t, {b: {l2: n for (bb, l2), n in sorted(c.items()) if bb == b} for b in BUD}, "| n_train/n_val/n_test split1:", [(b, ex[(t, 'S', 1, 1, b)]["n_train"]) for b in BUD], ex[(t, 'S', 1, 1, '1pct')]["n_val"], ex[(t, 'S', 1, 1, '1pct')]["n_test"])
print("  chosen L2, ATRNet test, per model (splits 1-3):")
for b in BUD:
    for p in "SF":
        print(f"   {b:5s} SSL on {POOLN[p]:11s}", {FN[f][:6]: [ex[('atrnet', p, f, s, b)]["chosen_l2"] for s in (1,2,3)] for f in (1,2,3,4)})
print("  validation accuracy (ATRNet, 800 images) random vs brightness: does validation show the same gap as test?")
for b in BUD:
    for p in "SFV":
        vr = [100*float(ex[('atrnet', p, 1, s, b)]["val_accuracy"]) for s in (1,2,3)]
        vb = [100*float(ex[('atrnet', p, 2, s, b)]["val_accuracy"]) for s in (1,2,3)]
        print(f"   {b:5s} SSL on {POOLN[p]:11s} validation: random {np.mean(vr):.1f} -> brightness {np.mean(vb):.1f} ({sum(x>y for x,y in zip(vb,vr))}/3); test: {r1(g(fz,'atrnet',p,1,b))} -> {r1(g(fz,'atrnet',p,2,b))}")
print("  accuracy vs mean per-class accuracy on ATRNet (other metric): random vs brightness")
for b in BUD:
    for p in "SF":
        print(f"   {b:5s} SSL on {POOLN[p]:11s} mean per-class: random {r1(g(fzo,'atrnet',p,1,b))} -> brightness {r1(g(fzo,'atrnet',p,2,b))}")
print("\n### 6. Chip tests: pooled paired differences placed minus random (per repeat), frozen and fine-tuned")
for name, d in (("frozen", fz), ("fine-tuned", ft)):
    for t in ("sardet_chips", "fair_chips", "atrnet"):
        for p in "SFV":
            for f in (2, 3, 4):
                diffs = [d[(t, p, f, s, b)] - d[(t, p, 1, s, b)] for b in BUD for s in (1, 2, 3)]
                print(f"  {name:10s} test {t:12s} SSL on {POOLN[p]:11s} {FN[f][:10]:10s}: mean diff over 9 (3 label amounts x 3 repeats) {np.mean(diffs):+.2f}, positive in {sum(x>0 for x in diffs)}/9, sd of diffs {np.std(diffs, ddof=1):.2f}")
print("\n### 7. Repeat-to-repeat spread of the random-crop score (range over 3 repeats), frozen")
for t in ("atrnet", "sardet_chips", "fair_chips"):
    for b in BUD:
        print(f"  {t:12s} {b:5s}", {POOLN[p]: f"{max(g(fz,t,p,1,b))-min(g(fz,t,p,1,b)):.1f}" for p in "SFV"})

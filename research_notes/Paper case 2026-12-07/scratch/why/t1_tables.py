import sys; sys.path.insert(0, sys.argv[0].rsplit("/", 1)[0] if "/" in sys.argv[0] else ".")
import numpy as np
from load import *
fz, fz_other, _ = frozen()
ft, _ = finetuned()
def m3(d, t, p, f, b):
    v = [d.get((t, p, f, s, b)) for s in (1, 2, 3)]
    return v
def r1(x): return round(float(np.mean(x)) + 1e-9, 1)
for name, d, tests in (("FROZEN", fz, ("atrnet", "sardet_chips", "fair_chips")), ("FINE-TUNED", ft, ("atrnet", "sardet_chips", "fair_chips", "detection"))):
    for t in tests:
        print(f"\n== {name} / test {t} ==")
        for b in BUD:
            base = m3(d, t, "-", 0, b)
            print(f" {b}: no-SSL {r1(base) if None not in base else base}")
            for p in "SFV":
                rnd = m3(d, t, p, 1, b)
                if None in rnd: print("   ", p, "random missing", rnd); continue
                line = f"   SSL {POOLN[p]:12s} random {r1(rnd):5.1f} {['%.2f'%x for x in rnd]}"
                for f in (2, 3, 4):
                    v = m3(d, t, p, f, b)
                    if None in v: line += f" | {FN[f][:6]} missing"; continue
                    wins = sum(a > c for a, c in zip(v, rnd))
                    line += f" | {FN[f][:6]} {r1(v):5.1f} ({wins}/3; per-split diff {['%+.2f'%(a-c) for a,c in zip(v,rnd)]})"
                print(line)

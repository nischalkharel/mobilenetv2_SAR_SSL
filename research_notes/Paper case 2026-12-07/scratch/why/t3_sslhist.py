import csv, re, numpy as np
from pathlib import Path
R = Path("C:/Users/nisch/Documents/SHREC/2026_2027/mobilenetv2_SAR_SSL/CropPlacement/outputs/ssl")
FN = {1: "random", 2: "brightness", 3: "SARMAE", 4: "DINOSAR"}
d = {}
for run in sorted(R.iterdir()):
    m = re.search(r"_([SFV])(\d)_.*_split(\d)_seed", run.name)
    h = list(csv.DictReader(open(run / "history.csv")))
    d[(m.group(1), int(m.group(2)), int(m.group(3)))] = h
for key in ("loss", "teacher_entropy", "teacher_marginal_entropy", "feature_cosine", "feature_std", "fallback_rate"):
    print("== final-epoch", key)
    for p in "SFV":
        base = [float(d[(p, 1, s)][-1][key]) for s in (1, 2, 3)]
        for f in (1, 2, 3, 4):
            v = [float(d[(p, f, s)][-1][key]) for s in (1, 2, 3)]
            print(f"  pool {p} {FN[f]:10s} epochs {len(d[(p,f,1)])} mean {np.mean(v):.4f} {['%.4f'%x for x in v]} {'' if f==1 else str(sum(a>b for a,b in zip(v,base)))+'/3 higher'}")
